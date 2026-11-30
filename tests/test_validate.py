"""Test cases for validate.py (the IP address checker).

Owner: Miko Andrei Pelpinosas
These tests need no internet. Run them with:  python -m pytest
"""

import pytest

from validate import PrivateAddressError, check_ip


def test_valid_ipv4_is_returned():
    assert check_ip("8.8.8.8") == "8.8.8.8"


def test_valid_ipv6_is_returned():
    assert check_ip("2001:4860:4860::8888") == "2001:4860:4860::8888"


def test_spaces_around_the_address_are_removed():
    assert check_ip("  1.1.1.1  ") == "1.1.1.1"


@pytest.mark.parametrize("text", ["192.168.1.300", "hello", "", "1.2.3", "8.8.8.8.8"])
def test_invalid_text_raises_value_error(text):
    with pytest.raises(ValueError):
        check_ip(text)


@pytest.mark.parametrize("text", ["192.168.1.10", "10.0.0.1", "172.16.5.4", "127.0.0.1", "::1"])
def test_private_and_reserved_addresses_raise_private_error(text):
    with pytest.raises(PrivateAddressError):
        check_ip(text)


def test_private_error_is_checked_before_value_error():
    # main.py catches PrivateAddressError first, so it must be a kind of ValueError.
    assert issubclass(PrivateAddressError, ValueError)
