"""Test cases for history.py (remembers the last check).

Owner: Jon Christian Bobis
"""

from datetime import datetime

import pytest

import history


@pytest.fixture
def temp_history(tmp_path, monkeypatch):
    """Point history.py at a temporary folder so tests never touch real tickets."""
    monkeypatch.setattr(history, "TICKET_FOLDER", str(tmp_path / "tickets"))
    monkeypatch.setattr(history, "HISTORY_FILE", str(tmp_path / "tickets" / "history.json"))
    return tmp_path


OLD = {"ipv4": "203.0.113.5", "ipv6": None, "isp": "Example ISP", "time": "2026-11-15 18:00"}


def test_load_last_is_none_when_there_is_no_file(temp_history):
    assert history.load_last() is None


def test_save_then_load_returns_the_same_data(temp_history):
    now = datetime(2026, 11, 15, 18, 30)
    history.save_last("203.0.113.5", "2001:db8::1", "Example ISP", now)
    last = history.load_last()
    assert last == {"ipv4": "203.0.113.5", "ipv6": "2001:db8::1",
                    "isp": "Example ISP", "time": "2026-11-15 18:30"}


def test_broken_history_file_is_treated_as_first_time(temp_history):
    (temp_history / "tickets").mkdir()
    (temp_history / "tickets" / "history.json").write_text("{ not json", encoding="utf-8")
    assert history.load_last() is None


def test_first_ticket_has_nothing_to_compare():
    text = history.compare_with_last(None, "1.1.1.1", None, "X")
    assert "First ticket" in text


def test_no_change_is_reported_with_the_old_time():
    text = history.compare_with_last(OLD, "203.0.113.5", None, "Example ISP")
    assert text == "No change since the last ticket (2026-11-15 18:00)."


def test_changed_ipv4_is_reported():
    text = history.compare_with_last(OLD, "198.51.100.7", None, "Example ISP")
    assert "Public IPv4 changed: 203.0.113.5 -> 198.51.100.7" in text


def test_new_ipv6_is_reported_from_none():
    text = history.compare_with_last(OLD, "203.0.113.5", "2001:db8::1", "Example ISP")
    assert "Public IPv6 changed: none -> 2001:db8::1" in text


def test_failed_isp_lookup_is_not_reported_as_a_change():
    text = history.compare_with_last(OLD, "203.0.113.5", None, None)
    assert "ISP" not in text
    assert text.startswith("No change")


def test_several_changes_are_joined_together():
    text = history.compare_with_last(OLD, "198.51.100.7", None, "Other ISP")
    assert "Public IPv4 changed" in text and "ISP changed" in text and "; " in text
