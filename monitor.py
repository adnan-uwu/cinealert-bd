import os
import re
import smtplib
import sys
from email.message import EmailMessage
from pathlib import Path

import requests
from bs4 import BeautifulSoup

URLS = [
    "https://starcineplex.com/movies?status=coming-soon",
    "https://starcineplex.com/showtimes",
]
TITLE_PATTERN = re.compile(r"avengers\s*[:\-–—]?\s*doomsday", re.IGNORECASE)
STATE_FILE = Path(".state/avengers-doomsday-alerted")


def fetch_page(url):
    response = requests.get(
        url,
        timeout=25,
        headers={"User-Agent": "CineAlertBD/1.0 (public listing checker)"},
    )
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    visible_text = " ".join(soup.stripped_strings)
    # Keep raw HTML too: some sites include listing data in embedded JSON.
    return visible_text + " " + response.text


def send_email():
    sender = os.environ.get("GMAIL_ADDRESS")
    app_password = os.environ.get("GMAIL_APP_PASSWORD")
    recipient = os.environ.get("ALERT_EMAIL")

    missing = [
        name for name, value in {
            "GMAIL_ADDRESS": sender,
            "GMAIL_APP_PASSWORD": app_password,
            "ALERT_EMAIL": recipient,
        }.items() if not value
    ]
    if missing:
        print("Title found, but email is not configured. Missing: " + ", ".join(missing))
        return False

    message = EmailMessage()
    message["Subject"] = "CineAlert BD: Avengers: Doomsday spotted on Star Cineplex"
    message["From"] = sender
    message["To"] = recipient
    message.set_content(
        "CineAlert BD found Avengers: Doomsday in a Star Cineplex public listing.\n\n"
        "Check the official pages now:\n"
        "Coming Soon: https://starcineplex.com/movies?status=coming-soon\n"
        "Showtimes: https://starcineplex.com/showtimes\n\n"
        "This alert does not confirm seats are available or reserve tickets. Please verify directly."
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=30) as smtp:
        smtp.login(sender, app_password.replace(" ", ""))
        smtp.send_message(message)
    print("Alert email sent.")
    return True


def main():
    matches = []
    errors = []

    for url in URLS:
        try:
            page = fetch_page(url)
            found = bool(TITLE_PATTERN.search(page))
            print(f"{url} -> {'TITLE FOUND' if found else 'not found'}")
            if found:
                matches.append(url)
        except requests.RequestException as exc:
            print(f"Could not check {url}: {exc}")
            errors.append(url)

    if matches:
        if STATE_FILE.exists():
            print("The title was already alerted; skipping duplicate email.")
            return 0
        if send_email():
            STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
            STATE_FILE.write_text("\n".join(matches) + "\n", encoding="utf-8")
            return 0
        # Do not write the marker if email setup failed; a later run can retry.
        return 1

    if errors and len(errors) == len(URLS):
        print("Both pages failed to load. No alert decision could be made.")
        return 1

    print("No matching listing found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())