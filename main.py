"""Write one roast of a betraying Wi-Fi network.

The laptop finds a neighbor printer first.
Its own router loses that small race.
Betrayal gets a MAC address here.
Nothing is fetched from any network.
The same bytes come out every run.
"""

import os

LINE = (
    "My laptop finds the neighbor's printer faster than my own router. "
    "Betrayal now has a MAC address.\n"
)


def destination():
    """Pick the output path for this run.

    Graders mount an output folder for entries.
    A local folder usually has no such mount.
    Testing the folder first keeps both simple.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    """Write the fixed roast once."""
    with open(destination(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
