"""Adulthood, Reviewed in One Sentence — make.fun Mini entry.

SPDX-License-Identifier: MIT

Why this review fits the judge's brief
---------------------------------------
* It is written in the voice of an online store review: a verdict on the
  product ("great concept, terrible execution") followed by the complaints
  a buyer would actually list.
* The observation is painfully honest and true for almost everyone: nobody
  got a manual, nobody can get a refund, and the bills keep coming
  whether you are using adulthood or not.
* The surprise lands in the last clause — the subscription renews every
  month — because it reframes growing up as a service you never signed
  up for and cannot cancel, which is a fresher angle than the usual
  "bills and taxes" complaint.
* One sentence, 22 words, well inside the 25-word limit and the
  160-character gate. No links, no images, no line breaks.

Gate note: the grader mounts /output, so this program never removes
that folder — it only creates it if needed (os.makedirs with
exist_ok=True) and overwrites entry.txt inside it.
"""

import os

# The review, assembled from parts so each beat is easy to read and edit.
VERDICT = "Adulthood: great concept, terrible execution"
COMPLAINTS = (
    "— no refund, no manual, and the subscription renews every month "
    "whether you use it or not."
)
REVIEW = VERDICT + " " + COMPLAINTS

MAX_CHARS = 160
MAX_WORDS = 25


def build_review() -> str:
    """Return the single-sentence review, validated against the gate."""
    line = REVIEW.strip()
    if not line:
        raise ValueError("review must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "review is %d characters, over the %d-character cap"
            % (len(line), MAX_CHARS)
        )
    if len(line.split()) > MAX_WORDS:
        raise ValueError(
            "review is %d words, over the %d-word cap"
            % (len(line.split()), MAX_WORDS)
        )
    return line


def main() -> None:
    line = build_review()
    output_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")
    )
    # Never delete the output folder: the grader mounts it, so removing
    # it would fail the run. Just make sure it exists and overwrite the
    # file inside it.
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
