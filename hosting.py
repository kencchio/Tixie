"""
hosting.py - Finds out who hosts a website.
Owner: Ken Sarji Ortega

Steps:
  1. Clean up what the user typed (for example "https://www.example.com/page").
  2. Ask the internet's address book (DNS) for the website's IP address.
  3. Use api.get_ip_details() to see which company owns that IP address.

The company that owns the IP address is usually the hosting provider.
"""

import ipaddress
import re
import socket

from api import get_ip_details

# A website name is made of labels (letters, numbers, hyphens) separated by dots.
HOST_PATTERN = re.compile(r"^(?=.{1,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$")


def clean_host(text):
    """Turn what the user typed into a plain website name, like "example.com".

    Raises ValueError if it doesn't look like a website name.
    """
    host = text.strip().lower()
    host = re.sub(r"^[a-z]+://", "", host)   # remove "https://"
    host = host.split("/")[0]                # remove everything after the first "/"
    host = host.split("?")[0]
    host = host.split(":")[0]                # remove a port like ":8080"
    host = host.rstrip(".")                  # remove a trailing dot

    if not HOST_PATTERN.match(host):
        raise ValueError(f"'{text.strip()}' does not look like a website name (try example.com).")
    return host


def resolve_host(host):
    """Return the public IP addresses of a website, IPv4 first.

    Raises LookupError if the name can't be found.
    """
    try:
        results = socket.getaddrinfo(host, None)
    except socket.gaierror:
        raise LookupError(f"Could not find {host}. Check the spelling and your internet connection.")

    addresses = []
    for result in results:
        address = result[4][0]
        if address not in addresses:
            addresses.append(address)

    # Keep only public addresses, because only those can be looked up online.
    addresses = [a for a in addresses if ipaddress.ip_address(a).is_global]
    if not addresses:
        raise LookupError(f"{host} does not have a public IP address.")

    # IPv4 addresses are listed before IPv6 addresses.
    addresses.sort(key=lambda a: ipaddress.ip_address(a).version)
    return addresses


def find_hosting(text):
    """Find who hosts a website.

    Returns a dictionary with: host, ip, all_ips, details.
    Raises ValueError for a bad name, or LookupError if a lookup fails.
    """
    host = clean_host(text)
    addresses = resolve_host(host)
    details = get_ip_details(addresses[0])   # who owns the first address?
    return {"host": host, "ip": addresses[0], "all_ips": addresses, "details": details}


# Quick self-test: run "python hosting.py" to look up a website.
if __name__ == "__main__":
    for example in ["https://www.python.org/downloads", "not a website"]:
        try:
            result = find_hosting(example)
            print(f"{result['host']} -> {result['ip']} -> {result['details'].get('org')}")
        except (ValueError, LookupError) as error:
            print(f"{example!r}: {error}")
