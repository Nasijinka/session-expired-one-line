"""Write the one-line expired-session notice to /output/entry.txt."""

import os

LINE = (
    "Your session expired. Log in again: for your security, we stopped "
    "an intruder—you, mid-sentence, holding the only copy of the good version."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
