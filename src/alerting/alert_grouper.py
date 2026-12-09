
def correlate_alerts(alerts):

    grouped_alerts = {}

    for alert in alerts:

        process = alert.get("Process") or ""
        command = alert.get("CommandLine") or ""
        reason = alert.get("Reason") or ""

        key = (
            process.lower(),
            command.lower(),
            reason.lower()
        )

        if key not in grouped_alerts:

            grouped_alerts[key] = {
                "Process": process,
                "CommandLine": command,
                "Reason": reason,
                "Occurrences": 1,
                "EventIDs": [alert.get("EventID")]
            }

        else:
            grouped_alerts[key]["Occurrences"] += 1
            grouped_alerts[key]["EventIDs"].append(
                alert.get("EventID")
            )

    return list(grouped_alerts.values())
