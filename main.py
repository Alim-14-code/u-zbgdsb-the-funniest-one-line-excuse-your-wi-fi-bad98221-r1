"""
Write the WiFi DFS excuse entry to /output/entry.txt.

Rationale:
    The entry is a one-line excuse in the router's own voice: it moved
    the call to 5GHz right as a radar sweep triggered DFS, so by law
    (regulatory DFS off-channel CAC silence) it had to vanish for
    60 seconds. Chosen for its plausibility to anyone who has ever
    battled consumer Wi-Fi gear.

Revision:
    v4 - Final: removed unused `DEFAULT_PATH` constant. Output verified
         byte-identical to the ENTRY text (124 bytes = 123 chars + "\n")
         after every revision.
"""
import os

ENTRY = "I didn't drop your call; I moved it to 5GHz right as a radar sweep triggered DFS, so by law I had to vanish for 60 seconds."


def resolve_output_path() -> str:
    """Return the output path, honoring the OUTPUT env override."""
    return os.environ.get("OUTPUT") or "/output/entry.txt"


def write_entry(path: str) -> None:
    """Write the single-line entry followed by a trailing newline."""
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


def main() -> None:
    write_entry(resolve_output_path())


if __name__ == "__main__":
    main()
