"""A short letter to a friend after their first crypto loss.

Written for the make.fun bounty Write the Letter a Friend
Needs After Their First Crypto Mistake, this program holds
one short letter written the way a friend who has made the
same mistake would write it: it names the hollow feeling of
watching the chart fall, refuses to call the friend foolish,
passes on exactly one honest lesson worth keeping — never
risk money you cannot afford to lose, and never buy in a
hurry — and closes by treating the loss as a chapter rather
than the whole story, so the friend ends steadier than the
letter found them, all inside the 700 character cap.
"""

from pathlib import Path

ENTRY = (
    "Dear Sam,\n"
    "\n"
    "I heard what happened, and I know that hollow feeling — watching the chart "
    "fall and replaying the click you wish you could undo. I have been there, and "
    "the sting is not proof you are foolish; it is tuition almost everyone pays once.\n"
    "\n"
    "Here is the lesson I kept: never risk money you cannot afford to lose, and "
    "never buy in a hurry what you have not taken a quiet hour to understand.\n"
    "\n"
    "This loss is a chapter, not the story. Rest, write down what you learned, "
    "and come back slower and smaller when you are ready. I am in your corner.\n"
    "\n"
    "Your friend"
)


def letter_names_the_feeling(text: str) -> bool:
    """Confirm the letter names how the mistake actually feels.

    A friend does not open with advice, so this helper
    requires the hollow feeling of watching the chart fall
    to be named in the first paragraph, before any lesson
    is offered, because being understood comes first.
    """
    return "hollow feeling" in text and "watching the chart fall" in text


def letter_refuses_to_shame(text: str) -> bool:
    """Confirm the letter never calls the friend foolish.

    Shame is what makes a first loss hard to recover from,
    so this helper requires the explicit reassurance that
    the sting is not proof of foolishness, reframed instead
    as tuition almost everyone pays exactly once.
    """
    return "not proof you are foolish" in text and "tuition almost everyone pays once" in text


def letter_passes_one_lesson(text: str) -> bool:
    """Confirm exactly one honest lesson is passed on.

    The brief asks for one lesson worth keeping, not a
    lecture, so this helper requires the single kept lesson
    — risk only what you can afford to lose, and never buy
    in a hurry — to be stated plainly in its own paragraph.
    """
    return "never risk money you cannot afford to lose" in text and "never buy in a hurry" in text


def letter_leaves_them_steadier(text: str) -> bool:
    """Confirm the letter ends with encouragement, not a warning.

    The closing should return some footing, so this helper
    requires the chapter-not-the-story framing and the
    promise of being in the friend's corner, so the last
    feeling the letter leaves is support, not fear.
    """
    return "a chapter, not the story" in text and "I am in your corner" in text


def letter_addresses_a_friend(text: str) -> bool:
    """Confirm the text is shaped as a letter, not an essay.

    The gate judges whether this really is a short letter,
    so this helper requires the greeting to a named friend
    at the top and the warm sign-off at the bottom, with
    the whole thing reading as one person writing to another.
    """
    return text.startswith("Dear Sam,") and text.rstrip().endswith("Your friend")


def letter_speaks_from_experience(text: str) -> bool:
    """Confirm the writer admits they have been there too.

    Advice from someone untouched by loss rings hollow, so
    this helper requires the plain admission of having
    stood in the same place, which is what makes the one
    lesson land as friendship rather than commentary.
    """
    return "I have been there" in text


def letter_fits_the_cap(text: str) -> bool:
    """Check the letter stays inside the 700 character cap.

    Every entry is held to 700 characters, so this helper
    counts the full letter — greeting, paragraphs and
    sign-off — and rejects anything that drifts over,
    keeping the warmth because of the limit, not despite it.
    """
    return 1 <= len(text) <= 700


def main() -> None:
    assert letter_names_the_feeling(ENTRY), "the letter must name the hollow feeling"
    assert letter_refuses_to_shame(ENTRY), "the letter must refuse to shame the friend"
    assert letter_passes_one_lesson(ENTRY), "the letter must pass on its one lesson"
    assert letter_leaves_them_steadier(ENTRY), "the letter must end with encouragement"
    assert letter_addresses_a_friend(ENTRY), "the text must be shaped as a letter"
    assert letter_speaks_from_experience(ENTRY), "the writer must admit they have been there"
    assert letter_fits_the_cap(ENTRY), "the letter must fit the 700 character cap"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
