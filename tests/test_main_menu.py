"""Test cases for main.py (the menu that joins everything together).

Owner: Ken Sarji Ortega
These make sure the new menu options are wired in and the old ones still work.
The typed answers are faked, and everything is saved in a temporary folder.
"""

import builtins

import main


def run_menu(monkeypatch, tmp_path, answers):
    """Run main.main() with these typed answers, inside a temporary folder."""
    monkeypatch.chdir(tmp_path)
    typed = iter(answers)
    monkeypatch.setattr(builtins, "input", lambda *args: next(typed))
    main.main()


def test_exit_option_ends_the_program(monkeypatch, tmp_path, capsys):
    run_menu(monkeypatch, tmp_path, ["Ken", "5"])
    assert "signing off" in capsys.readouterr().out


def test_wrong_menu_choice_shows_an_error_and_keeps_going(monkeypatch, tmp_path, capsys):
    run_menu(monkeypatch, tmp_path, ["Ken", "9", "5"])
    assert "Please type 1, 2, 3, 4 or 5." in capsys.readouterr().out


def test_menu_lists_the_new_options(monkeypatch, tmp_path, capsys):
    run_menu(monkeypatch, tmp_path, ["Ken", "5"])
    out = capsys.readouterr().out
    assert "Find who hosts a website" in out
    assert "Export all tickets to CSV" in out


def test_export_with_no_tickets_shows_a_note(monkeypatch, tmp_path, capsys):
    run_menu(monkeypatch, tmp_path, ["Ken", "4", "5"])
    assert "no tickets to export" in capsys.readouterr().out


def test_hosting_option_shows_the_provider(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(main, "find_hosting", lambda text: {
        "host": "example.com", "ip": "93.184.216.34", "all_ips": ["93.184.216.34"],
        "details": {"ip": "93.184.216.34", "org": "Example Hosting Inc"}})
    run_menu(monkeypatch, tmp_path, ["Ken", "3", "example.com", "5"])
    assert "Example Hosting Inc" in capsys.readouterr().out


def test_hosting_option_shows_an_error_for_a_bad_name(monkeypatch, tmp_path, capsys):
    run_menu(monkeypatch, tmp_path, ["Ken", "3", "not a website", "5"])
    assert "does not look like a website name" in capsys.readouterr().out


def test_creating_a_ticket_saves_a_file_even_when_offline(monkeypatch, tmp_path, capsys):
    # No internet at all: Tixie must still write a ticket and not crash.
    monkeypatch.setattr(main, "get_public_ip", lambda version: None)
    monkeypatch.setattr(main, "copy_to_clipboard", lambda text: False)
    run_menu(monkeypatch, tmp_path, ["Ken", "1", "Maria", "Slow internet", "5"])
    tickets = list((tmp_path / "tickets").glob("TIX-*.txt"))
    assert len(tickets) == 1
    assert "No public IP found" in tickets[0].read_text(encoding="utf-8")
