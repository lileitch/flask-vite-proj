from flask import current_app as app, Blueprint, request, jsonify
from . import db
from ics import Calendar
from .models import Item, Feedback
from email.utils import parseaddr
import requests
import arrow

api_bp = Blueprint("api", __name__)

# feedback endpoint for our API: POST /api/feedback
@api_bp.route("/feedback", methods=["POST"])
def create_feedback():
    # attempt to parse JSON, but don't fail if it's not JSON (e.g. form-encoded)
    data = request.get_json(silent=True) or {}
    # Use .get() with default empty string and strip whitespace to avoid issues with missing fields or non-string inputs
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    message = (data.get("message") or "").strip()
    topic = (data.get("topic") or "").strip()
    # Server-side validation (never trust client alone)
    errors = []
    if not name:
        errors.append("Name is required.")
    elif len(name) > 100:
        errors.append("Name must be at most 100 characters.")
    if not email:
        errors.append("Email is required.")
    elif not is_valid_email(email):
        errors.append("Email must be valid.")
    elif len(email) > 255:
        errors.append("Email must be at most 255 characters.")
    if not message:
        errors.append("Message is required.")
    elif len(message) < 10:
        errors.append("Message must be at least 10 characters.")
    elif len(message) > 2000:
        errors.append("Message must be at most 2000 characters.")
    if topic and len(topic) > 120:
        errors.append("Topic must be at most 120 characters.")
    # return errors if any so that processing stops here and we don't create invalid entries in the database
    if errors:
        return jsonify({"success": False, "error": "; ".join(errors)}), 400
    # Create Feedback row for the database with contents from the request
    fb = Feedback(
        name=name,
        email=email,
        message=message,
        topic=topic or None,
    )
    # attempt to save to the database, with error handling to catch any issues (e.g. database connection problems)
    try:
        db.session.add(fb)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": "Database error"}), 500
    # finally return success response if everything went well
    return jsonify({"success": True}), 201
# item endpoint for our API: GET /api/items
@api_bp.route("/items", methods=["GET"])
def list_items():
    items = Item.query.order_by(Item.created_at.desc()).all()
    return jsonify([
        {
            "id": item.id,
            "name": item.name,
            "description": item.description,
            "created_at": item.created_at.isoformat(),
        }
        for item in items
    ])
# events endpoint for our API: GET /api/events
@api_bp.route("/events", methods=["GET"])
def events_this_month():
    ics_url = app.config["GOOGLE_ICS_URL"]
    # Fetch ICS
    try:
        resp = requests.get(ics_url, timeout=15)
        resp.raise_for_status()
    except requests.RequestException as e:
        return jsonify({"error": "Failed to fetch calendar", "detail": str(e)}), 502
    # Parse calendar
    cal = Calendar(resp.text)
    # Compute current month range (start of month to start of next month)
    now = arrow.now()
    month_start = now.floor("month")          # e.g. 2026-03-01T00:00
    month_end = month_start.shift(months=+1)  # next month's start
    # Expand recurring events and get those overlapping our month
    occs = list(cal.timeline.overlapping(month_start, month_end))
    # Serialize occurrences to JSON-friendly dicts
    events_json = []
    for ev in occs:
        begin = ev.begin.to("local") if ev.begin else None
        end = ev.end.to("local") if ev.end else None
        events_json.append({
            "title": ev.name or "",
            "description": ev.description or "",
            "location": ev.location or "",
            "start": begin.isoformat() if begin else None,
            "end": end.isoformat() if end else None,
            "all_day": ev.all_day,
            "uid": ev.uid,
        })
    # Sort by start time
    events_json.sort(key=lambda e: e["start"] or "")
    return jsonify(events_json)
# Simple email validation function
def is_valid_email(email: str) -> bool:
  # simple email check
  if not email:
      return False
  _, addr = parseaddr(email)
  return "@" in addr

