"""Write the alarm clock's funniest excuse to /output/entry.txt."""

EXCUSE = "I rang once, hit snooze on myself, and woke up an hour later blaming you."


def main() -> None:
    import os

    # The harness only judges 1-100 character entries; refuse to write
    # anything outside that range rather than submitting a dead entry.
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 100:
        raise ValueError(f"excuse must be 1-100 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
