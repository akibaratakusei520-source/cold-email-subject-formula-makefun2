"""A reusable cold-email subject-line formula plus one example."""

import os

LINE = (
    "Formula: {Name}, {specific gain} for {company} without {pain}? "
    "Example: Maya, 14 extra demos for Acme this month without new hires?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
