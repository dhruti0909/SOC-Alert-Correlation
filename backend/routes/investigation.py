from flask import Blueprint, render_template, redirect, url_for, flash, request
from backend.models import Alert
from backend.database import db

investigation_bp = Blueprint("investigation", __name__)


@investigation_bp.route("/investigation/<int:alert_id>")
def investigate_alert(alert_id):

    alert = Alert.query.get_or_404(alert_id)

    explanation = []

    if alert.severity:
        explanation.append(
            f"Original alert severity: {alert.severity}"
        )

    if alert.risk_score >= 80:
        explanation.append(
            "This alert has a very high risk score and requires immediate attention."
        )
    elif alert.risk_score >= 60:
        explanation.append(
            "This alert has elevated risk and should be investigated soon."
        )
    elif alert.risk_score >= 30:
        explanation.append(
            "This alert has moderate risk and should be monitored."
        )
    else:
        explanation.append(
            "This alert currently has a low risk score."
        )

    if alert.source_ip:
        explanation.append(
            f"Source IP involved: {alert.source_ip}"
        )

    if alert.event_type:
        explanation.append(
            f"Detected event type: {alert.event_type}"
        )

    recommended_action = alert.recommended_action or (
        "Review the alert details and monitor related activity."
    )

    related_alerts = []

    if alert.source_ip:
        related_alerts = Alert.query.filter(
            Alert.source_ip == alert.source_ip,
            Alert.id != alert.id
        ).order_by(Alert.timestamp.desc()).all()

    return render_template(
        "investigation.html",
        alert=alert,
        explanation=explanation,
        recommended_action=recommended_action,
        related_alerts=related_alerts
    )


@investigation_bp.route("/investigation")
def investigation_home():
    alerts = Alert.query.order_by(Alert.timestamp.desc()).all()
    return render_template("investigation_queue.html", alerts=alerts)


@investigation_bp.route(
    "/investigation/<int:alert_id>/update-status",
    methods=["POST"]
)
def update_status(alert_id):

    alert = Alert.query.get_or_404(alert_id)

    new_status = request.form.get("status")

    allowed_statuses = ["New", "Investigating", "Resolved"]

    if new_status not in allowed_statuses:
        flash("Invalid investigation status.", "error")
        return redirect(
            url_for("investigation.investigate_alert", alert_id=alert.id)
        )

    alert.status = new_status
    db.session.commit()

    flash("Investigation status updated successfully.", "success")

    return redirect(
        url_for("investigation.investigate_alert", alert_id=alert.id)
    )