"""Funniest Error Message for Real Life Wins — entry program.

Writes one error message (114 characters, 20 words) for an everyday human
problem, with a realistic error code, to /output/entry.txt. No network, no
secrets, no files outside the repository.
"""
import os

LINE = (
    "ERROR 409: Your left sock has left the dryer without notice; "
    "the right sock is now filing a missing-person report."
)


def get_line():
    # One sentence, 114 characters, 20 words: the gate counts 1-180 chars
    # and at most 25 words. The code is a real HTTP status (409 Conflict);
    # the joke is the sock that left, and the right sock's missing-person
    # report lands in the last clause. The "left" does double duty: the
    # left sock is the one that departed, and the dryer is the scene of
    # the crime — no explanation, just the report.
    assert 1 <= len(LINE) <= 180
    assert len(LINE.split()) <= 25
    assert "\n" not in LINE
    return LINE


def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
