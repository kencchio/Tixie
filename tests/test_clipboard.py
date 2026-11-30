"""Test cases for clipboard.py (copy to the clipboard on any computer).

Owner: Miko Andrei Pelpinosas
No real clipboard is used: the operating system and the commands are faked.
"""

import clipboard


class FakeRun:
    """Remembers how subprocess.run was called, so we can check it."""

    def __init__(self, fail=False):
        self.calls = []
        self.fail = fail

    def __call__(self, command, input=None, check=False):
        self.calls.append((command, input))
        if self.fail:
            raise OSError("clipboard tool failed")


def test_windows_uses_clip_with_utf16(monkeypatch):
    fake = FakeRun()
    monkeypatch.setattr(clipboard.platform, "system", lambda: "Windows")
    monkeypatch.setattr(clipboard.subprocess, "run", fake)
    assert clipboard.copy_text("hi") is True
    assert fake.calls == [("clip", "hi".encode("utf-16-le"))]


def test_macos_uses_pbcopy(monkeypatch):
    fake = FakeRun()
    monkeypatch.setattr(clipboard.platform, "system", lambda: "Darwin")
    monkeypatch.setattr(clipboard.subprocess, "run", fake)
    assert clipboard.copy_text("hi") is True
    assert fake.calls == [(["pbcopy"], b"hi")]


def test_linux_uses_the_first_tool_that_is_installed(monkeypatch):
    fake = FakeRun()
    monkeypatch.setattr(clipboard.platform, "system", lambda: "Linux")
    monkeypatch.setattr(clipboard.shutil, "which",
                        lambda name: "/usr/bin/xclip" if name == "xclip" else None)
    monkeypatch.setattr(clipboard.subprocess, "run", fake)
    assert clipboard.copy_text("hi") is True
    assert fake.calls == [(["xclip", "-selection", "clipboard"], b"hi")]


def test_linux_without_any_tool_returns_false(monkeypatch):
    fake = FakeRun()
    monkeypatch.setattr(clipboard.platform, "system", lambda: "Linux")
    monkeypatch.setattr(clipboard.shutil, "which", lambda name: None)
    monkeypatch.setattr(clipboard.subprocess, "run", fake)
    assert clipboard.copy_text("hi") is False
    assert fake.calls == []


def test_a_failing_tool_returns_false_instead_of_crashing(monkeypatch):
    monkeypatch.setattr(clipboard.platform, "system", lambda: "Darwin")
    monkeypatch.setattr(clipboard.subprocess, "run", FakeRun(fail=True))
    assert clipboard.copy_text("hi") is False
