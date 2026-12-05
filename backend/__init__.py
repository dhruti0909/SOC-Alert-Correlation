
import os
from pathlib import Path
from datetime import datetime, timedelta

from flask import Flask
from backend.database import db


BASE_DIR = Path(__file__).resolve().parent.parent


def load_demo_alerts():
    """Insert synthetic demo alerts without duplicating existing records."""

    from backend.models import Alert
    from backend.services.risk_engine import calculate_risk

    samples = [
        {
            "id": "DEMO-SOC-001",
            "ip": "192.168.10.15",
            "user": "test_admin",
            "event": "Failed Login",
            "severity": "High",
            "description": "[SYNTHETIC DEMO] Multiple failed login attempts."
        },
        {
            "id": "DEMO-SOC-002",
            "ip": "192.168.10.15",
            "user": "test_admin",
            "event": "Brute Force Attempt",
            "severity": "Critical",
            "description": "[SYNTHETIC DEMO] Brute force activity detected."
        },
        {
            "id": "DEMO-SOC-003",
            "ip": "192.168.10.15",
            "user": "test_admin",
            "event": "Unauthorized Access",
            "severity": "High",
            "description": "[SYNTHETIC DEMO] Suspicious access attempt."
        },
        {
            "id": "DEMO-SOC-004",
            "ip": "10.0.0.25",
            "user": "test_user1",
            "event": "Port Scan",
            "severity": "Medium",
            "description": "[SYNTHETIC DEMO] Multiple ports scanned."
        },
        {
            "id": "DEMO-SOC-005",
            "ip": "10.0.0.25",
            "user": "test_user1",
            "event": "Suspicious Connection",
            "severity": "Medium",
            "description": "[SYNTHETIC DEMO] Suspicious network connection."
        },
        {
            "id": "DEMO-SOC-006",
            "ip": "172.16.0.8",
            "user": "test_employee",
            "event": "Malware Detection",
            "severity": "Critical",
            "description": "[SYNTHETIC DEMO] Malware activity detected."
        },
        {
            "id": "DEMO-SOC-007",
            "ip": "172.16.0.8",
            "user": "test_employee",
            "event": "Privilege Escalation",
            "severity": "High",
            "description": "[SYNTHETIC DEMO] Possible privilege escalation."
        },
        {
            "id": "DEMO-SOC-008",
            "ip": "203.0.113.50",
            "user": "test_guest",
            "event": "Suspicious Login",
            "severity": "Low",
            "description": "[SYNTHETIC DEMO] Unusual login activity."
        }
    ]

    existing_ids = {
        alert.alert_id
        for alert in Alert.query.filter(
            Alert.alert_id.like("DEMO-SOC-%")
        ).all()
    }

    now = datetime.utcnow()

    for index, sample in enumerate(samples):
        if sample["id"] in existing_ids:
            continue

        score, level, explanation, action = calculate_risk(
            sample["severity"],
            sample["event"],
            repeat_count=1
        )

        alert = Alert(
            alert_id=sample["id"],
            timestamp=now - timedelta(minutes=index * 3),
            source_ip=sample["ip"],
            username=sample["user"],
            event_type=sample["event"],
            severity=sample["severity"],
            description=sample["description"],
            risk_score=score,
            risk_level=level,
            status="New",
            explanation=explanation,
            recommended_action=action
        )

        db.session.add(alert)

    db.session.commit()


def create_app():
    app = Flask(
        __name__,
        template_folder=str(BASE_DIR / "frontend" / "templates"),
        static_folder=str(BASE_DIR / "frontend" / "static")
    )

    app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///soc_alerts.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        from backend.models import Alert
        db.create_all()
        load_demo_alerts()

    return app
