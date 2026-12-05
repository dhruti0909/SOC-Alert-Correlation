
from datetime import datetime
from backend.database import db


class Alert(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    alert_id = db.Column(db.String(50), unique=True, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    source_ip = db.Column(db.String(50))
    username = db.Column(db.String(100))

    event_type = db.Column(db.String(100))
    severity = db.Column(db.String(30))

    description = db.Column(db.Text)

    risk_score = db.Column(db.Integer, default=0)
    risk_level = db.Column(db.String(30))

    status = db.Column(db.String(30), default="New")

    explanation = db.Column(db.Text)
    recommended_action = db.Column(db.Text)
