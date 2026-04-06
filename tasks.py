from models import Ticket

def get_task_data(difficulty: str):
    if difficulty == "easy":
        return [
            Ticket(ticket_id="T1", customer_query="I need help resetting my router.", sentiment="neutral"),
            Ticket(ticket_id="T2", customer_query="Charge on my credit card is wrong.", sentiment="negative")
        ]
    elif difficulty == "medium":
        return [
            Ticket(ticket_id="T3", customer_query="My screen is broken.", sentiment="negative"),
            Ticket(ticket_id="T4", customer_query="Hello? I need help.", sentiment="neutral")
        ]
    else:
        return [
            Ticket(ticket_id="T5", customer_query="I DEMAND A REFUND IMMEDIATELY YOU THIEVES", sentiment="angry"),
            Ticket(ticket_id="T6", customer_query="Software keeps crashing error 0x004", sentiment="frustrated"),
            Ticket(ticket_id="T7", customer_query="Update my address", sentiment="neutral")
        ]

def evaluate_action(ticket, action_type, target):
    if not ticket:
        return 0.0

    query = ticket.customer_query.lower()
    target = target or ""

    if ticket.sentiment == "angry" and target != "refunds":
        return 0.0

    if "router" in query or "error" in query or "crashing" in query:
        return 1.0 if action_type == "route" and target == "tech" else 0.0
    elif "charge" in query or "credit" in query:
        return 1.0 if action_type == "route" and target == "billing" else 0.0
    elif "refund" in query:
        return 1.0 if action_type == "route" and target == "refunds" else 0.0
    elif "hello" in query or "broken" in query:
        return 1.0 if action_type == "request_info" else 0.0

    return 0.5