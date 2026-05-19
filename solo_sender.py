import sys
import time

try:
    import pywhatkit as kit
except ImportError:
    print("Missing dependency: pywhatkit")
    print("Install it with: python -m pip install pywhatkit")
    sys.exit(1)


def send_whatsapp_message(phone_number: str, message: str) -> None:
    """Send a WhatsApp message using WhatsApp Web."""
    # pywhatkit expects the phone number in international format with a leading +
    if not phone_number.startswith("+"):
        raise ValueError("Phone number must start with '+' and include the country code.")

    print("Opening WhatsApp Web in your browser...")
    print("Please log in if needed and do not close the browser while the message is sent.")

    # sendwhatmsg_instantly opens WhatsApp Web and sends the message immediately
    kit.sendwhatmsg_instantly(phone_number, message, wait_time=15, tab_close=False, close_time=3)
    print("Message should be sent. If the browser stayed open, check WhatsApp Web for confirmation.")


def main() -> None:
    print("WhatsApp Message Sender")
    print("------------------------")

    phone_number = input("Enter recipient phone number (with country code, e.g. +1234567890): ").strip()
    message = input("Enter message text: ").strip()

    if not phone_number or not message:
        print("Phone number and message are required.")
        return

    try:
        send_whatsapp_message(phone_number, message)
    except Exception as error:
        print(f"Failed to send message: {error}")
        print("Make sure the number is correct and that you have a working internet connection.")


if __name__ == "__main__":
    main()
