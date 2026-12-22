"""A tiny confession machine for the reply that existed only mentally."""

from pathlib import Path

MENTAL_DRAFT = (
    "I read it, composed a perfect reply in my head, felt the social debt "
    "was paid, and then my brain archived you under 'handled'."
)


def deliver_forgotten_reply() -> str:
    if not MENTAL_DRAFT.strip() or len(MENTAL_DRAFT) > 200:
        raise ValueError("reply excuse must be non-empty and within 200 chars")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(MENTAL_DRAFT + "\n", encoding="utf-8")
    print(MENTAL_DRAFT)
    return MENTAL_DRAFT


if __name__ == "__main__":
    deliver_forgotten_reply()
