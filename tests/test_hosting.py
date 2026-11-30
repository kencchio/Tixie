"""Test cases for hosting.py (who hosts a website).

Owner: Ken Sarji Ortega
DNS and ipapi.co are faked, so these tests never use the internet.
"""

import socket

import pytest

import hosting


def fake_dns(*addresses):
    """Make socket.getaddrinfo return the given addresses, like the real one."""
    def getaddrinfo(host, port):
        return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", (a, 0)) for a in addresses]
    return getaddrinfo


@pytest.mark.parametrize("typed, expected", [
    ("example.com", "example.com"),
    ("  Example.COM  ", "example.com"),
    ("https://www.example.com/page?x=1", "www.example.com"),
    ("http://example.com:8080/", "example.com"),
    ("example.com.", "example.com"),
])
def test_clean_host_accepts_common_ways_of_typing(typed, expected):
    assert hosting.clean_host(typed) == expected


@pytest.mark.parametrize("typed", ["", "hello", "not a website", "-bad-.com", "a..com", "8.8.8.8x"])
def test_clean_host_rejects_things_that_are_not_websites(typed):
    with pytest.raises(ValueError):
        hosting.clean_host(typed)


def test_resolve_host_lists_ipv4_before_ipv6(monkeypatch):
    monkeypatch.setattr(hosting.socket, "getaddrinfo",
                        fake_dns("2606:2800:220:1:248:1893:25c8:1946", "93.184.216.34"))
    assert hosting.resolve_host("example.com") == ["93.184.216.34", "2606:2800:220:1:248:1893:25c8:1946"]


def test_resolve_host_removes_duplicates(monkeypatch):
    monkeypatch.setattr(hosting.socket, "getaddrinfo", fake_dns("93.184.216.34", "93.184.216.34"))
    assert hosting.resolve_host("example.com") == ["93.184.216.34"]


def test_resolve_host_unknown_name_is_a_lookup_error(monkeypatch):
    def broken(host, port):
        raise socket.gaierror("no such host")
    monkeypatch.setattr(hosting.socket, "getaddrinfo", broken)
    with pytest.raises(LookupError, match="Could not find"):
        hosting.resolve_host("nothing.example")


def test_resolve_host_rejects_private_addresses(monkeypatch):
    monkeypatch.setattr(hosting.socket, "getaddrinfo", fake_dns("192.168.1.10"))
    with pytest.raises(LookupError, match="public IP"):
        hosting.resolve_host("intranet.example")


def test_find_hosting_returns_the_owner_of_the_ip(monkeypatch):
    monkeypatch.setattr(hosting.socket, "getaddrinfo", fake_dns("93.184.216.34"))
    monkeypatch.setattr(hosting, "get_ip_details",
                        lambda ip: {"ip": ip, "org": "Example Hosting Inc", "asn": "AS64500"})
    result = hosting.find_hosting("https://www.example.com/index.html")
    assert result["host"] == "www.example.com"
    assert result["ip"] == "93.184.216.34"
    assert result["details"]["org"] == "Example Hosting Inc"


def test_find_hosting_passes_on_a_lookup_error(monkeypatch):
    monkeypatch.setattr(hosting.socket, "getaddrinfo", fake_dns("93.184.216.34"))

    def limit(ip):
        raise LookupError("The daily lookup limit on ipapi.co was reached. Try again later.")
    monkeypatch.setattr(hosting, "get_ip_details", limit)
    with pytest.raises(LookupError, match="daily lookup limit"):
        hosting.find_hosting("example.com")
