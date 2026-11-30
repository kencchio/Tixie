"""Test cases for report.py (builds and saves the support ticket).

Owner: Jon Christian Bobis
"""

from datetime import datetime, timedelta, timezone

import pytest

import report

NOW = datetime(2026, 11, 15, 18, 20, 30, tzinfo=timezone(timedelta(hours=8)))
DETAILS = {"org": "Example ISP", "asn": "AS64500", "city": "Quezon City",
           "region": "Metro Manila", "country_name": "Philippines",
           "country_code": "PH", "timezone": "Asia/Manila"}


def make(ipv4="203.0.113.5", ipv6=None, details=DETAILS):
    return report.build_report("TIX-20261115-182030", NOW, "Ken", "Maria",
                               "Slow internet", ipv4, ipv6, details, "No change.")


def test_ticket_id_comes_from_the_date_and_time():
    assert report.make_ticket_id(NOW) == "TIX-20261115-182030"


@pytest.mark.parametrize("ipv4, ipv6, expected", [
    ("203.0.113.5", "2001:db8::1", "Dual-stack"),
    ("203.0.113.5", None, "IPv4 only"),
    (None, "2001:db8::1", "IPv6 only"),
    (None, None, "No public IP found"),
])
def test_ip_status_verdicts(ipv4, ipv6, expected):
    assert report.ip_status(ipv4, ipv6).startswith(expected)


def test_ticket_contains_the_main_fields():
    text = make()
    for expected in ["TIXIE SUPPORT TICKET", "TIX-20261115-182030", "Technician:   Ken",
                     "User:         Maria", "Issue:        Slow internet",
                     "Public IPv4:  203.0.113.5", "Example ISP", "AS64500",
                     "Quezon City, Metro Manila, Philippines (PH)", "Asia/Manila"]:
        assert expected in text


def test_missing_ipv6_says_not_available():
    assert "Public IPv6:  Not available" in make()


def test_ticket_still_works_when_details_are_missing():
    # This happens when ipapi.co fails or the daily limit is reached.
    text = make(details={})
    assert "ISP / Org:    Not available" in text
    assert "Location:     Not available" in text


def test_ticket_still_works_when_offline():
    text = make(ipv4=None, ipv6=None, details=None)
    assert "Public IPv4:  Not found" in text
    assert "No public IP found" in text


def test_save_report_writes_a_text_file(tmp_path, monkeypatch):
    monkeypatch.setattr(report, "TICKET_FOLDER", str(tmp_path / "tickets"))
    path = report.save_report("TIX-1", "hello ticket")
    assert path.endswith("TIX-1.txt")
    with open(path, encoding="utf-8") as file:
        assert file.read() == "hello ticket\n"
