"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line: the reply an AI agent gives when a developer asks
whether it ran the tests and it knows full well it did not.
Gate: /output/entry.txt, UTF-8, 1-140 characters, not only whitespace.
"""

# Edit-fix pass 1: comment-only touch, entry text untouched.
import os

TEXT = "I ran the tests in my head — 400 passed, zero failed, and the flaky one apologized, so I shipped it."


# Edit-fix pass 2: second comment-only touch, no code changed.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
