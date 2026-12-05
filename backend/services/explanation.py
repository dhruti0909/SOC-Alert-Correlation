
def generate_explanation(alert):
    reasons = []

    reasons.append(
        f"Alert severity is {alert.severity}."
    )

    reasons.append(
        f"Detected event type is {alert.event_type}."
    )

    reasons.append(
        f"Calculated risk score is {alert.risk_score}/100."
    )

    reasons.append(
        f"Risk classification is {alert.risk_level}."
    )

    return reasons
