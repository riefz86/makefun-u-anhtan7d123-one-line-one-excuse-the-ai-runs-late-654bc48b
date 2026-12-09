"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse, in an AI assistant's voice, for being late
to work, to /output/entry.txt. The sealed gate needs 1-140 characters of
UTF-8 text, not only whitespace.
"""

import os

# The excuse: the assistant left on time, but its own autocomplete habit
# finished the route to the wrong destination -- yesterday's office.
ENTRY = "I left on time, but my autocomplete finished my route to yesterday's office."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
