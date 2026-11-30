"""Test cases for export.py (all tickets to one CSV file).

Owner: Jon Christian Bobis
"""

import csv

import export
import report
from datetime import datetime, timedelta, timezone

NOW = datetime(2026, 11, 15, 18, 20, 30, tzinfo=timezone(timedelta(hours=8)))


def write_ticket(folder, ticket_id, user, ipv4="203.0.113.5"):
    """Use the real report.py to write a ticket, so the two files stay in step."""
    text = report.build_report(ticket_id, NOW, "Ken", user, "Slow internet", ipv4, None,
                               {"org": "Example ISP", "asn": "AS64500", "city": "Quezon City",
                                "country_name": "Philippines", "country_code": "PH",
                                "timezone": "Asia/Manila"}, "No change.")
    path = folder / f"{ticket_id}.txt"
    path.write_text(text + "\n", encoding="utf-8")
    return path


def read_rows(csv_path):
    with open(csv_path, newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def test_read_ticket_gets_the_fields(tmp_path):
    path = write_ticket(tmp_path, "TIX-20261115-182030", "Maria")
    row = export.read_ticket(str(path))
    assert row["Ticket ID"] == "TIX-20261115-182030"
    assert row["User"] == "Maria"
    assert row["Public IPv4"] == "203.0.113.5"
    assert row["ISP / Org"] == "Example ISP"
    assert row["Created"] == "2026-11-15 18:20 (UTC+0800)"   # contains a colon: must stay whole


def test_export_writes_one_row_per_ticket(tmp_path):
    write_ticket(tmp_path, "TIX-20261115-182030", "Maria")
    write_ticket(tmp_path, "TIX-20261115-190000", "Jose", ipv4="198.51.100.7")
    csv_path, count = export.export_tickets(str(tmp_path))
    assert count == 2
    rows = read_rows(csv_path)
    assert [r["User"] for r in rows] == ["Maria", "Jose"]
    assert rows[1]["Public IPv4"] == "198.51.100.7"


def test_export_has_the_expected_columns(tmp_path):
    write_ticket(tmp_path, "TIX-20261115-182030", "Maria")
    csv_path, _ = export.export_tickets(str(tmp_path))
    with open(csv_path, newline="", encoding="utf-8-sig") as file:
        header = next(csv.reader(file))
    assert header == export.FIELDS


def test_no_tickets_means_no_file(tmp_path):
    csv_path, count = export.export_tickets(str(tmp_path))
    assert (csv_path, count) == (None, 0)
    assert not (tmp_path / export.CSV_NAME).exists()


def test_history_file_and_old_exports_are_not_counted(tmp_path):
    write_ticket(tmp_path, "TIX-20261115-182030", "Maria")
    (tmp_path / "history.json").write_text("{}", encoding="utf-8")
    export.export_tickets(str(tmp_path))
    _, count = export.export_tickets(str(tmp_path))   # second export must not read the first CSV
    assert count == 1
