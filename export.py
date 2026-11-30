"""
export.py - Exports all saved Tixie tickets to one CSV file.
Owner: Jon Christian Bobis

Every ticket is saved as a text file in the tickets/ folder (see report.py).
This file reads them all and writes one row per ticket, so the whole
history can be opened in Excel or Google Sheets.
"""

import csv
import glob
import os

TICKET_FOLDER = "tickets"
CSV_NAME = "tixie_tickets.csv"

# The ticket lines we copy into the CSV. They match the labels in report.py.
FIELDS = ["Ticket ID", "Created", "Technician", "User", "Issue",
          "Public IPv4", "Public IPv6", "IP status", "ISP / Org",
          "ASN", "Location", "Timezone", "Since last"]


def read_ticket(path):
    """Read one ticket text file and return its fields as a dictionary."""
    row = {}
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            # A ticket line looks like "Public IPv4:  203.0.113.5".
            label, separator, value = line.partition(":")
            if separator and label.strip() in FIELDS:
                row[label.strip()] = value.strip()
    return row


def export_tickets(folder=TICKET_FOLDER):
    """Write every ticket in the folder to one CSV file.

    Returns (csv_path, number_of_tickets). If there are no tickets yet,
    no file is written and the number is 0.
    """
    # Only real tickets (TIX-....txt). This skips history.json and old exports.
    paths = sorted(glob.glob(os.path.join(folder, "TIX-*.txt")))
    if not paths:
        return None, 0

    csv_path = os.path.join(folder, CSV_NAME)
    # utf-8-sig adds a small marker so Excel shows special characters correctly.
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        for path in paths:
            writer.writerow(read_ticket(path))  # missing fields become empty

    return csv_path, len(paths)


# Quick self-test: run "python export.py" after you have made some tickets.
if __name__ == "__main__":
    path, count = export_tickets()
    if count:
        print(f"Exported {count} ticket(s) to {path}")
    else:
        print("No tickets found yet. Make one with main.py first.")
