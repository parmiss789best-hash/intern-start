
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

FAQ_FILE = BASE_DIR / "faq.json"
TICKETS_FILE = BASE_DIR / "tickets.json"
FAQ_DATA = []
TICKETS = []

def load_json(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print(f"Error: File not found: {file_path.name}")
        raise SystemExit(1)

    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in file: {file_path.name}")
        raise SystemExit(1)

def save_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def search_faq(query):
    query = query.strip().lower()

    if not query:
        return []

    results = []

        
    for item in FAQ_DATA:
def search_faq(query):
    for item in faq_data:
        query = query.strip().lower()

    if not query:
        return []

    results = []

    for item in faq_data:
        question = item["question"].lower()
        keywords = item["keywords"]

        if query in question or any(
            query in keyword.lower() for keyword in keywords
        ):
            results.append(item)

    results.sort(key=lambda item: item["id"])

    return results

def create_ticket(title, description, tickets):
    if tickets:
        new_id = max(ticket["id"] for ticket in tickets) + 1
    else:
        new_id = 1

    ticket = {
        "id": new_id,
        "title": title,
        "description": description,
        "status": "Open"
    }

    tickets.append(ticket)
    save_json(TICKETS_FILE, tickets)

    return ticket

def get_ticket(ticket_id, tickets):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket

    return None

def show_help():
    print("\nAvailable commands:")
    print("help <search text> - Search the FAQ")
    print("report - Create a new support ticket")
    print("status <ticket id> - Check a ticket")
    print("commands - Show this command guide")
    print("exit - Exit the program")

def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty. Please try again.")

def handle_report(tickets):
    print("\n--- Create a Support Ticket ---")

    title = get_non_empty_input("Enter ticket title: ")
    description = get_non_empty_input("Enter ticket description: ")

    ticket = create_ticket(title, description, tickets)

    print(f"\nTicket created successfully!")
    print(f"Your ticket ID is: {ticket['id']}")

def handle_status(ticket_id, tickets):
    if not ticket_id:
        print("Usage: status <ticket id>")
        return

    try:
        ticket_id = int(ticket_id)
    except ValueError:
        print("Invalid ticket ID. Please enter a number.")
        return

    ticket = get_ticket(ticket_id, tickets)

    if ticket is None:
        print("Ticket not found.")
        return

    print("\n--- Ticket Information ---")
    print(f"ID: {ticket['id']}")
    print(f"Title: {ticket['title']}")
    print(f"Description: {ticket['description']}")
    print(f"Status: {ticket['status']}")

def process_command(command, faq_data, tickets):
    parts = command.strip().split(maxsplit=1)

    if not parts:
        show_help()
        return

    action = parts[0].lower()
    argument = parts[1] if len(parts) > 1 else ""

    if action == "help":
        if not argument:
            show_help()
            return

        results = search_faq(argument)
        if not results:
            print("پاسخ مرتبط پیدا نشد؛ برای ثبت مشکل از report استفاده کنید")
            return

        for item in results:
            print(f"\n[{item['id']}] {item['question']}")
            print(item["answer"])

    elif action == "report":
        handle_report(tickets)

    elif action == "status":
        handle_status(argument, tickets)

    elif action == "commands":
        show_help()

    elif action == "exit":
        return False

    else:
        show_help()

    return True

def main():
    print("Welcome to the Offline Support Assistant!")
    
    faq_data = load_json(FAQ_FILE)
    tickets = load_json(TICKETS_FILE)

    if not isinstance(faq_data, list) or not isinstance(tickets, list):
        print("Error: JSON files must contain arrays.")
        return

    show_help()

    while True:
        command = input("\nEnter command: ")

        if not command.strip():
            show_help()
            continue

        should_continue = process_command(command, faq_data, tickets)

        if should_continue is False:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
