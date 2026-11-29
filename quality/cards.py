"""The dimension cards (spec 131 FR-1, FR-1a, FR-1b): `quality/readers/dimensions.md`, read.

One card per dimension of keel-cloud's registry (eleven since keel-cloud 288), each between its two markers
(`<!-- card:<key>:begin -->` ... `<!-- card:<key>:end -->`). This module is how the rest of the repository reads them:

- `card(key)` -- the whole card between its markers, as the readers are sent it (FR-2: after the persona, before the
  screen, on every screen whose dimension is set) and the adviser is handed it for the row it advises (FR-4);
  `card_for(dimension)` the same, or None where the screen has no dimension or the registry no such row;
- `keys()` -- the cards' keys, in the file's order (the registry's);
- the card's labelled lines, read for the test that holds every card to its registry row (FR-1b,
  `tests/test_dimension_cards_131.py`): `registry_line`, `meaning`, `section`, `sides` (the **For** / **Against** /
  **Neither** lines by code), `escape_line`, `fixed_answer_codes`, `codes`.

The cards are hand-written and reviewed by the founder; nothing here writes them. When the registry moves, the card
moves in the same commit, and the test says which.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

CARDS_PATH = Path(__file__).resolve().parent / "readers" / "dimensions.md"
#: Spec 162 (keel-cloud 272 judgement call 16: "the cards for the three are owed to keel-e2e-eval 162"): the cards'
#: digest since this spec re-cut the solution's three on yes or no (and Frequency's registry line and its example's
#: *What breaks it:*, the card keel-cloud 269 re-cut) -- keel-cloud's own copy (`dimension-cards.md`, `CARDS_SHA256`)
#: is the cloud's to vendor from here. Spec 170 FR-2b: re-pinned after Prevalence's gate sentence was re-cut to keel-cloud
#: 277's vendored card (*In {window}, have you encountered this issue?*, the clause noted, never refused); spec 162's
#: digest was dbcb2196... Spec 175 FR-1 (keel-cloud 288 judgement call 12: "its card stays in the vendored
#: dimension-cards.md; keel-e2e-eval owes its removal"): re-pinned after Commitment's card was retired (eleven cards,
#: five of the money) and Buyer and payer's rows said at 9 words; spec 170's digest was aec2abb9... Spec 177 FR-2
#: (keel-cloud 293 FR-6, D6): re-pinned after section 7 (the follow-up: the founder's wording with its placeholders, its
#: forms, its fallback) was put on the nine rungs' cards, byte for byte as the cloud's `dimension-cards.md` carries it
#: (sha256 a679faf0...); the cloud's copy is still the pre-162 / pre-175 vendoring with section 7 on it, so it differs
#: from this one in `CARDS_MOVED` alone and owes the re-vendor (DRIFT #170); spec 175's digest was c8438957...
#: Spec 179 FR-4 (keel-cloud 295 judgement call 15, 296): re-pinned after the Existing sacrifice card's stranger item was
#: refreshed to 295's FINAL frames (*extra*, *your {persona}*, the unit on both links, the standing share lines) and its
#: section 1 to the registry's meaning, and the Price card's stranger item to 296's one-fee stem, the amortization, the
#: one ladder and the founder's `askedAs` words; keel-cloud 295 vendored spec 178's file byte for byte (`ae7f7b05...`),
#: so its copy now differs in these two cards (`CARDS_MOVED_179`) and owes the re-vendor (DRIFT #172); spec 178's
#: digest was ae7f7b05...
CARDS_SHA256 = "1cd47ecb8d7f76ff826125d0ed415a4d31b1471af934491b72c47c6731891722"
#: The cards spec 162 moved; until keel-cloud vendors them its copy differs from this one in these alone. Spec 170 FR-2b:
#: unchanged -- Prevalence (which keel-cloud 277 re-cut) now reads as the cloud's, so it never joins them.
CARDS_MOVED_162 = ("problem.frequency", "solution.compatibility", "solution.relative_advantage",
                   "solution.adoption_friction")
#: Spec 175 FR-1: the cards this spec moved (Commitment's retired, Buyer and payer's 9 words) and the intro's count
#: (outside the cards) -- until keel-cloud vendors them its copy differs from this one in these too.
CARDS_MOVED_175 = ("commercial.buyer_payer_alignment", "commercial.commitment", "(outside the cards)")
#: Spec 179 FR-4: the two cards this spec refreshed (keel-cloud 295 / 296's final words) -- until keel-cloud vendors
#: them its copy differs from this one in these too.
CARDS_MOVED_179 = ("commercial.existing_sacrifice", "commercial.price")
CARDS_MOVED = CARDS_MOVED_162 + CARDS_MOVED_175 + CARDS_MOVED_179

_BEGIN = re.compile(r"<!-- card:([a-z_.]+):begin -->")
_CODE = re.compile(r"`([a-z][a-z0-9_]*)`")
#: A range of positional codes said in words: `outcome_3` to `outcome_5`.
_RANGE = re.compile(r"`([a-z_]+?)_(\d+)` to `\1_(\d+)`")
_BOLD_LABEL = re.compile(r"\*\*([^*]+?):\*\*")


class CardError(ValueError):
    """The cards file is not what this module reads (a missing marker, a card twice, a section missing)."""


def cards_text(path: Path | None = None) -> str:
    path = Path(path) if path else CARDS_PATH
    if not path.is_file():
        raise CardError(f"no dimension cards at {path} (spec 131 FR-1)")
    return path.read_text(encoding="utf-8")


def keys(text: str | None = None) -> list[str]:
    """Every card's key, in the file's order."""
    return _BEGIN.findall(text if text is not None else cards_text())


def card(key: str, text: str | None = None) -> str:
    """The whole card of `key`: the text between its two markers, stripped -- what a reader and the adviser are sent."""
    text = text if text is not None else cards_text()
    begin, end = f"<!-- card:{key}:begin -->", f"<!-- card:{key}:end -->"
    if text.count(begin) != 1 or text.count(end) != 1 or text.index(begin) > text.index(end):
        raise CardError(f"quality/readers/dimensions.md must carry one `card:{key}:begin` marker and one "
                        f"`card:{key}:end` after it (spec 131 FR-1)")
    return text.split(begin, 1)[1].split(end, 1)[0].strip()


def card_for(dimension: str | None, text: str | None = None) -> str | None:
    """The card a screen of `dimension` is sent (FR-2), or None: a screen with no dimension (context, idea, send, the
    stage page, the Insights screen) gets none, and so does a dimension no card names."""
    if not dimension:
        return None
    text = text if text is not None else cards_text()
    return card(dimension, text) if dimension in keys(text) else None


#: Spec 144 FR-3: the suffix of a Check's second founder shot, taken after the review's band (`check-{dim}-reviewed`,
#: `harness/vectors_screens.REVIEWED_SUFFIX`) -- a screen of its dimension, sent that dimension's card.
REVIEWED_SUFFIX = "-reviewed"


def fold_reviewed(dimension: str | None) -> str | None:
    """Spec 144 FR-3: a screen's dimension with the second shot's suffix taken off (`problem.importance-reviewed` ->
    `problem.importance`), so the reviewed Check is read, carded and tabled as its dimension's; as given otherwise."""
    if isinstance(dimension, str) and dimension.endswith(REVIEWED_SUFFIX):
        return dimension[: -len(REVIEWED_SUFFIX)]
    return dimension


