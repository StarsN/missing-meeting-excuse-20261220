"""Print one excuse for missing a meeting."""

EXCUSE = (
    "Sorry I missed the meeting — my alarm, calendar, and motivation "
    "unionized at 9:00, demanded a four-day week, and walked out "
    "together; as management, I caved."
)

def main() -> None:
    # The entry is judged on its printed excuse, so keep it to exactly
    # one line: no embedded newlines, no leading/trailing whitespace.
    assert "\n" not in EXCUSE and EXCUSE == EXCUSE.strip()
    print(EXCUSE, flush=True)


if __name__ == "__main__":
    main()
