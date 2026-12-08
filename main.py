from pathlib import Path

REASON_PART = "I renamed every variable to data2 because data1 was already taken by the future"
PRINCIPLE_PART = "and consistency matters more than readability."
TEXT = ", ".join((REASON_PART, PRINCIPLE_PART))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