def card_sha(key: str, text: str | None = None) -> str:
    """The sha256 of one card as sent -- what a score file can name beside the key."""
    return hashlib.sha256(card(key, text).encode("utf-8")).hexdigest()


# ----------------------------------------------------------------------------------------- the labelled lines

def registry_line(body: str) -> str:
    """The card's **Registry:** line, whole (to its **Screens:** line), one space between words."""
    match = re.search(r"\*\*Registry:\*\*(.*?)\*\*Screens:\*\*", body, re.S)
    if not match:
        raise CardError("a card without its **Registry:** line")
    return " ".join(match.group(1).split())


def section(body: str, number: int) -> str:
    """Section `number` of a card (`#### 1. What it measures` ... `#### 6. Pitfalls ...`), whole to the next `#### `."""
    match = re.search(rf"^#### {number}\.[^\n]*$", body, re.M)
    if not match:
        raise CardError(f"a card without its section {number}")
    rest = body[match.end():]
    stop = re.search(r"^#### ", rest, re.M)
    return rest[:stop.start() if stop else len(rest)].strip()


def meaning(body: str) -> str:
    """Section 1, *What it measures*: the registry's `meaning`, one line."""
    return " ".join(section(body, 1).split())


def codes(text: str) -> list[str]:
    """The registry codes a stretch of card text carries in backticks, in order; a positional range said in words
    (`outcome_3` to `outcome_5`) read as every code in it."""
    text = _RANGE.sub(lambda m: " ".join(f"`{m.group(1)}_{i}`" for i in range(int(m.group(2)), int(m.group(3)) + 1)),
                      text)
    return _CODE.findall(text)


