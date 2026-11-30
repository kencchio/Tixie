"""
clipboard.py - Copies text to the clipboard on Windows, macOS and Linux.
Owner: Miko Andrei Pelpinosas

Each operating system has its own built-in clipboard command:
  Windows -> clip
  macOS   -> pbcopy
  Linux   -> wl-copy, xclip or xsel (whichever one is installed)

Before this file existed, Tixie could only copy on Windows.
"""

import platform
import shutil
import subprocess

# The Linux commands we try, in order. Each one reads the text from "input".
LINUX_COMMANDS = (
    ["wl-copy"],
    ["xclip", "-selection", "clipboard"],
    ["xsel", "--clipboard", "--input"],
)


def copy_text(text):
    """Put text on the clipboard. Returns True if it worked, False if not."""
    system = platform.system()

    try:
        if system == "Windows":
            # "clip" reads the piped text as UTF-16.
            subprocess.run("clip", input=text.encode("utf-16-le"), check=True)
            return True

        if system == "Darwin":  # Darwin is the name Python gives to macOS
            subprocess.run(["pbcopy"], input=text.encode("utf-8"), check=True)
            return True

        # Linux (and anything else): use the first clipboard tool we can find.
        for command in LINUX_COMMANDS:
            if shutil.which(command[0]):
                subprocess.run(command, input=text.encode("utf-8"), check=True)
                return True
        return False  # no clipboard tool installed
    except Exception:
        # The tool exists but failed (for example, no display on a server).
        return False


# Quick self-test: run "python clipboard.py", then paste somewhere to check.
if __name__ == "__main__":
    ok = copy_text("Tixie clipboard test")
    print("Copied to the clipboard." if ok else "Could not copy on this computer.")
