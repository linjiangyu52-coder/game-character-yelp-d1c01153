"""Write a one-line Yelp review from a game character about its player.

The review rates the player one star for pausing mid-boss to change the
character's hat: a concrete habit, a body count of outfits, and a dragon
who has started judging the fashion show instead of the fight.
"""

import os

MAX_CHARS = 199

REVIEW = (
    "★☆☆☆☆: My player pauses mid-boss to change my hat. "
    "I have died in 41 outfits, three formal. "
    "The dragon has begun holding up scorecards."
)


def validate(review: str) -> str:
    """Return the review unchanged if it fits the competition gate."""
    if not review.strip():
        raise ValueError("review must not be blank")
    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")
    if len(review) > MAX_CHARS:
        raise ValueError(f"review is {len(review)} chars, over {MAX_CHARS}")
    if "★" not in review:
        raise ValueError("review must carry its star rating")
    return review


def main() -> None:
    review = validate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(review)
    print(review)
    print(f"({len(review)} characters)")


if __name__ == "__main__":
    main()