def _bullets(text: str) -> list[str]:
    out: list[str] = []
    for line in text.splitlines():
        if line.startswith("- "):
            out.append(line[2:])
        elif out and line.startswith("  "):
            out[-1] += " " + line.strip()
    return out


def sides(body: str) -> dict:
    """Section 3's **For** / **Against** / **Neither** lines, by code: `{(variant, side): [codes]}`. A bullet's bold
    labels say the side (*For*, *Against*, *Neither*) and the variant -- what the label names beside the side (*A role
    tested*, *(budget, business)*, *(budget, consumer)*); a label that names no side keeps the one before it (Ability
    to pay's *(budget, consumer)* after its *For (budget, business)*), and a label that names only its side keeps the
    variant before it in the bullet (Buyer and payer's *Against:* after *A role tested -- For:*). The variant of a plain
    **For:** (and of Current solution's **For the belief:**) is `''`."""
    out: dict = {}
    for bullet in _bullets(section(body, 3)):
        labels = list(_BOLD_LABEL.finditer(bullet))
        if not labels or not re.search(r"\b(For|Against|Neither)\b", labels[0].group(1)):
            continue
        side, variant = None, ""
        for i, label in enumerate(labels):
            name = label.group(1)
            found = re.search(r"\b(For|Against|Neither)\b", name)
            if found:
                side = found.group(1).lower()
                named = re.sub(r"\b(For|Against|Neither)\b", "", name).replace("--", " ")
                named = " ".join(re.sub(r"^\s*the belief\b", "", named).split()).strip()
                variant = named or (variant if i else "")      # *Against:* after *A role tested -- For:* is its own
            else:
                variant = " ".join(name.split())
            if "/" in name and side:                      # *For / against on the derived readings*: no codes
                side = None
            stop = labels[i + 1].start() if i + 1 < len(labels) else len(bullet)
            if side:
                out.setdefault((variant, side), []).extend(codes(bullet[label.end():stop]))
    return out


def escape_line(body: str) -> str:
    """Section 4's **Escape:** line, whole, one space between words."""
    match = re.search(r"\*\*Escape:\*\*(.*)", section(body, 4), re.S)
    if not match:
        raise CardError("a card without its **Escape:** line")
    return " ".join(match.group(1).split())


def fixed_answer_codes(body: str) -> list[str]:
    """The codes of the card's **Fixed answers** line (section 2), in order -- its bullet whole, up to the escape the
    line names after them (*then the escape*, *Then *I can't tell**); `[]` where the card names none."""
    for bullet in _bullets(section(body, 2)):
        at = bullet.find("**Fixed answers")
        if at < 0:
            continue
        said = bullet[at:]
        said = re.split(r"[;.]\s+[Tt]hen\b", said, maxsplit=1)[0]
        return list(dict.fromkeys(codes(said)))           # a code said again under a sub-bullet is the same answer
    return []


def differing_cards(theirs: str, ours: str | None = None) -> list[str]:
    """The keys whose card differs between two copies of the cards (`theirs`, keel-cloud's; `ours`, this one), and
    `"(outside the cards)"` where the text around the cards differs -- what a vendored copy still owes."""
    ours = ours if ours is not None else cards_text()
    out = [k for k in keys(ours) if k not in keys(theirs) or card(k, theirs) != card(k, ours)]
    out += [k for k in keys(theirs) if k not in keys(ours)]

    def outside(text: str) -> str:
        for k in keys(text):
            text = text.replace(card(k, text), "")
        return text
    if outside(theirs) != outside(ours):
        out.append("(outside the cards)")
    return out


def solution_cards_at_272(text: str | None = None) -> bool:
    """Spec 162: the solution's three cards are keel-cloud 272's (`yes_no`, `share_yes`) -- the earlier specs' pins on
    their list-and-scale words (233 to 245) skip by name once this holds."""
    text = text if text is not None else cards_text()
    return all("stranger `yes_no`" in registry_line(card(k, text)) for k in
               ("solution.compatibility", "solution.relative_advantage", "solution.adoption_friction"))
