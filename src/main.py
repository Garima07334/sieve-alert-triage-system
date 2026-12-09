
import json

from ingestion.xml_parser import parse_xml
from processing.event_summary import summarize_events
from detection.rules import detect_suspicious_commands
from alerting.alert_builder import build_alerts
from alerting.alert_grouper import correlate_alerts
from risk.scorer import calculate_risk

print("Sieve started")

# Parse XML
all_events = parse_xml("events/multiple_events.xml")

# Convert events into JSON
json_data = json.dumps(all_events, indent=4)

# Save JSON
with open("events/multiple_events.json", "w") as file:
    file.write(json_data)

print("JSON file saved successfully!")


print("\nEvent Summary:")
print("Total events:", len(all_events))


event_counts = summarize_events(all_events)
for event_id, count in event_counts.items():
    print("Event ID:", event_id, "| Count:", count)
    

# ---------------- DETECTION ENGINE ----------------

suspicious_events = detect_suspicious_commands(all_events)

print("\nSuspicious Events:", len(suspicious_events))


# ---------------- ALERT GENERATION ----------------

alerts = build_alerts(suspicious_events)

print("\nGenerated Alerts:", len(alerts))
#-------------- score calculation ---------------
alerts = calculate_risk(alerts)

print("\nRisk Scored Alerts:")

for alert in alerts:
    print(alert)

# ---------------- ALERT CORRELATION ----------------

correlated_alerts = correlate_alerts(alerts)

print("\nCorrelated Alerts:", len(correlated_alerts))

for alert in correlated_alerts:
    print(alert)


# ---------------- TESTING ----------------


test_event = {
    "EventID": "1",
    "Image": "powershell.exe",
    "CommandLine": "powershell.exe -EncodedCommand ABC123"
}

test_result = detect_suspicious_commands([test_event])

test_alerts = build_alerts(test_result * 3)

test_groups = correlate_alerts(test_alerts)

print("\nTest Detection:", len(test_result))
print("Test Alerts:", len(test_alerts))
print("Test Correlation:", test_groups)

# ---------------- RISK SCORING TEST ----------------

scored_test_alerts = calculate_risk(test_alerts)

print("\nRisk Scoring Test:")

for alert in scored_test_alerts:
    print(alert)