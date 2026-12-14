"""Daily life with AI assistants, in one line under 140 characters."""

import os

LINE = (
    "My AI assistant drafts my apologies to my AI assistant — fair, since "
    "it wrote the original email, cc'd everyone, and called it proactive."
)
LIMIT = 140


def main() -> None:
    assert "\n" not in LINE and 0 < len(LINE) <= LIMIT
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass  # Local runs may have no writable /output; printing still works.
    print(LINE)


if __name__ == "__main__":
    main()
