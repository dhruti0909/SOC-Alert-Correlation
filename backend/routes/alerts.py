from sqlalchemy import or_
from flask import Blueprint, render_template, request, redirect, url_for, flash
from backend.database import db
from backend.models import Alert
from backend.services.risk_engine import calculate_risk
from datetime import datetime
import pandas as pd

alerts_bp = Blueprint("alerts", __name__)

@alerts_bp.route("/alerts", methods=["GET"])
def alerts_page():

    query = Alert.query

    search_text = request.args.get("search", "").strip()
    severity = request.args.get("severity", "").strip()

    # Search IP, username, threat type and alert ID
    if search_text:
        search_pattern = f"%{search_text}%"

        query = query.filter(
            or_(
                Alert.source_ip.ilike(search_pattern),
                Alert.username.ilike(search_pattern),
                Alert.event_type.ilike(search_pattern),
                Alert.alert_id.ilike(search_pattern)
            )
        )

    # Severity filtering
    if severity:
        query = query.filter(
            Alert.severity.ilike(severity)
        )

    all_alerts = query.order_by(
        Alert.timestamp.desc()
    ).all()

    return render_template(
        "alerts.html",
        alerts=all_alerts
    )

@alerts_bp.route("/upload-alerts", methods=["POST"])
def upload_alerts():
    file = request.files.get("file")

    if not file or file.filename == "":
        flash("Please select a CSV file.", "error")
        return redirect(url_for("alerts.alerts_page"))

    if not file.filename.lower().endswith(".csv"):
        flash("Only CSV files are allowed.", "error")
        return redirect(url_for("alerts.alerts_page"))

    try:
        df = pd.read_csv(file)

        required_columns = [
            "alert_id", "source_ip", "event_type", "severity"
        ]

        if not all(column in df.columns for column in required_columns):
            flash("CSV is missing required columns.", "error")
            return redirect(url_for("alerts.alerts_page"))

        added = 0
        updated = 0

        for _, row in df.iterrows():

            alert_id = str(row["alert_id"]).strip()

            if not alert_id or alert_id.lower() == "nan":
                continue

            severity = str(row["severity"]).strip()
            event_type = str(row["event_type"]).strip()

            source_ip = (
                "" if pd.isna(row["source_ip"])
                else str(row["source_ip"]).strip()
            )

            username = (
                "" if pd.isna(row.get("username", ""))
                else str(row.get("username", "")).strip()
            )

            description = (
                "" if pd.isna(row.get("description", ""))
                else str(row.get("description", "")).strip()
            )

            score, level, explanation, action = calculate_risk(
                severity, event_type
            )

            existing_alert = Alert.query.filter_by(
                alert_id=alert_id
            ).first()

            # Read the CSV timestamp if available
            if "timestamp" in df.columns and pd.notna(row["timestamp"]):
                parsed_timestamp = pd.to_datetime(
                    row["timestamp"], errors="coerce"
                )

                if pd.isna(parsed_timestamp):
                    alert_timestamp = datetime.utcnow()
                else:
                    alert_timestamp = parsed_timestamp.to_pydatetime()
            else:
                alert_timestamp = datetime.utcnow()

            if existing_alert:

                # Update existing alert
                existing_alert.timestamp = alert_timestamp
                existing_alert.source_ip = source_ip
                existing_alert.username = username
                existing_alert.event_type = event_type
                existing_alert.severity = severity
                existing_alert.description = description
                existing_alert.risk_score = score
                existing_alert.risk_level = level
                existing_alert.explanation = explanation
                existing_alert.recommended_action = action

                updated += 1

            else:

                # Add new alert
                alert = Alert(
                    alert_id=alert_id,
                    timestamp=alert_timestamp,
                    source_ip=source_ip,
                    username=username,
                    event_type=event_type,
                    severity=severity,
                    description=description,
                    risk_score=score,
                    risk_level=level,
                    status="New",
                    explanation=explanation,
                    recommended_action=action
                )

                db.session.add(alert)
                added += 1

        db.session.commit()

        flash(
            f"CSV import completed: {added} new alerts added, "
            f"{updated} existing alerts updated.",
            "success"
        )

    except Exception as error:
        db.session.rollback()
        flash(f"CSV upload failed: {error}", "error")

    return redirect(url_for("alerts.alerts_page"))