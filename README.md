# WhatsApp Message Sender

A Python CLI tool to send WhatsApp messages via WhatsApp Web — supports both single and bulk sending.

---

## Features

- **Solo Sender** — send a message to one recipient instantly
- **Bulk Sender** — send to up to 5 recipients with logging and rate-limit protection
- Consent-first design with confirmation step before sending
- Automatic logging of sent messages with timestamps and status

---

## Requirements

- Python 3.10+
- Google Chrome installed
- An active WhatsApp account (logged into WhatsApp Web)

---

## Installation

```bash
git clone https://github.com/your-username/whatsapp-sender.git
cd whatsapp-sender
pip install pywhatkit
```

---

## Usage

### Single Message
```bash
python solo_sender.py
```
Prompts for a phone number and message, then opens WhatsApp Web and sends instantly.

### Bulk Message (up to 5 recipients)
```bash
python bulk_sender.py
```
Prompts for a message, up to 5 phone numbers, asks for confirmation, then sends with a 20-second delay between each to avoid rate limits. All attempts are logged to `sent_messages.txt`.

> **Note:** Phone numbers must include the country code, e.g. `+919876543210`

---

## File Structure

```
whatsapp-sender/
├── solo_sender.py       # Send to a single recipient
├── bulk_sender.py       # Send to multiple recipients with logging
├── sent_messages.txt    # Auto-generated log file (gitignored)
├── PyWhatKit_DB.txt     # pywhatkit internal log (gitignored)
├── .gitignore
└── README.md
```

---

## Important Notes

- Only send messages to people who have **explicitly given consent**.
- WhatsApp Web must remain open in the browser during sending.
- This tool uses [pywhatkit](https://github.com/Ankit404butfound/PyWhatKit) under the hood.

---

## License

MIT
