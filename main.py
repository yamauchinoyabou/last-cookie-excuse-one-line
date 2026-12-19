"""Prints the contest entry line for Last Cookie Excuse: A One-Line Comedy Bout."""

from pathlib import Path

ENTRY_LINE = "At 2:11 AM I ate Aunt Ruth's last gingerbread man to keep the plate even; by 2:14 she canceled my $640 flight home."


def write_entry(line: str) -> None:
    content = f"{line}\n"
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.write_text(content, encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    print(ENTRY_LINE)
    write_entry(ENTRY_LINE)


if __name__ == "__main__":
    main()
