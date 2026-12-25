"""Write the single entry line for the grader."""

import os

LINE = (
    "Grandma laid out twelve pies, one for each lucky month; "
    "my schedule had nobody booked for June, so while you waited "
    "by the tree, I ate June."
)


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
