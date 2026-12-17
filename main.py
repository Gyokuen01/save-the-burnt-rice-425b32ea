#!/usr/bin/env python3
"""Save the burnt rice: one line, three kitchen steps, 280 characters max."""

LINE = (
    "1) Kill the heat and don't stir — scraping drags the scorched bottom "
    "through every grain. 2) Scoop the clean top rice into a fresh pot, "
    "lay a slice of bread on it, lid on for 10 minutes to soak up the "
    "smoke. 3) Fluff with a fork, squeeze over lemon, serve like nothing happened."
)


def main() -> None:
    assert len(LINE) <= 280, f"line is {len(LINE)} characters, over the 280 limit"
    print(LINE)


if __name__ == "__main__":
    main()
