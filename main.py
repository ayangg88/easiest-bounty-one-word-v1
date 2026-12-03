"""Write one carefully chosen word as the bounty entry.

Validate before creating the output directory, then write UTF-8 bytes without
a trailing newline so the entry contains exactly the chosen letters.
"""

from pathlib import Path


WORD = "Apricity"


def validate_word(word: str) -> None:
    """Reject anything other than one UTF-8 word of 1–280 letters."""
    if not isinstance(word, str):
        raise TypeError("The entry must be a string.")
    word.encode("utf-8", errors="strict")
    if not 1 <= len(word) <= 280:
        raise ValueError("The entry must contain 1–280 characters.")
    if not word.strip():
        raise ValueError("The entry must not be blank.")
    if not word.isalpha():
        raise ValueError("The entry must be a single run of letters.")


def main() -> None:
    validate_word(WORD)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(WORD.encode("utf-8"))
    print(f"{len(WORD)} characters")


if __name__ == "__main__":
    main()
