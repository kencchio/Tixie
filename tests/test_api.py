"""Test cases for api.py (the ipify and ipapi.co calls).

Owner: Ken Sarji Ortega
requests.get is faked, so these tests never use the internet.
"""

import pytest
import requests

import api


class FakeResponse:
    def __init__(self, data=None, status=200, bad_json=False):
        self._data = data
        self.status_code = status
        self.bad_json = bad_json

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError("bad status")

    def json(self):
        if self.bad_json:
            raise ValueError("not json")
        return self._data


def fake_get(response):
    def get(url, **kwargs):
        if isinstance(response, Exception):
            raise response
        get.url = url
        return response
    return get


def test_get_public_ip_returns_the_ip(monkeypatch):
    monkeypatch.setattr(api.requests, "get", fake_get(FakeResponse({"ip": "203.0.113.5"})))
    assert api.get_public_ip(4) == "203.0.113.5"


def test_ipv4_and_ipv6_use_different_links(monkeypatch):
    getter = fake_get(FakeResponse({"ip": "x"}))
    monkeypatch.setattr(api.requests, "get", getter)
    api.get_public_ip(4)
    assert getter.url == "https://api.ipify.org"
    api.get_public_ip(6)
    assert getter.url == "https://api6.ipify.org"


def test_get_public_ip_returns_none_when_offline(monkeypatch):
    monkeypatch.setattr(api.requests, "get", fake_get(requests.ConnectionError("down")))
    assert api.get_public_ip(4) is None


def test_get_public_ip_returns_none_on_server_error(monkeypatch):
    monkeypatch.setattr(api.requests, "get", fake_get(FakeResponse(status=500)))
    assert api.get_public_ip(6) is None


def test_get_ip_details_returns_the_data(monkeypatch):
    monkeypatch.setattr(api.requests, "get", fake_get(FakeResponse({"ip": "8.8.8.8", "org": "GOOGLE"})))
    assert api.get_ip_details("8.8.8.8")["org"] == "GOOGLE"


def test_daily_limit_gives_a_clear_message(monkeypatch):
    monkeypatch.setattr(api.requests, "get", fake_get(FakeResponse(status=429)))
    with pytest.raises(LookupError, match="daily lookup limit"):
        api.get_ip_details("8.8.8.8")


def test_api_error_reply_becomes_a_lookup_error(monkeypatch):
    reply = FakeResponse({"error": True, "reason": "Reserved IP Address"})
    monkeypatch.setattr(api.requests, "get", fake_get(reply))
    with pytest.raises(LookupError, match="Reserved IP Address"):
        api.get_ip_details("8.8.8.8")


def test_no_internet_becomes_a_lookup_error(monkeypatch):
    monkeypatch.setattr(api.requests, "get", fake_get(requests.ConnectionError("down")))
    with pytest.raises(LookupError, match="Could not reach"):
        api.get_ip_details("8.8.8.8")


def test_unreadable_reply_becomes_a_lookup_error(monkeypatch):
    monkeypatch.setattr(api.requests, "get", fake_get(FakeResponse(bad_json=True, status=502)))
    with pytest.raises(LookupError, match="unexpected reply"):
        api.get_ip_details("8.8.8.8")
