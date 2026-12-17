
import csv
import json

MAX_ATTEMPTS = 3

def process_events(events):
    seen = set()
    results = []

    for event in events:
        event_id = event.get("event_id")

        if not event_id:
            continue

        if event_id in seen:
            continue

        seen.add(event_id)

        attempt = int(event.get("attempt", 0))
        status = event.get("status", "").lower()

        if attempt < 1 or attempt > MAX_ATTEMPTS:
            result = "Invalid attempt"
        elif status == "pending" and attempt < MAX_ATTEMPTS:
            attempt += 1
            result = "Retry scheduled"
        elif status == "pending":
            result = "Maximum retries reached"
        else:
            result = "Processed"

        output = event.copy()
        output["attempt"] = attempt
        output["result"] = result
        results.append(output)

    return results


def run_tests(events):
    tests = []

    normal = process_events(events)
    tests.append(["T01", "Normal input",
                  "24 records processed", 
                  f"{len(normal)} records processed"])

    empty = process_events([])
    tests.append(["T02", "Empty input",
                  "0 records", f"{len(empty)} records"])

    invalid_event = [{
        "event_id": "TEST-001",
        "lead_id": "TEST-LEAD",
        "segment": "Small business",
        "status": "pending",
        "attempt": 4
    }]

    invalid = process_events(invalid_event)
    observed = invalid[0]["result"]

    tests.append(["T03", "Invalid attempt",
                  "Invalid attempt", observed])

    return tests


with open("practice-data.csv", newline="") as file:
    events = list(csv.DictReader(file))

results = process_events(events)

with open("processed_output.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=list(results[0].keys())
    )
    writer.writeheader()
    writer.writerows(results)

tests = run_tests(events)

with open("retry_dedup_tests.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["test_id", "test_case", "expected", "observed"])
    writer.writerows(tests)

print("Retry and Deduplication completed!")
print("Input records:", len(events))
print("Output records:", len(results))
print("Validation tests:", len(tests))
print("Output files created successfully.")
