from . import db
from datetime import datetime

# model for a simple item (currently used mostly for security services in this website, but can be extended for other purposes)
class Item(db.Model):
    __tablename__ = "items"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.String(250))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# model for user feedback
class Feedback(db.Model):
    __tablename__ = "feedback_entries"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    message = db.Column(db.Text, nullable=False)
    topic = db.Column(db.String(120))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
