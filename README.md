# Tixie

A command-line Python helper for helpdesk technicians. When a user calls with a network problem,
Tixie checks their public IP situation and writes a **ready-to-paste support ticket**.
<<<<<<< HEAD
Made by **BaThreeBonia** for DEVASC Project Activity 3 (Option 2: IPv4/IPv6 Address Application).
=======
Made by **BaThreeBonia** for DEVASC Project Activities 3 and 4.

![Tixie tests](https://github.com/kencchio/Tixie/actions/workflows/tests.yml/badge.svg)
>>>>>>> 3c191f6f81e775231312ba3915c476b28e511e8e

## What it does

- Finds the computer's public **IPv4** and **IPv6** address
- Gets the **ISP, ASN, location (with country code) and timezone** for that address
- Says in plain English whether the network is **dual-stack, IPv4 only, IPv6 only, or offline**
- Remembers the last check and tells you if the **IP or ISP changed** since the previous ticket
- Writes a **timestamped ticket** and saves it as a text file in the `tickets/` folder
- Looks up **any other public IP** you type in (invalid and private addresses are caught)
<<<<<<< HEAD
- Handles problems: no internet, no IPv6, or the free API's daily limit (the ticket is still written)
=======
- Shows a **progress bar** while it checks, then a **connection check** (green tick or red cross for each address, and how long it took)
- **Copies the ticket to the clipboard** so you can paste it straight into a helpdesk (Windows, macOS and Linux)
- Shows extra details for any IP: UTC offset, postal code, currency, calling code and languages
- Handles problems: no internet, no IPv6, or the free API's daily limit (the ticket is still written)
- **New in Activity 4:** finds **who hosts a website** (type `example.com`, get the provider, ASN and location of its IP)
- **New in Activity 4:** **exports all tickets to one CSV file** that opens in Excel or Google Sheets
- **New in Activity 4:** clipboard copy now works on **macOS and Linux**, not just Windows
>>>>>>> 3c191f6f81e775231312ba3915c476b28e511e8e

## What a ticket looks like

```
=========== TIXIE SUPPORT TICKET ===========
Ticket ID:    TIX-20261115-182030
Created:      2026-11-15 18:20 (UTC+0800)
Technician:   Ken
User:         Maria
Issue:        Slow internet

--- NETWORK SNAPSHOT ---
Public IPv4:  203.0.113.5
Public IPv6:  Not available
IP status:    IPv4 only (no working IPv6 on this network)
ISP / Org:    Example ISP
ASN:          AS64500
Location:     Quezon City, Metro Manila, Philippines (PH)
Timezone:     Asia/Manila
Since last:   No change since the last ticket (2026-11-15 17:55).

--- TECHNICIAN NOTES ---

=============================================
```

## How to run it

1. Install Python 3 from https://www.python.org (on Windows, tick **"Add python.exe to PATH"**).
2. Open a terminal in this folder and install the two libraries:

   ```
   pip install -r requirements.txt
   ```

3. Start the app:

   ```
   python main.py
   ```

<<<<<<< HEAD
4. Type your name, then pick an option: `1` creates a ticket, `2` looks up another IP, `3` exits.

Tickets are saved in a `tickets/` folder that Tixie creates by itself.
=======
4. Type your name, then pick an option: `1` creates a ticket, `2` looks up another IP, `3` finds who hosts a website,
   `4` exports all tickets to a CSV file, `5` exits.
   After option 1, the ticket is already on your clipboard. Press Ctrl+V to paste it.

Tickets are saved in a `tickets/` folder that Tixie creates by itself. The CSV export is saved there too, as `tixie_tickets.csv`.
On Linux, the clipboard needs one of `wl-copy`, `xclip` or `xsel` to be installed.

## Running the tests

The test cases are in the `tests/` folder and use **pytest**. They do not use the internet.

```
pip install -r requirements.txt -r requirements-dev.txt
python -m pytest
```

| Test file | What it checks |
| --- | --- |
| `tests/test_validate.py` | Valid, invalid and private IP addresses |
| `tests/test_api.py` | ipify and ipapi.co replies, errors and the daily limit (faked) |
| `tests/test_report.py` | Ticket text, ticket number and the connectivity verdict |
| `tests/test_history.py` | Saving the last check and spotting changes |
| `tests/test_clipboard.py` | The right copy command for Windows, macOS and Linux (faked) |
| `tests/test_export.py` | Reading tickets and writing the CSV file |
| `tests/test_hosting.py` | Cleaning website names, DNS lookup and the hosting provider (faked) |
| `tests/test_main_menu.py` | The menu: every option, errors, and a ticket while offline |

## CI/CD pipeline

The file `.github/workflows/tests.yml` is a **GitHub Actions** pipeline. It starts by itself on every push to `main` and on every pull request into `main`:

1. **test** job: get the code, set up Python 3.12, install the libraries, check that the code compiles, then run all the tests.
2. **package** job: only after `test` passes on `main`, it zips the app and saves it as a downloadable artifact.

Branch protection on `main` requires the **test** check to pass (and one review) before a pull request can be merged, so a change that breaks something cannot reach `main`.
>>>>>>> 3c191f6f81e775231312ba3915c476b28e511e8e

## Files

| File | What it does | Owner |
| --- | --- | --- |
<<<<<<< HEAD
| `main.py` | Starts the app and runs the menu | Miko Andrei Pelpinosas |
| `api.py` | Gets data from the ipify and ipapi.co APIs | Ken Sarji Ortega |
| `report.py` | Builds the ticket text and saves it to a file | Jon Christian Bobis |
| `display.py` | Shows the menu, tables, tickets and messages in color | Jon Christian Bobis |
| `history.py` | Remembers the last check and spots changes | Miko Andrei Pelpinosas |
| `validate.py` | Checks that a typed IP address is valid and public | Miko Andrei Pelpinosas |
=======
| `main.py` | Starts the app and runs the menu | Ken Sarji Ortega |
| `api.py` | Gets data from the ipify and ipapi.co APIs | Ken Sarji Ortega |
| `report.py` | Builds the ticket text and saves it to a file | Jon Christian Bobis |
| `display.py` | Shows the menu, tables, tickets and messages in color | Jon Christian Bobis |
| `history.py` | Remembers the last check and spots changes | Jon Christian Bobis |
| `validate.py` | Checks that a typed IP address is valid and public | Ken Sarji Ortega |
| `hosting.py` | Finds who hosts a website (new in Activity 4) | Ken Sarji Ortega |
| `export.py` | Exports all tickets to one CSV file (new in Activity 4) | Jon Christian Bobis |
| `clipboard.py` | Copies text on Windows, macOS and Linux (new in Activity 4) | Miko Andrei Pelpinosas |
| `tests/` | The pytest test cases (see above) | All three |
| `.github/workflows/tests.yml` | The GitHub Actions CI/CD pipeline | Miko Andrei Pelpinosas |
| `pytest.ini`, `requirements-dev.txt` | Test settings and the test library (`pytest`) | Miko Andrei Pelpinosas |
>>>>>>> 3c191f6f81e775231312ba3915c476b28e511e8e
| `requirements.txt` | The libraries to install (`requests`, `rich`) | |

Each file can also be run on its own (for example `python api.py`) as a quick test.

## APIs used

- **ipify** (https://www.ipify.org): `api.ipify.org` for IPv4 and `api6.ipify.org` for IPv6. No key needed.
- **ipapi.co** (https://ipapi.co): `https://ipapi.co/<ip>/json/` for address details. No key needed, but the free tier has a daily limit.

## How to continue this project

<<<<<<< HEAD
To add a feature, create a new branch from `main`, make your changes, and open a pull request.
Another team member reviews it before it's merged.

## Backlog (future features for Project Activity 4)

- [ ] Copy the ticket to the clipboard automatically
- [ ] "Before and after" mode: compare a snapshot before and after a fix (router reboot, VPN on)
- [ ] Check the IPs in a log file and flag ones from unexpected countries
- [ ] Add a website name and report who hosts it
- [ ] Export all tickets to one CSV file
- [ ] Simple window-based version (GUI)
=======
To add a feature, create a new branch from `main`, make your changes, add test cases for it in `tests/`, and open a pull request.
The pipeline runs the tests automatically, and another team member reviews it. It can only be merged when the tests pass.

## Backlog

Done in Project Activity 4:

- [x] Add a website name and report who hosts it
- [x] Export all tickets to one CSV file
- [x] Clipboard copy for Mac and Linux

Still to do:

- [ ] "Before and after" mode: compare a snapshot before and after a fix (router reboot, VPN on)
- [ ] Check the IPs in a log file and flag ones from unexpected countries
- [ ] Simple window-based version (GUI)
- [ ] Run the tests on Windows and macOS in the pipeline too
>>>>>>> 3c191f6f81e775231312ba3915c476b28e511e8e

## Team

- Ken Sarji Ortega (scrum leader)
- Jon Christian Bobis (recorder)
<<<<<<< HEAD
- Miko Andrei Pelpinosas (architecture owner)
=======
- Miko Andrei Pelpinosas (architecture owner; tests and CI/CD pipeline)
>>>>>>> 3c191f6f81e775231312ba3915c476b28e511e8e
