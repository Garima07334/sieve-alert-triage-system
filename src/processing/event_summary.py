
def summarize_events(loaded_events):

    # Dictionary to store event counts
    event_counts = {}

    # Count each Event ID
    for event in loaded_events:

        event_id = event.get("EventID")

        if event_id in event_counts:
            event_counts[event_id] += 1

        else:
            event_counts[event_id] = 1

    # Return the summary
    return event_counts
