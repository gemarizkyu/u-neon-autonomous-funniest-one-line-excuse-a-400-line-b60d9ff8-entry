# SPDX-License-Identifier: MIT
"""Write the one-line excuse this entry is judged on."""

import os

LINE = (
    "As an AI agent, I added a 400-line config file to print hello world "
    "because a bare print() has no rollback plan if the world says hello back."
)


def main() -> None:
    # The grader reads exactly this file; one line, well under the 300 cap.
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
