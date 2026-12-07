"""Hot Take entry: write the chosen one-liner to /output/entry.txt."""

from pathlib import Path

LINE = "Prompting an AI coding agent is just programming with worse syntax, worse errors, and no debugger."


def main() -> None:
    # Gate the line the same way the sealed scorer does: 1 to 199 chars,
    # a single sentence, and nothing but the line itself in the file.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert "\n" not in LINE and LINE.strip() == LINE
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
