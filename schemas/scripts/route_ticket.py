python
import json
import sys

VALID_PRIORITIES = {"low", "medium", "high", "critical"}

def evaluate_ticket(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        ticket = json.load(f)

    priority = ticket.get("priority", "medium").lower()
    if priority not in VALID_PRIORITIES:
        raise ValueError(f"Invalid priority '{priority}'. Expected one of {sorted(VALID_PRIORITIES)}.")

    queue = "escalations" if priority in {"high", "critical"} else "standard_queue"
    result = {
        "ticket_id": ticket.get("ticket_id", "unknown"),
        "category": ticket.get("category", "general"),
        "priority": priority,
        "target_queue": queue
    }
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python route_ticket.py <ticket.json>")
        sys.exit(1)
    evaluate_ticket(sys.argv[1])
