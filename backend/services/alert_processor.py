
from backend.services.risk_engine import calculate_risk


def process_alert(alert, repeat_count=1):
    score, level, explanation, action = calculate_risk(
        alert.severity,
        alert.event_type,
        repeat_count
    )

    alert.risk_score = score
    alert.risk_level = level
    alert.explanation = explanation
    alert.recommended_action = action

    return alert
