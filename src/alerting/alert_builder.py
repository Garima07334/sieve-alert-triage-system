
def build_alerts(suspicious_events):

    alerts = []

    for index, event in enumerate(suspicious_events, start=1):

        alert = {
            "AlertID": index,
            "EventID": event.get("EventID"),
            "Process": event.get("Image"),
            "CommandLine": event.get("CommandLine"),
            "Timestamp": event.get("UtcTime"),
            "Reason": "Suspicious command-line indicator detected"
        }

        alerts.append(alert)

    return alerts
