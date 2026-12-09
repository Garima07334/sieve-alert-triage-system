
import xml.etree.ElementTree as ET

# Namespace
ns = {
    "sysmon": "http://schemas.microsoft.com/win/2004/08/events/event"
}


def parse_xml(file_path):

    # Load XML file
    tree = ET.parse(file_path)
    root = tree.getroot()

    print("XML loaded successfully")

    # Get all events
    events = root.findall(".//sysmon:Event", ns)

    print("Total events:", len(events))

    # Store all event dictionaries
    all_events = []

    # Process each event
    for single_event in events:

        # Extract System information
        system = single_event.find(".//sysmon:System", ns)
        event_id = system.find("sysmon:EventID", ns)

        # Extract EventData
        event_data = single_event.find(".//sysmon:EventData", ns)

        # Create dictionary
        event = {}

        # Store Event ID
        event["EventID"] = event_id.text if event_id is not None else None

        # Extract EventData fields
        if event_data is not None:

            for data in event_data.findall("sysmon:Data", ns):

                field_name = data.get("Name")
                field_value = data.text

                event[field_name] = field_value

        # Add dictionary to list
        all_events.append(event)

    print("All events extracted successfully!")

    return all_events
