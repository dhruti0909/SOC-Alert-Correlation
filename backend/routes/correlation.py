from flask import Blueprint, render_template
from backend.models import Alert
from backend.services.correlation import correlate_alerts

correlation_bp = Blueprint("correlation", __name__)

@correlation_bp.route("/correlation")
def correlation_page():
    all_alerts = Alert.query.all()
    correlation_groups = correlate_alerts(all_alerts)

    high_risk_groups = [
        group for group in correlation_groups
        if group["risk_level"] in ["Critical", "High"]
    ]

    return render_template(
        "correlation.html",
        correlation_groups=correlation_groups,
        high_risk_groups=high_risk_groups
    )