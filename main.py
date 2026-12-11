"""The dog reviews living with its owner, Yelp style."""

import os
from pathlib import Path

REVIEW = (
    "★★★★☆ Great couch, terrible management: dinner is 40 minutes "
    "late, walks get cancelled for 'rain,' yet he cries into my fur "
    "and shares his fries, so I renew the lease."
)
LIMIT = 199


def emit() -> None:
    if not 1 <= len(REVIEW) <= LIMIT:
        raise ValueError(f"review is {len(REVIEW)} chars, limit {LIMIT}")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    emit()
