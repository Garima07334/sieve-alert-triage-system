def detect_suspicious_commands(events):

    suspicious_keywords = [
        "-EncodedCommand",
        "DownloadString",
        "FromBase64String"
    ]

    suspicious_events = []

    for event in events:

        if event.get("EventID") == "1":

            command = event.get("CommandLine", "")

            for keyword in suspicious_keywords:

                if keyword.lower() in command.lower():
                    suspicious_events.append(event)
                    break

    return suspicious_events