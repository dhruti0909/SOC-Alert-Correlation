
from flask import Blueprint, render_template
from backend.models import Alert
from datetime import datetime, timedelta

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
def dashboard_page():

    total_alerts = Alert.query.count()

    critical_alerts = Alert.query.filter_by(
        risk_level="Critical"
    ).count()

    high_alerts = Alert.query.filter_by(
        risk_level="High"
    ).count()

    medium_alerts = Alert.query.filter_by(
        risk_level="Medium"
    ).count()

    low_alerts = Alert.query.filter_by(
        risk_level="Low"
    ).count()

    recent_alerts = Alert.query.order_by(
        Alert.timestamp.desc()
    ).limit(10).all()

    risk_distribution = {
        "critical": critical_alerts,
        "high": high_alerts,
        "medium": medium_alerts,
        "low": low_alerts
    }

    # =================================
    # ACTUAL ALERT TRENDS - LAST 7 DAYS
    # =================================

    today = datetime.now().date()

    dates = [
        today - timedelta(days=i)
        for i in range(6, -1, -1)
    ]

    trend_data = {
        "labels": [d.strftime("%a") for d in dates],
        "critical": [0] * 7,
        "high": [0] * 7,
        "medium": [0] * 7,
        "low": [0] * 7
    }

    all_alerts = Alert.query.all()

    for alert in all_alerts:

        if not alert.timestamp:
            continue

        alert_date = alert.timestamp.date()

        if alert_date in dates:

            index = dates.index(alert_date)

            level = (alert.risk_level or "").lower()

            if level in trend_data:
                trend_data[level][index] += 1

    return render_template(
        "dashboard.html",
        total_alerts=total_alerts,
        critical_alerts=critical_alerts,
        high_alerts=high_alerts,
        medium_alerts=medium_alerts,
        low_alerts=low_alerts,
        recent_alerts=recent_alerts,
        risk_distribution=risk_distribution,
        trend_data=trend_data
    )
