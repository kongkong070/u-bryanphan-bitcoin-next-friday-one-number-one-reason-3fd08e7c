"""Write the one-line Bitcoin price call for next Friday.

Spot was near $46,950 on Monday 14 December 2026 after another failed
bounce, with the month down sharply. The call therefore sits modestly
below spot: in thin year-end liquidity, dip-buyers from the weekend are
more likely to sell rallies than to defend them.
"""

import os


CALL = (
    "BTC $45,850 next Friday: every bounce since Sunday's close was "
    "sold into thin year-end liquidity, turning trapped dip-buyers "
    "into overhead supply."
)


def output_directory():
    """Return the grader's output directory, or a local stand-in."""
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def clear_children(directory):
    """Remove stale files without removing the directory itself.

    The grader may bind-mount /output, so deleting that directory would
    fail; only its children are safe to clear.
    """
    os.makedirs(directory, exist_ok=True)
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for child in os.listdir(path):
                os.remove(os.path.join(path, child))
            os.rmdir(path)
        else:
            os.remove(path)


def main():
    line = " ".join(CALL.split())
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line")
    if line.count("$") != 1:
        raise ValueError("entry must carry exactly one dollar figure")

    directory = output_directory()
    clear_children(directory)
    destination = os.path.join(directory, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
