
def calculate_risk(alerts):

    for alert in alerts:

        score = 0

        command = alert.get("CommandLine") or ""

        if "-EncodedCommand".lower() in command.lower():
            score += 40

        if "DownloadString".lower() in command.lower():
            score += 35

        if "FromBase64String".lower() in command.lower():
            score += 30

        score = min(score, 100)

        if score >= 80:
            severity = "Critical"

        elif score >= 60:
            severity = "High"

        elif score >= 30:
            severity = "Medium"

        else:
            severity = "Low"

        alert["RiskScore"] = score
        alert["Severity"] = severity

    return alerts
