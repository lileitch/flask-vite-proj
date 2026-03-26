import os

class Config:
   SECRET_KEY = os.environ.get("SECRET_KEY", "dev")
   SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")
   SQLALCHEMY_TRACK_MODIFICATIONS = False
   GOOGLE_ICS_URL = os.environ.get("GOOGLE_ICS_URL", "https://www.officeholidays.com/ics/jamaica")
   UPLOAD_FOLDER = os.environ.get("UPLOAD_FOLDER", "uploads")