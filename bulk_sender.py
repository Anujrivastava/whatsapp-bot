import sys
import time

try:
    import pywhatkit as kit
except ImportError:
    print("Missing dependency: pywhatkit")
    print("Install it with: python -m pip install pywhatkit")
    sys.exit(1)

LOG_FILE = "sent_messages.txt"
MAX_RECIPIENTS = 5


def log_message(phone_number: str, message: str, status: str) -> None:
    """Append a record of each send attempt to the log file."""
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] To: {phone_number} | Status: {status} | Message: {message}\n")


def send_whatsapp_message(phone_number: str, message: str) -> bool:
    """Send a WhatsApp message to one number. Returns True on success."""
    if not phone_number.startswith("+"):
        raise ValueError(f"Phone number '{phone_number}' must start with '+' and include country code.")

    print(f"\n  Sending to {phone_number}...")
    kit.sendwhatmsg_instantly(phone_number, message, wait_time=15, tab_close=True, close_time=3)
    print(f"  ✓ Sent to {phone_number}")
    return True


def get_consented_numbers() -> list[str]:
    """Prompt the user to enter up to MAX_RECIPIENTS phone numbers."""
    print(f"\nEnter up to {MAX_RECIPIENTS} recipient phone numbers.")
    print("Only enter numbers of people who have given you consent to receive this message.")
    print("Press Enter without typing to stop adding numbers.\n")

    numbers = []
    while len(numbers) < MAX_RECIPIENTS:
        prompt = f"  Recipient {len(numbers) + 1} (or press Enter to finish): "
        number = input(prompt).strip()

        if not number:
            break

        if not number.startswith("+"):
            print("  ✗ Must start with '+' and country code (e.g. +919876543210). Try again.")
            continue

        if number in numbers:
            print("  ✗ That number is already in the list. Skipping.")
            continue

        numbers.append(number)
        print(f"  ✓ Added {number}")

    return numbers


def main() -> None:
    print("WhatsApp Bulk Message Sender")
    print("-----------------------------")
    print("NOTE: Only send messages to people who have explicitly given consent.\n")

    # Collect message
    message = input("Enter the message to send to all recipients:\n> ").strip()
    if not message:
        print("Message cannot be empty.")
        return

    # Collect recipient numbers
    numbers = get_consented_numbers()
    if not numbers:
        print("\nNo recipients entered. Exiting.")
        return

    # Confirm before sending
    print(f"\n{'─'*40}")
    print(f"Message : {message}")
    print(f"Recipients ({len(numbers)}):")
    for n in numbers:
        print(f"  • {n}")
    print(f"{'─'*40}")
    confirm = input("Send to all? (yes/no): ").strip().lower()
    if confirm != "yes":
        print("Cancelled.")
        return

    # Send to all recipients
    print(f"\nOpening WhatsApp Web. Do not close the browser.\n")
    success_count = 0
    fail_count = 0

    for i, number in enumerate(numbers):
        try:
            send_whatsapp_message(number, message)
            log_message(number, message, "SUCCESS")
            success_count += 1
        except Exception as error:
            print(f"  ✗ Failed to send to {number}: {error}")
            log_message(number, message, f"FAILED: {error}")
            fail_count += 1

        # Wait between sends to avoid triggering WhatsApp rate limits
        if i < len(numbers) - 1:
            print(f"  Waiting 20 seconds before next send...")
            time.sleep(20)

    # Summary
    print(f"\n{'─'*40}")
    print(f"Done. ✓ {success_count} sent  ✗ {fail_count} failed")
    print(f"Log saved to: {LOG_FILE}")


if __name__ == "__main__":
    main()