"""Cat's Out-of-Office entry.

Writes one line to /output/entry.txt: the out-of-office email auto-reply
Biscuit the cat set up while Dana is away in Lisbon. The cat has promoted
itself to supervisor, moved every meeting to 3 a.m. in the hallway, and
put its empty 5:58 bowl at the top of the agenda.
"""

import os

# The winning line, picked from eight candidates (see candidates.md in the
# work folder): nine concrete specifics in 161 characters, cat voice
# throughout, no stock cat puns.
ENTRY_LINE = (
    "Dana's in Lisbon until Aug 14, so I, Biscuit, her supervisor since "
    "2021, moved all meetings to 3 a.m. in the hallway; agenda item one: "
    "my bowl was empty at 5:58."
)

DEFAULT_OUTPUT_DIR = "/output"


def output_path():
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR if set, else /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(output_dir, "entry.txt")


def main():
    # One line, UTF-8, well inside the gate's 1-200 character limit.
    assert 1 <= len(ENTRY_LINE) <= 200
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
