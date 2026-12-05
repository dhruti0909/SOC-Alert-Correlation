
from collections import defaultdict


def correlate_alerts(alerts):
    groups = defaultdict(list)

    for alert in alerts:
        source = alert.source_ip or "Unknown"
        groups[source].append(alert)

    correlation_groups = []

    for index, (source_ip, related_alerts) in enumerate(groups.items(), 1):

        if len(related_alerts) < 2:
            continue

        highest_score = max(
            alert.risk_score or 0
            for alert in related_alerts
        )

        if highest_score >= 80:
            risk_level = "Critical"
        elif highest_score >= 60:
            risk_level = "High"
        elif highest_score >= 30:
            risk_level = "Medium"
        else:
            risk_level = "Low"

        correlation_groups.append({
            "group_id": f"GRP-{index:03d}",
            "source_ip": source_ip,
            "alerts": related_alerts,
            "risk_score": highest_score,
            "risk_level": risk_level,
            "username": related_alerts[0].username
        })

    return correlation_groups
