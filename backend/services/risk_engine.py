
def calculate_risk(severity, event_type, repeat_count=1):

    severity_scores = {
        "critical": 80,
        "high": 60,
        "medium": 40,
        "low": 15
    }

    score = severity_scores.get(
        str(severity).lower(), 15
    )

    event = str(event_type).lower()

    suspicious_events = [
        "brute force",
        "malware",
        "unauthorized access",
        "sql injection",
        "port scan",
        "privilege escalation",
        "phishing",
        "data exfiltration",
        "account compromise"
    ]

    for keyword in suspicious_events:
        if keyword in event:
            score += 10
            break

    if repeat_count >= 5:
        score += 10
    elif repeat_count >= 3:
        score += 5

    score = min(score, 100)

    if score >= 80:
        level = "Critical"
        action = "Investigate immediately and isolate affected systems if necessary."
    elif score >= 60:
        level = "High"
        action = "Prioritize investigation and examine related activity."
    elif score >= 40:
        level = "Medium"
        action = "Review the event and monitor suspicious activity."
    else:
        level = "Low"
        action = "Continue monitoring the alert."

    explanation = (
        f"Risk score {score}/100 was calculated using "
        f"severity '{severity}', event type '{event_type}', "
        f"and repeat count {repeat_count}."
    )

    return score, level, explanation, action
