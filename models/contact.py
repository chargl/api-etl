from datetime import datetime, timezone

from config import DB

class Contact(DB.Model):
    __tablename__ = "contact"

    id = DB.Column(DB.Integer, primary_key=True)
    external_id = DB.Column(DB.String(50), unique=True, nullable=False, index=True)
    email = DB.Column(DB.String(255), unique=True, nullable=False, index=True)
    first_name = DB.Column(DB.String(255), nullable=False)
    last_name = DB.Column(DB.String(255), nullable=False)
    company = DB.Column(DB.String(255), nullable=False)
    created_at = DB.Column(DB.DateTime, nullable=False, default=datetime.now(timezone.utc))

