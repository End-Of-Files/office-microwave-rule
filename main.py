"""Write one polite rule for the shared office microwave to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
RULE = "Please don't abandon your leftovers in my belly: I believe in second chances, not second cultures."


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(RULE, encoding="utf-8")


if __name__ == "__main__":
    main()
