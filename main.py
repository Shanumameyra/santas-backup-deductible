"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

Writes one line naming Santa's backup reindeer to /output/entry.txt.
The name is an insurance joke: he is only called when the night gets
expensive, and the paperwork alone has already turned his nose red.
"""

LINE = (
    "Meet Deductible, Santa's backup reindeer — only called when the "
    "night gets expensive, nose already red from the paperwork."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
