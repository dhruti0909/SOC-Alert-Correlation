from flask import Blueprint, render_template, request, redirect, url_for, flash
from datetime import datetime
import ipaddress

from backend.database import db
from backend.models import Alert
from backend.services.risk_engine import calculate_risk

manual_log_bp = Blueprint("manual_log", __name__)


@manual_log_bp.route("/manual-log", methods=["GET", "POST"])
def add_manual_log():

    if request.method == "POST":

        source_ip = request.form.get("source_ip", "").strip()
        username = request.form.get("username", "").strip()
        event_type = request.form.get("event_type", "").strip()
        severity = request.form.get("severity", "").strip()
        description = request.form.get("description", "").strip()

        # Validate required fields
        if not all([source_ip, username, event_type, severity, description]):
            flash("Please fill in all required fields.", "error")
            return redirect(url_for("manual_log.add_manual_log"))

        # Validate IP address
        try:
            ipaddress.ip_address(source_ip)
        except ValueError:
            flash("Please enter a valid IP address.", "error")
            return redirect(url_for("manual_log.add_manual_log"))

        # Validate severity
        allowed_severities = ["Low", "Medium", "High", "Critical"]

        if severity not in allowed_severities:
            flash("Please select a valid severity level.", "error")
            return redirect(url_for("manual_log.add_manual_log"))

        # Count previous alerts from the same IP
        repeat_count = Alert.query.filter_by(
            source_ip=source_ip
        ).count() + 1

        # Calculate risk using the existing risk engine
        risk_score, risk_level, explanation, recommended_action = calculate_risk(
            severity,
            event_type,
            repeat_count
        )

        # Generate unique alert ID and timestamp
        current_time = datetime.now()

        alert_id = "MAN-" + current_time.strftime("%Y%m%d%H%M%S%f")

        # Create new alert
        new_alert = Alert(
            alert_id=alert_id,
            timestamp=current_time,
            source_ip=source_ip,
            username=username,
            event_type=event_type,
            severity=severity,
            description=description,
            risk_score=risk_score,
            risk_level=risk_level,
            status="New",
            explanation=explanation,
            recommended_action=recommended_action
        )

        try:
            db.session.add(new_alert)
            db.session.commit()

            flash(
                f"Security event added successfully! "
                f"Alert ID: {alert_id} | Risk Level: {risk_level}",
                "success"
            )

            return redirect(url_for("alerts.alerts_page"))

        except Exception:
            db.session.rollback()

            flash(
                "Unable to save the security event. Please try again.",
                "error"
            )

            return redirect(url_for("manual_log.add_manual_log"))

    return render_template("manual_log.html")