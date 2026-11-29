"""The AI interviewer leg (spec 044; keel-cloud 094 at contract 16, `InferenceCharge` 9; keel-web 069): after S-006's
links made on Sent (its contacts leg until spec 150) the founder's project gets its interviewer -- Saskia since spec 083 (Chukwu since 058, Tito before), recorded once by the
stack's fake renderer -- and the leg walks everything 094 and 069 say about it: the recording's one charge, the persona
line through RECORDING to READY, the links that wait for it (`INTERVIEWER_NOT_READY`) and the text link that never
does, the spoken order of every role's clips, the solution passage's three facts, no founder's word (spec 073: none written, the thanks the default), *Try it yourself* writing nothing,
an AI-interviewer link's clips served with HTTP Range and answered with `heard` / `how`, a Let-them-choose link
answered in writing, the change of face for 400 credits, its refusal at a low balance, and the pilot ask -- the last
line of every role, its Yes counted where a text link's is. S-005 walks the short form: the recording, READY, one AI
link served.

Spec 161 (keel-cloud 269 / 270, keel-web 258): the corpus journeys' links serve no film, so their gate keeps the framed
clause and their walk keeps its order -- the film link's order (the opening, the screener, the film, *Begin*, the gate:
`interviewer_screens.FILM_LINK_ORDER`) and the gate's fixed words (`interviewer_screens.GATE_WORDS`) are walked on the
story links of `make e2e-157` (`evals/three_views_strangers.py`). The classifier guard reads Frequency on its five rows
(`classifier_guard.FREQUENCY_CONTROLS`, `fixed_five`).

**The founder's door is a stand-in** (judgement call 148): the journey's founder is on their own AI (the scripted
runtime built the project), and an account on its own AI records nothing -- `POST lock` writes no recording and its
receipt carries no `interviewer` (contract 16), `GET interviewer` and every AI link answer `INTERVIEWER_NEEDS_CREDITS`.
A Keel's-AI founder's lock on this stack would hand its RESPONDENT_QUESTIONS job to Keel's own Anthropic account, which
has no key here, so no lock on Keel's door ever reaches READY. So the leg asserts the own-AI refusals first, stands the
founder on Keel's door with a fresh grant (spec 043's stand-in, keyed `e2e-eval:044:`), and records the interviewer the
one way contract 16 gives a locked project with none -- `POST interviewer/face`, *"on a project locked before spec 094
(NOT_RECORDED) this is the first recording, gated and charged at the same price"* -- then puts the founder back on
their own door in a `finally`. On the remote profile only the own-AI refusals run.

**The scripts are on no route**: `ClipRef` carries an id, a URL and a length, so the spoken order, the solution passage
and the founder's word are read from the recording keel-cloud stored (`stack/ledger.recording`, a plain `SELECT` of
three paths of the project's document).

**Since spec 048 (keel-cloud 099 + keel-web 072, contract 18; 19 since 051) the stranger's walk is the answer path**: the intro's
*Test your mic* (a sound -> *Your mic works.*, spec 170), no *That's my answer* anywhere, every spoken answer read by the cloud's
classifier -- the stack's FakeClassifier, left real behind the page (judgement call 1) -- a confident read **held** and
gone on by itself, a correction and one word two labels carry asked *Is that right?*, a word of protest in a hold, Back
from the next question with the answer changed by a tap; before the link is answered the classifier guard sends the
152 spoken-answer cases carried onto its own items (`harness/classifier_guard.py`), Try it yourself asks its own
founder's route, and S-006 answers one more AI link from the recorded path on the wire (silence, the fake transcriber,
`how` RECORDED).

**Since spec 049 (keel-cloud 100 + keel-web 073) the page hears them out**: nothing is lit or filled while they speak,
and an utterance is read after a 1.5 s quiet gap, every final of the window joined. The guard's copy carries 100's 18
`readaloud` cases (170 in all); one question is answered the way people do -- its first words read aloud as a final,
then the option's own words as a final within a second -- and the leg holds one read of both, nothing lit between
(IM19); the first pick-two is answered by taps that wait for *Save and next* (IM20); the pilot's spoken yes is held
and goes on with no *Finish*; and the recorded link's pilot ask is written down through `transcribe` as the page
does it (DRIFT #91).

**Since spec 050 (keel-cloud 101 + 102, keel-web 074 + 075)**: every role's opening says whose idea it is and the
route, and the problem and idea passages close on *Take a moment* and the count (a plain assertion on the stored
scripts); on S-006 a recording seeded in the old words re-renders them at no charge on the first read (FR-5); the walk
lets the 2 s beat after each of those passages pass and holds what it drew (IM21) and the 4 s gap (no length
encoded); the story ends by the pause on S-005 and by its *Save and next* on S-006 (IM22); a yes to *Is that right?* is
held (IM15); *Microphone off* after the thanks (and on the dry run's End); and the recorded link's pilot yes is written
down now that keel-cloud 102 serves `transcribe` until the opt-in (DRIFT #91 resolved).

**Since spec 051 (keel-cloud 103, contract 19 on the interview side; keel-web 076)**: after the last item's hold the
page asks the cloud's follow-up route; the leg holds the rung and the words to the harness's own walk (`LADDER`,
`first_rung`), walks two windows by way of Back -- S-005's browser path by the pause then by *Save and next*, S-006's
recorded path (the recogniser refusing, the seam's recorder) 4 s after the last sound, then left silent to the cap and
skipped -- checks Try it yourself's twin route and the recorded link's follow-up on the wire, every role's FOLLOW_UP
clips and their free backfill (stand-in 5), and the consent line (IM23-IM27).

**Since spec 074 (keel-web 115 + 116, keel-cloud 136: one recorded path)**: the browser's recogniser is retired, so
every spoken window -- the hello, every question, the hold, the story, the follow-up, the pilot ask -- is recorded and
written down; the seam's recording carries the words said (`ivs.SPEECH_SEAM`), keel-cloud 136's fake transcriber hears
them, and each closed answer is read by `interview/answer` (`how` RECORDED; no `classify` is sent). The `not-allowed`
leg goes: S-005's follow-up says the line into both windows (by the pause, then by *Save and next*, then *End* in that
hold: the pilot ask after *End* records on the kept stream, keel-web 116 FR-2), S-006's makes a sound and then leaves the
second window silent to its cap. *Microphone off* is read once the done screen shows it, and the microphone's release
follows the thank-you's end (116 FR-1).

**Since spec 094 (keel-web 132 FR-2, keel-cloud 157)**: where the server serves `recordOnSend: true` (staging's overlay,
`KEEL_V2_INTERVIEWER_LOCK_RECORD_OPTIONAL`) the lock card draws one switch, *Record {face} at lock · 400 credits*, on by
default. The leg's first step reads the lock as `leg_lock` walked it (`j.screens["L1"]`, `Corridor.lock_switch`):
whether the switch was drawn and its state, never turned off, and the lock body with no `recordOnSend` flag
(`record["lock"]`, on both profiles). The local stack never sets the variable, so there the switch is recorded absent.

Every rule is scored by `evals/interviewer_marks.py` over the record this leg builds (`interviewer.json` and
`interviewer-marks.json` in the run bundle); the leg fails when an owed mark is unmet. No model runs, no vendor is
called and no money is spent anywhere here.
"""

from __future__ import annotations

import json
import re
import time
import uuid
from pathlib import Path
from typing import Any, Callable

import requests

from evals import interviewer_marks as marks
from harness import classifier_guard as guard
from harness import interview_charge as charge
from harness import interviewer_fake as fake
from harness import interviewer_screens as ivs
from harness import interviews_screens as iv
from harness import story_screens as ss
from harness import vectors_screens as vs_screens
from harness import vectors_script as vs
from stack import cloud_log
from stack import ledger as stack_ledger

SPEC = "044"
#: What the stack's fake transcriber hears for any recording over the silence floor (`stack/cloud.py`
#: KEEL_INTERVIEWER_FAKE_TRANSCRIPT; keel-cloud 099 FakeTranscriber's `otherwise`).
FAKE_TRANSCRIPT = "yes"
#: Spec 074 (keel-web 115 FR-1): every spoken answer takes the recorded path, so the page sends `how` RECORDED for each
#: (SPOKEN was the browser recogniser's, retired with it).
SPOKEN_HOW = "RECORDED"
#: Spec 083 (keel-cloud 143): the two studio faces -- the first recording is the face that is not the preselected one,
#: the last card (SASKIA, as CHUKWU was to LIVIA under 110's four), and the change goes to the preselected face
#: (DAPHNE), which is therefore a change and not the default. Both read from the fake, never a literal.
FIRST_FACE = next(f for f in reversed(fake.FACES) if f != fake.PRESELECTED)
CHANGED_FACE = fake.PRESELECTED
#: Spec 058 FR-2 / FR-3: how long a tapped hello (4.6-5.4 s) is waited for to end -- on the remote profile the 90 s
#: navigation timeout, as the welcome's mp4 is (a clip over the wire may take its time to load).
HEAR_WAIT_S = 20
HEAR_WAIT_REMOTE_S = 90
#: Spec 154 FR-1 (keel-cloud 250): the balance New project is refused at -- under one project (1,000).
NINE_HUNDRED = 900
#: Spec 094's low balance for the change of face -- retired with the change (IM11), kept for the record.
LOW_BALANCE = 100
#: Spec 154 FR-1 (keel-cloud 250 FR-7): the person whose text link is served with the owner at 0.
ZERO_PERSON = "Someone the founder knows, served at zero"
AI_PERSON = "Someone the founder knows, by voice"
#: Spec 075 FR-5 (keel-cloud 144 FR-1, keel-web 126 FR-2): the founder's story on Try it yourself -- said into the
#: story's window, written down through `POST /v2/projects/{id}/interviewer/transcribe` on the gate's id (the stack's
#: fake hears the words the recording carries) and taken as the story, never a miss.
DRY_RUN_STORY = "Last spring we waited six weeks for one approved invoice to be paid."
#: The words a dry run's story read as a miss before keel-web 126 (an empty transcript), and 126's free-window words.
DRY_RUN_MISS_WORDS = (ivs.AI_REASON_NO_MATCH, ivs.AI_REASON_DIDNT_CATCH, ivs.AI_SECOND_MISS_FREE)
CHOICE_PERSON = "Someone the founder knows, who picks"
#: Spec 076 FR-5 (keel-cloud 145 FR-5, keel-web 127 FR-3): the AI link's person who taps the story's chip, which ends it.
CHIP_PERSON = "Someone the founder knows, who can't recall one"
#: Spec 048 (keel-cloud 099 FR-4 / FR-7): an AI link answered from the recorded path, on the wire.
RECORDED_PERSON = "Someone the founder knows, whose browser records"
#: Spec 088 FR-3 (keel-cloud 156): two text links made while the balance is under one interview -- the first is begun
#: once the balance covers it, the second never is.
WAITING_PERSONS = ("Someone the founder knows, whose link waits", "Someone else the founder knows, whose link waits")
#: keel-cloud 099 judgement call 1: under 12 KiB of audio/webm is silence -- never transcribed, never classified. One
#: byte under, and one well over (what the stack's fake transcriber hears for it is `FAKE_TRANSCRIPT`).
SILENT_WEBM = b"\x1a\x45\xdf\xa3" + b"\x00" * (12 * 1024 - 5)
SOUNDED_WEBM = b"\x1a\x45\xdf\xa3" + b"\x01" * (16 * 1024)
TEXT_PERSON = "Someone the founder knows, in writing"
#: Spec 073 FR-2 (keel-web 113 FR-2): *A word from you* is hidden, so no founder writes a word -- the leg's own `PUT
#: word` after the lock (call 149's `FOUNDERS_WORD`) is dropped with it, and IM5 holds the thank-you's default words.

#: keel-web 069's page objects (`harness/interviewer_screens.py`), built in spec 044 once 069 merged at `d23895f`.
WEB_069_FOLLOW_UP = (
    "keel-web 069 (the AI interviewer's screens), DONE in spec 044: L1, W1 frame 2 (replayed until keel-web 088), S1 / "
    "S2 / S3, the "
    "persona line's popup, Try it yourself and the respondent's stage and sheet through window.__keelSpeech -- each "
    "held to the wire this leg holds.")
READ_REASON = marks.READ_REASON
#: Spec 044 judgement call 3, widened (call 155): the B2C short form -- the recording, READY, its clips, one AI link
#: served with Range and answered on the stranger's own screen (the consumer link carries the cost total, so the field
#: is typed there), the pilot, the reading on arrival.
#: Spec 048: the stranger's walk is the answer path on S-005 too -- the mic test, the holds, "Is that right?" and the
#: way back are owed there as on S-006; RECORDED (IM18) is the full leg's alone.
#: Spec 049: IM19 (hears them out) and IM20 (taps wait for Save) are owed on the short form too.
#: Spec 050: IM21 (a beat after the passages) and IM22 (the story's Save -- S-005 ends it by the pause, S-006 by Save)
#: are owed on the short form too.
#: Spec 051: IM23 (asked on the first rung), IM24 (skipped honoured) and IM26 (speak or type) on the short form too;
#: IM25's recorded window and IM27's backfill are the full leg's.
#: Spec 058: IM28 (tap to hear) on the short form too -- it records from the same popup; IM29's Let-them-choose link is
#: the full leg's.
#: Spec 059: IM30 (the band's *Hear <name>*) on both -- each leg records, and Sent's band follows.
#: Spec 154: IM30 retired (the who-asks band is gone from Sent, keel-web 187 FR-5); IM28 (tap to hear) now on the card's
#: face step (`set-up-interviewer-popup`), still owed on both forms.
SHORT_FORM = ["IM1", "IM3", "IM4", "IM5", "IM6", "IM7", "IM9", "IM13", "IM14", "IM15", "IM16", "IM17", "IM19",
              "IM20", "IM21", "IM22", "IM23", "IM24", "IM26", "IM28"]
#: Spec 059 FR-2: keel-web 088 removed *How it works* from Sent, so W1's replay -- the reading that held frame 2 to the
#: recorded face -- has no control to press. The first-visit walkthrough is unchanged and stays `leg_invite`'s.
W1_REPLAY_RETIRED = ("keel-web 088 FR-1 removed *How it works* from Sent (the page's pill *How this page works* "
                     "replaced it), so the walkthrough is not replayed and W1's frame-2 reading on a replay retires "
                     "(spec 059 FR-2); the first visit's W1 stays leg_invite's")


class _Wire:
    """The founder's calls on keel-cloud's routes, each kept for the record (IM2 sweeps the interviewer bodies)."""

    def __init__(self, j, record: dict):
        self.j = j
        self.record = record

    def __call__(self, method: str, suffix: str, body: dict | None = None, *, ok=(200, 201, 204)) -> tuple[int, Any]:
        path = suffix if suffix.startswith("/v2/") else self.j.project(suffix)
        status, payload = self.j.call(method, path, body, ok=ok)
        self.record["responses"].append({"method": method, "path": path, "status": status, "body": payload})
        # the founder's interviewer views (the persona line, the faces, a face change, a retry) -- not Try it
        # yourself's `Interview`, whose cost and price questions are the respondent's, not the recording's
        if re.search(r"/interviewer(/faces|/face|/retry)?$", path) and isinstance(payload, dict) and status < 300:
            self.record.setdefault("wire_views", []).append(payload)
        # keel-cloud 247 FR-5: `GET interviewer` is a list (InterviewerKinds), kept as served -- any other non-object {}
        return status, payload if isinstance(payload, (dict, list)) else {}

    def me(self) -> dict:
        return self.j.get("/v2/me") or {}

    def credits(self) -> int | None:
        return self.me().get("creditsAvailable")

    def clip(self, url: str, range_: str | None = None) -> dict:
        """One clip on the founder's own route (the session's cookies), with or without a Range."""
        headers = {"Range": range_} if range_ else {}
        response = self.j.context.request.fetch(f"{self.j.cloud_base}{url}", method="GET", headers=headers,
                                                timeout=20_000)
        return _clip_facts(response.status, response.headers, len(response.body()) if response.status < 400 else 0)


def _clip_facts(status: int, headers, length: int) -> dict:
    h = {k.lower(): v for k, v in dict(headers).items()}
    return {"status": status, "content_range": h.get("content-range"), "accept_ranges": h.get("accept-ranges"),
            "content_type": h.get("content-type"), "cache_control": h.get("cache-control"), "length": length}


def _participant(j, method: str, token: str, suffix: str, body: dict | None = None, *,
                 headers: dict | None = None) -> requests.Response:
    """The stranger's side: no session at all, the token the credential."""
    return requests.request(method, f"{j.cloud_base}/v2/i/{token}{suffix}", json=body, headers=headers or {},
                            timeout=20)


def _stranger_clip(j, url: str, range_: str | None = None) -> dict:
    response = requests.get(f"{j.cloud_base}{url}", headers={"Range": range_} if range_ else {}, timeout=20)
    return _clip_facts(response.status_code, response.headers, len(response.content) if response.ok else 0)


def _json_of(response: requests.Response) -> dict:
    try:
        body = response.json()
    except ValueError:
        return {}
    return body if isinstance(body, dict) else {}


def _token(url: str) -> str:
    return url.rstrip("/").rsplit("/", 1)[-1]


def _rows(j, record: dict) -> int:
    return len(stack_ledger.rows(j.stack, record["founder_id"]))


def _hear_wait(j) -> float:
    return HEAR_WAIT_REMOTE_S if getattr(j.stack, "is_remote", False) else HEAR_WAIT_S


def _hello(record: dict, face: str) -> str | None:
    """The face's `helloUrl` as `GET interviewer/faces` served it (contract 23)."""
    faces = ((record.get("faces") or {}).get("faces") or {}).get("faces") or []
    return next((f.get("helloUrl") for f in faces if f.get("code") == face), None)


def _persona(j) -> ivs.Persona:
    return ivs.Persona(j.page, j.recorder, j.web_base, patience=j.patience, guide=j.guide)


def _labels(j) -> dict[str, str]:
    """Each kind's card label on Sent, by link (`InvitationRow.kinds[]` / the register's kinds)."""
    register = j.get(j.project("/invitations")) or {}
    return {k.get("respondentType"): k.get("label") for k in register.get("kinds") or []}


# --------------------------------------------------------------------------------------------- the legs

def leg_interviewer(j) -> dict:
    """S-006 (05-paidly, B2B), after the links made on Sent (spec 150; the contacts leg before): the whole of spec 044
    FR-002 (see the module docstring)."""
    return _leg(j, short=False)


def leg_interviewer_short(j) -> dict:
    """S-005 (01-countly, B2C): the short form (spec 044 judgement call 3, widened by call 155) -- the recording's one
    charge, READY, the spoken order and the solution passage on the one role, and one AI-interviewer link served with
    Range and answered on the stranger's own screen (the consumer link asks the cost total, typed into its field)."""
    return _leg(j, short=True)


def _leg(j, *, short: bool) -> dict:
    """Spec 154 (keel-cloud 247 / 250, keel-web 187): the leg on the interviewer per kind and the two gates. The lock
    picks no face (`_lock_body`); on their own AI the founder reads the kinds' list and is refused a set-up and an AI link
    (`_own_ai`); on Keel's door (the stand-in grant of 2,500) the first kind is set up from its card -- the face step, the
    1,500 line, 202 -- and reaches READY on the fake renderer; the two gates are walked (`_two_gates`: a second project
    bought for 1,000 leaving 0, a link served at 0, the second kind for nothing, 900 refused 422); the clips are read per
    kind; an AI link for the set-up kind is answered; the doors the product lost (the change, the low balance, the
    inactive link, the band) are named retired, never walked."""
    record: dict = {"entry": j.entry.id, "project_id": j.project_id, "short": short, "responses": [],
                    "wire_views": []}
    wire = _Wire(j, record)
    _lock_body(j, record)
    _own_ai(j, wire, record)
    if j.stack is None or j.stack.is_remote:
        with j.recorder.step("interviewer: the rest of the leg needs the local stack's database (the stand-in door, "
                             "the ledger and the stored recording) and is skipped on the remote profile",
                             party="stack", kind="note") as h:
            h.record_wire({"profile": getattr(j.stack, "profile", None)},
                          {"skipped": "Keel's door, the set-up, the two gates, the links"})
        if j.stack is not None:
            _score(j, record, require=[], note=REMOTE_MARKS)
        return record
    account = stack_ledger.founder_account(j.stack, j.founder_identity.sub)
    record["founder_id"] = founder_id = account["id"]
    run = f"{j.project_id}:{int(time.time())}"
    since = stack_ledger.now(j.stack)
    try:
        _keels_door(j, wire, founder_id, run)
        _first_set_up(j, wire, record)
        if not short:
            _screens_recording(j, wire, record)
        _ready(j, wire, record, FIRST_FACE, "the first set-up")
        _two_gates(j, wire, record, founder_id, run)
        _sent_after_set_up(j, record)
        if not short:
            _screens_ready(j, wire, record)
        _the_recording(j, wire, record)
        if not short:
            _backfill(j, wire, record)
            _dry_run(j, wire, record)
        _ai_link(j, wire, record, answer=True)
        _chip_ends_it(j, wire, record)
        if not short:
            _choice_link(j, wire, record)
            _recorded_link(j, wire, record)
            _retired_doors(j, record)
            _retry(j, wire, record)
        record["ledger"] = stack_ledger.rows(j.stack, founder_id, since=since)
        with j.recorder.step("interviewer (spec 154, keel-cloud 250): the ledger since Keel's door -- the stand-in grant, "
                             "the recording's one HOLD / SPEND pair of 1,500, NO PROJECT row (the projects made here were "
                             "never locked: keel-cloud 251), "
                             "the stand-ins, the readings on arrival at 0 (keel-cloud 095), NO row at any Begin and no "
                             "other row", party="stack", kind="assert") as h:
            reading_jobs = {x.get("inference_job_id") for x in record["ledger"]
                            if x.get("kind") == "HOLD" and x.get("action") in marks.READ_ACTIONS
                            and READ_REASON.match(x.get("reason") or "")}
            # spec 154 FR-1 (keel-cloud 250): Begin writes no row -- any INTERVIEW row is the fault
            begun = charge.charges(record["ledger"]) + [x for x in record["ledger"] if x.get("action") == charge.INTERVIEW]
            projects = charge.project_rows(record["ledger"])
            others = [x for x in record["ledger"] if x.get("action") not in fake.ACTIONS
                      and not (x.get("idempotency_key") or "").startswith(stack_ledger.key_prefix(SPEC))
                      and not (x.get("inference_job_id") and x.get("inference_job_id") in reading_jobs)
                      and x.get("action") != charge.PROJECT]
            record["interview_charges"] = [x.get("idempotency_key") for x in begun]
            record["project_rows"] = projects
            # spec 088 (keel-cloud 156) and 250: the readings and the themes are priced 0 -- every HOLD of theirs at 0
            priced_reads = [x for x in record["ledger"] if x.get("kind") == "HOLD" and x.get("action") in
                            marks.READ_ACTIONS and int(x.get("credits") or 0) != -charge.READ_PRICES[x["action"]]]
            # 250: every job row at 0 -- nothing but PROJECT, the recording's pair and the stand-ins moves the balance
            moved = [x for x in record["ledger"] if charge.moves_balance(x) and x.get("action") not in
                     (charge.PROJECT, fake.RECORDING) and not (x.get("idempotency_key") or "").startswith(
                         stack_ledger.key_prefix(SPEC)) and x.get("kind") not in ("GRANT", "PURCHASE")]
            h.record_assert({"other rows": [], "reading HOLDs not at 0": [], "Begin rows": [], "moved by a job": [],
                             "project rows": []},
                            {"rows": [(x["kind"], x.get("action"), x["credits"]) for x in record["ledger"]],
                             "others": others, "reading HOLDs not at 0": priced_reads, "Begin rows": begun,
                             "moved by a job": moved, "project rows": projects})
            assert not others, others
            assert not priced_reads, priced_reads
            assert not begun, {"a Begin wrote a row (keel-cloud 250 writes none)": begun}
            assert not moved, moved
            assert not projects, {"a PROJECT row where no project here was locked on Keel's door (keel-cloud 251)": projects}
    finally:
        _restore(j, wire, founder_id, run)
        if record.get("arrivals"):
            _read_what_is_left(j, wire, record)
    _follow_up_record(j, record)
    # spec 048: the answer path's five are owed on the full leg whatever the record carries -- a walk that never went
    # back is a walk that failed to, not a mark left unmeasured (spec 051: and the follow-up's five)
    answer_path = ["IM14", "IM15", "IM16", "IM17", "IM18", "IM19", "IM20", "IM21", "IM22", "IM23", "IM24", "IM25",
                   "IM26", "IM27", "IM28", "IM29"]
    require = SHORT_FORM if short else [m for m, _, _ in marks.MARKS
                                        if (m in _owed(record) or m in answer_path) and m not in marks.RETIRED]
    _score(j, record, require=require)
    return record


def _follow_up_record(j, record: dict) -> None:
    """Spec 051: the follow-up's record for IM23-IM26 -- every text walk's (the corpus leg's, `j.follow_ups`), the AI
    link's and Try it yourself's twin; the AI link's windows; the story's boxes (`j.speak`)."""
    if record.get("follow_up_ai") is None:
        return
    record["follow_up"] = {"text": list((getattr(j, "follow_ups", None) or {}).values()),
                           "ai": record["follow_up_ai"], "try": (record.get("dry_run") or {}).get("follow_up")}
    record["follow_up_windows"] = {"windows": ((record["follow_up_ai"].get("walk") or {}).get("windows") or []),
                                   "full": not record.get("short"), "page_cap_ms": _page_cap(j),
                                   "rungs": [a["dimension"] for a in record["follow_up_ai"].get("plan") or []]}
    if getattr(j, "speak", None):
        record["speak"] = dict(j.speak)


def _page_cap(j) -> int | None:
    """keel-web's own two minutes (`answerPath.ts` `FOLLOW_UP_RECORD_CAP_MS`), read off the checkout the stack serves:
    the seam shortened the silent window, so the real cap is held here (and on the wire, `maxSeconds` 120)."""
    path = Path(j.stack.keel_web) / "src" / "lib" / "answerPath.ts"
    m = re.search(r"FOLLOW_UP_RECORD_CAP_MS\s*=\s*([\d_]+)", path.read_text(encoding="utf-8")) if path.is_file() \
        else None
    return int(m.group(1).replace("_", "")) if m else None


def _owed(record: dict) -> set[str]:
    """Every mark whose subject this record carries -- the screen marks join when 069's page objects draw them, and
    IM12 when the stack can seed the fake's fail-once (DRIFT #86)."""
    return {m for m, key, _ in marks.MARKS if key in record}


# ------------------------------------------------------------------------------------------- the steps

def lock_flags(body) -> list[str]:
    """Every `recordOnSend` key in a lock body, by its path (keel-web 132: `{expectedRevision}` on its own AI,
    `{expectedRevision, interviewer: {face}}` with the switch on or not drawn, `... {face, recordOnSend: true}` off)."""
    return [k for k in marks._keys(body) if k.rsplit(".", 1)[-1] == "recordOnSend"]


def _lock_body(j, record: dict) -> None:
    """Spec 154 FR-1 (keel-cloud 247 FR-1, keel-web 187 FR-7): the lock as `leg_lock` walked it -- the body posted is
    `{expectedRevision}` alone (no `interviewer`, no `recordOnSend`; 094's switch is gone with the face), the screen drew
    no carousel and no switch. A leg handed no lock screen (a project locked off the page) records nothing here. The
    lock screen's text is kept as IM2's L1 (no price word on it at all now)."""
    l1 = (getattr(j, "screens", None) or {}).get("L1")
    if not l1:
        return
    switch = l1.get("switch") or {"drawn": 0}
    sent = l1.get("sent")
    record["lock"] = {"switch": switch, "sent": sent, "flags": lock_flags(sent), "carousel": l1.get("carousel"),
                      "keys": sorted(sent) if isinstance(sent, dict) else None,
                      "price words": marks.price_words_on("L1", _lock_frame_text(l1))}
    record.setdefault("screens", {})["L1"] = _lock_frame_text(l1)   # IM2 reads Keel's words, not the founder's shown back
    with j.recorder.step("interviewer (spec 154 FR-1, keel-cloud 247 FR-1, keel-web 187 FR-7): the lock picks no face "
                         "-- the body is {expectedRevision} alone, no switch and no carousel drawn, no price word on the "
                         "screen", party="founder", kind="assert") as h:
        h.record_assert({"keys": ["expectedRevision"], "switch": {"drawn": 0}, "carousel": False, "flags": [],
                         "price words": []}, record["lock"])
        assert record["lock"]["keys"] == ["expectedRevision"], sent
        assert int(switch.get("drawn") or 0) == 0 and not l1.get("carousel"), l1
        assert not record["lock"]["flags"] and not record["lock"]["price words"], record["lock"]


def _lock_frame_text(l1: dict) -> str:
    """keel-web 191 FR-1: the lock screen's text without the founder's own words it shows back -- the problem as typed
    and the plan's belief rows (*about $20 to $60 a month* is the founder's answer, not a price Keel names). What is
    left -- the title, the sentence, the button -- carries no price on its own AI."""
    text = " ".join(str(l1.get("text") or "").split())
    for part in (l1.get("plan_text"), l1.get("problem_text")):
        if part:
            text = text.replace(part, " ")
    return text


def _lock_switch(j, record: dict) -> None:
    """Spec 094's name for the lock step, kept for its callers: spec 154's `_lock_body`."""
    _lock_body(j, record)


def _own_ai(j, wire: _Wire, record: dict) -> None:
    with j.recorder.step("interviewer (keel-cloud 247 FR-5, 250 FR-5): on their own AI the founder READS the kinds' list "
                         "like any other (every kind NOT_SET_UP, no face), the faces say recordingOpen false, a set-up on "
                         "a kind's card and an AI-interviewer link are refused INTERVIEWER_NEEDS_CREDITS, and nothing is "
                         "made", party="founder", kind="assert") as h:
        me = wire.me()
        status, kinds = wire("GET", "/interviewer")
        _, faces = wire("GET", "/interviewer/faces")
        roles = _role_ids(j)
        role = roles[vs.LINK_PRIMARY]
        before = len((wire("GET", "/invitations")[1]).get("invitations") or [])
        set_up, set_up_body = wire("POST", fake.record_route(role), {"face": fake.PRESELECTED}, ok=(422,))
        single, single_body = wire("POST", "/invitations", {
            "expectedRevision": j.revision(), "roleId": role, "personName": AI_PERSON,
            "about": "the AI interviewer on an account on its own AI", "format": "AI_INTERVIEWER"}, ok=(422,))
        after = len((wire("GET", "/invitations")[1]).get("invitations") or [])
        views = kinds if isinstance(kinds, list) else [kinds]
        record["own_ai"] = {"aiPath": me.get("aiPath"), "receipt": j.receipt, "status": status,
                            "kinds": [{k: v.get(k) for k in ("roleId", "kind", "status", "face")} for v in views],
                            "faces": {k: faces.get(k) for k in ("recordPrice", "recordingPaid", "recordingOpen")},
                            "set_up": {"status": set_up, "body": set_up_body},
                            "link": {"status": single, "body": single_body}, "register": [before, after]}
        record["wire_views"].append(kinds)
        record["wire_views"].append(faces)
        h.record_assert({"aiPath": "OWN", "receipt.interviewer": None, "status": 200,
                         "kinds": f"{len(roles)} x NOT_SET_UP, face None", "recordingOpen": False,
                         "recordingPaid": False, "recordPrice": fake.RECORD_PRICE,
                         "set_up": fake.NEEDS_CREDITS, "link": fake.NEEDS_CREDITS, "made": 0}, record["own_ai"])
        assert me.get("aiPath") == "OWN" and "interviewer" not in (j.receipt or {}), record["own_ai"]
        assert status == 200 and isinstance(kinds, list) and len(kinds) == len(roles), kinds
        assert all(v.get("status") == fake.NOT_SET_UP and v.get("face") is None for v in kinds), kinds
        assert {v.get("roleId") for v in kinds} == set(roles.values()), (kinds, roles)
        assert faces.get("recordingOpen") is False and faces.get("recordingPaid") is False, faces
        assert faces.get("recordPrice") == fake.RECORD_PRICE and "changePrice" not in faces, faces
        assert "recordOnSend" not in faces and "preselected" not in faces, faces
        assert set_up_body.get("code") == fake.NEEDS_CREDITS == single_body.get("code") and before == after, \
            record["own_ai"]
    _drift_85(j, wire, record)


def _drift_85(j, wire: _Wire, record: dict) -> None:
    """runs/DRIFT.md #85, RESOLVED by keel-cloud 097 (call 21): on their own AI the founder's AI_INTERVIEWER link in a
    batch is refused 422 INTERVIEWER_NEEDS_CREDITS -- the door is asked first, as on the single-link routes -- and
    nothing is made (spec 046 FR-003; spec 044 stepped round its 409 INTERVIEWER_NOT_READY)."""
    with j.recorder.step("interviewer (keel-cloud 097, DRIFT #85 closed): on their own AI the founder's AI-interviewer "
                         "link in a BATCH is refused 422 INTERVIEWER_NEEDS_CREDITS, and nothing is made",
                         party="founder", kind="assert") as h:
        before = len((wire("GET", "/invitations")[1]).get("invitations") or [])
        status, body = wire("POST", "/invitations/batch", {
            "expectedRevision": j.revision(), "respondentType": vs.LINK_PRIMARY, "format": "AI_INTERVIEWER",
            "people": [{"personName": AI_PERSON}]}, ok=(409, 422))
        after = len((wire("GET", "/invitations")[1]).get("invitations") or [])
        record["own_ai"]["batch"] = {"status": status, "body": body}
        h.record_assert({"status": 422, "code": fake.NEEDS_CREDITS, "made": 0},
                        {"status": status, "code": body.get("code"), "made": after - before})
        assert before == after, (before, after)
        assert (status, body.get("code")) == (422, fake.NEEDS_CREDITS), body


def _keels_door(j, wire: _Wire, founder_id: str, run: str) -> None:
    with j.recorder.step("interviewer: STAND-IN (call 148) -- the founder on Keel's door with a fresh grant of "
                         f"{stack_ledger.GRANT_CREDITS:,} (spec 043's stand-in, keyed e2e-eval:044:; keel-cloud 250's "
                         "grant); a lock on Keel's door never reaches READY on a stack with no Keel's-AI key",
                         party="stack", kind="protocol") as h:
        added = stack_ledger.stand_in_keels_door(j.stack, founder_id, run, spec=SPEC)
        me = wire.me()
        h.record_wire({"stand-in": "ai_path KEEL + GRANT", "credits added": added},
                      {"aiPath": me.get("aiPath"), "creditsAvailable": me.get("creditsAvailable"),
                       "prices": me.get("prices")})
        assert me.get("aiPath") == "KEEL" and me.get("creditsAvailable") == stack_ledger.GRANT_CREDITS, me
        # spec 154 FR-1 (keel-cloud 250 FR-6): the balance line's two prices on the wire, never typed by the web
        assert me.get("prices") == fake.PRICES, me.get("prices")


def _restore(j, wire: _Wire, founder_id: str, run: str) -> None:
    with j.recorder.step("interviewer: STAND-IN reversed -- the founder back on their own door with nothing to spend, "
                         "as every later journey on this founder expects", party="stack", kind="protocol") as h:
        taken = stack_ledger.restore_own_door(j.stack, founder_id, run, spec=SPEC)
        me = wire.me()
        h.record_wire({"closing row": taken}, {"aiPath": me.get("aiPath"),
                                               "creditsAvailable": me.get("creditsAvailable")})
        assert me.get("aiPath") == "OWN" and me.get("creditsAvailable") is None, me


def _first_set_up(j, wire: _Wire, record: dict) -> None:
    """Spec 154 FR-3 (keel-cloud 247 FR-3 / FR-5, keel-web 187 FR-5 / FR-6): on Keel's door every kind reads NOT_SET_UP;
    the faces say 1,500 once, not paid, open; a face not on the list (and a retired one) is refused FACE_UNKNOWN on the
    kind's route and charges nothing; then the founder sets the primary kind up from its card -- *Set up the AI
    interviewer · 1,500 once* -> the face step -> *Record {Face} · 1,500 credits* -> 202, the kind RECORDING (or READY
    already), one charge of 1,500, `recordingPaid` true after."""
    roles = _role_ids(j)
    role = roles[vs.LINK_PRIMARY]
    labels = _labels(j)
    with j.recorder.step("interviewer (keel-cloud 247 FR-5): on Keel's door the kinds' list reads NOT_SET_UP (no face, "
                         f"progress 0 of 0); the {fake.number(len(fake.FACES))} faces with their stills and hellos, "
                         f"recordPrice {fake.RECORD_PRICE:,}, recordingPaid false, recordingOpen true; a face not on "
                         f"the list, and a retired one ({fake.RETIRED[0].title()}), is refused FACE_UNKNOWN on the "
                         "kind's route and charges nothing", party="founder", kind="assert") as h:
        _, kinds = wire("GET", "/interviewer")
        _, faces = wire("GET", "/interviewer/faces")
        view = fake.view_of(kinds, role) or {}
        rows_before, balance_before = _rows(j, record), wire.credits()
        unknown, unknown_body = wire("POST", fake.record_route(role), {"face": "BOB"}, ok=(422,))
        retired, retired_body = wire("POST", fake.record_route(role), {"face": fake.RETIRED[0]}, ok=(422,))
        record["faces"] = {"view": view, "kinds": kinds, "faces": faces,
                           "unknown": {"status": unknown, "body": unknown_body,
                                       "ledger_rows_added": _rows(j, record) - rows_before,
                                       "balance_after": wire.credits()},
                           "retired": {"face": fake.RETIRED[0], "status": retired, "code": retired_body.get("code")}}
        record["wire_views"].append(kinds)
        record["wire_views"].append(faces)
        h.record_assert({"status": fake.NOT_SET_UP, "face": None, "progress": {"done": 0, "total": 0},
                         "faces": list(fake.FACES), "recordPrice": fake.RECORD_PRICE, "recordingPaid": False,
                         "recordingOpen": True, "unknown": fake.FACE_UNKNOWN,
                         "retired": {"face": fake.RETIRED[0], "status": 422, "code": fake.FACE_UNKNOWN},
                         "helloUrl": [fake.hello_path(f) for f in fake.FACES]}, record["faces"])
        assert view.get("status") == fake.NOT_SET_UP and view.get("face") is None, view
        assert (view.get("progress") or {}) == {"done": 0, "total": 0}, view
        assert [f.get("code") for f in faces.get("faces") or []] == list(fake.FACES), faces
        assert [f.get("name") for f in faces.get("faces") or []] == [fake.FACE_NAMES[f] for f in fake.FACES], faces
        assert all(f.get("previewUrl") == fake.preview_path(f.get("code")) for f in faces.get("faces") or []), faces
        assert all(f.get("helloUrl") == fake.hello_path(f.get("code")) for f in faces.get("faces") or []), faces
        assert (faces.get("recordPrice"), faces.get("recordingPaid"), faces.get("recordingOpen")) == \
            (fake.RECORD_PRICE, False, True), faces
        assert unknown_body.get("code") == fake.FACE_UNKNOWN == retired_body.get("code"), (unknown_body, retired_body)
        assert record["faces"]["unknown"]["ledger_rows_added"] == 0 and wire.credits() == balance_before

    name = fake.FACE_NAMES[FIRST_FACE]
    with j.recorder.step(f"interviewer (keel-web 187 FR-5 / FR-6): the kind's card reads *Set up the AI interviewer · "
                         f"{fake.RECORD_PRICE:,} once*; the face step names the kind's people and the cost once; the "
                         f"founder picks {name} -- *Record {name} · {fake.RECORD_PRICE:,} credits* posts {{face}} to the "
                         "kind's route, 202, RECORDING at once (0 of N until the clips are composed), one charge of "
                         "1,500, recordingPaid true after", party="founder", kind="assert") as h:
        balance_before = wire.credits()
        persona = _persona(j)
        persona.sent(j.project_id)
        before = persona.wait_card_state(labels[vs.LINK_PRIMARY], fake.NOT_SET_UP)
        offset = cloud_log.offset(j.stack)
        pressed = persona.set_up(labels[vs.LINK_PRIMARY], FIRST_FACE, hear_s=_hear_wait(j))
        status, view = pressed["status"], pressed["body"]
        _, faces_after = wire("GET", "/interviewer/faces")
        # spec 058 FR-2 (IM28): the tap that picked the face played her hello in the card (the face step's carousel)
        record["hear_face"] = {**(pressed.get("hear") or {}), "hello": _hello(record, FIRST_FACE),
                               "sent": pressed["sent"]}
        record["first"] = {"status": status, "view": view, "balance_before": balance_before,
                           "balance_after": wire.credits(), "at": stack_ledger.now(j.stack), "card": before,
                           "popup": pressed["popup"], "sent": pressed["sent"], "route": pressed["route"],
                           "faces_after": {k: faces_after.get(k) for k in ("recordPrice", "recordingPaid")},
                           "log": {"bought": cloud_log.wait_lines(j.stack, "interviewer_bought", project_id=j.project_id,
                                                             since_offset=offset),
                                   "set_up": cloud_log.wait_lines(j.stack, "interviewer_set_up", project_id=j.project_id,
                                                             since_offset=offset)}}
        record["wire_views"].append(view)
        record["wire_views"].append(faces_after)
        h.record_assert({"status": 202, "face": FIRST_FACE, "recording": "RECORDING or READY", "roleId": role,
                         "balance": balance_before - fake.RECORD_PRICE,
                         "card": {"state": fake.NOT_SET_UP, "primary": ivs.setup_interviewer(fake.RECORD_PRICE)},
                         "popup": {"kicker": ivs.setup_interviewer_kicker(labels[vs.LINK_PRIMARY]),
                                   "faces": list(fake.FACES), "paid": "false",
                                   "confirm": ivs.record_face(name, fake.RECORD_PRICE)},
                         "sent": {"face": FIRST_FACE}, "recordingPaid after": True,
                         "log": "interviewer bought + interviewer set up (local)"}, record["first"])
        assert before.get("state") == fake.NOT_SET_UP, before
        assert (before.get("primary") or {}).get("id") == "set-up-interviewer", before
        assert (before.get("primary") or {}).get("text") == ivs.setup_interviewer(fake.RECORD_PRICE), before
        popup = pressed["popup"]
        assert popup["kicker"] == ivs.setup_interviewer_kicker(labels[vs.LINK_PRIMARY]), popup
        assert popup["faces"] == list(fake.FACES) and popup["paid"] == "false", popup
        assert popup["confirm"] == ivs.record_face(name, fake.RECORD_PRICE), popup
        assert f"{fake.RECORD_PRICE:,} credits, once for this project" in (popup.get("cost") or ""), popup
        assert pressed["sent"] == {"face": FIRST_FACE} and status == 202, pressed
        assert pressed["route"] == fake.record_route(role) and view.get("roleId") == role, pressed
        assert (view.get("face") or {}).get("code") == FIRST_FACE, view
        assert view.get("status") in ("RECORDING", "READY"), view
        assert record["first"]["balance_after"] == balance_before - fake.RECORD_PRICE, record["first"]
        assert faces_after.get("recordingPaid") is True, faces_after
        log = record["first"]["log"]
        if log["bought"] is not None:
            assert len(log["bought"]) == 1 and log["bought"][0].get("credits") == str(fake.RECORD_PRICE), log
            assert len(log["set_up"]) == 1 and log["set_up"][0].get("role") == role, log


def _first_recording(j, wire: _Wire, record: dict) -> None:
    """Spec 044's name, kept for its readers: spec 154's `_first_set_up`."""
    _first_set_up(j, wire, record)


def _while_recording(j, wire: _Wire, record: dict) -> None:
    """Decision 7: while recording, text links work at once; AI-interviewer and Let-them-choose links wait, and so does
    Try it yourself; a change of face waits for this recording to finish."""
    with j.recorder.step("interviewer (decision 7): while RECORDING the AI interviewer and Let them choose are refused "
                         "409 INTERVIEWER_NOT_READY on the batch and the single link, Try it yourself too, a change of "
                         "face 409 INTERVIEWER_FAILED -- and a text link is made at once", party="founder",
                         kind="assert") as h:
        _, kinds = wire("GET", "/interviewer")
        view = fake.view_of(kinds, _role_ids(j)[vs.LINK_PRIMARY]) or {}   # keel-cloud 247 FR-5: the list, per kind
        if view.get("status") != "RECORDING":
            h.record_wire({"note": "the fake finished before the first read"}, view)
            record["while_recording"] = {"skipped": view.get("status")}
            return
        roles = _role_ids(j)
        refusals = {}
        for fmt in ("AI_INTERVIEWER", "CHOICE"):
            status, body = wire("POST", "/invitations/batch", {
                "expectedRevision": j.revision(), "respondentType": vs.LINK_PRIMARY, "format": fmt,
                "people": [{"personName": AI_PERSON}]}, ok=(409, 201))
            refusals[fmt] = {"status": status, "code": body.get("code")}
        if vs.is_b2b(j.entry):
            status, body = wire("POST", "/commercial-link", {"expectedRevision": j.revision(),
                                                             "personName": AI_PERSON, "format": "AI_INTERVIEWER"},
                                ok=(409, 201))
            refusals["commercial-link"] = {"status": status, "code": body.get("code")}
        tried, tried_body = wire("GET", f"/interviewer/try/{roles[vs.LINK_PRIMARY]}", ok=(409, 200))
        changed, changed_body = wire("POST", "/interviewer/face", {"face": CHANGED_FACE}, ok=(409, 200))
        text, text_body = wire("POST", "/invitations/batch", {
            "expectedRevision": j.revision(), "respondentType": vs.LINK_PRIMARY, "format": "TEXT",
            "people": [{"personName": TEXT_PERSON}]})
        _, after = wire("GET", "/interviewer")
        after = fake.view_of(after, _role_ids(j)[vs.LINK_PRIMARY]) or {}
        record["while_recording"] = {"view": view, "refusals": refusals,
                                     "try": {"status": tried, "code": tried_body.get("code")},
                                     "change": {"status": changed, "code": changed_body.get("code")},
                                     "text": {"status": text, "format": text_body.get("format"),
                                              "links": len(text_body.get("links") or [])},
                                     "still": after.get("status")}
        h.record_assert({"refusals": {k: {"status": 409, "code": fake.NOT_READY} for k in refusals},
                         "try": {"status": 409, "code": fake.NOT_READY},
                         "change": {"status": 409, "code": fake.IN_FLIGHT}, "text": {"status": 201, "links": 1},
                         "progress": "k of N"}, record["while_recording"])
        if after.get("status") != "RECORDING":
            return                                       # READY landed mid-step; what was refused was refused in time
        assert all(r == {"status": 409, "code": fake.NOT_READY} for r in refusals.values()), refusals
        assert (tried, tried_body.get("code")) == (409, fake.NOT_READY), tried_body
        assert (changed, changed_body.get("code")) == (409, fake.IN_FLIGHT), changed_body
        assert text == 201 and text_body.get("format") == "TEXT" and len(text_body.get("links") or []) == 1, text_body
        progress = view.get("progress") or {}
        assert 0 <= int(progress.get("done", -1)) <= int(progress.get("total", -1)), view


def _screens_recording(j, wire: _Wire, record: dict) -> None:
    """S1 (spec 154 FR-3; keel-web 187 FR-5 / FR-3(c)): while the kind's clips record, its card says *{Face} is
    recording* with the progress bar and *k of N clips done · Read and tap links can be made meanwhile* (or *{Face} is
    recording, about five minutes* until the total is known), *Try it yourself · soon* greyed; New link's rows for that
    kind: *Read and tap* live (*Ready now*), the two video rows greyed *Recording · a few minutes*. No price on the card."""
    persona = _persona(j)
    labels = _labels(j)
    name = fake.FACE_NAMES[FIRST_FACE]
    with j.recorder.step(f"interviewer (S1, keel-web 187 FR-5): while RECORDING the kind's card says *{name} is "
                         "recording* with the bar and the clips' count, *Try it yourself · soon* greyed; New link's video "
                         "rows for that kind greyed *Recording · a few minutes*, Read and tap *Ready now*",
                         party="founder", kind="assert") as h:
        persona.sent(j.project_id)
        card = persona.wait_card_state(labels[vs.LINK_PRIMARY], "RECORDING", "READY")
        sent = iv.Interviews(j.page, j.recorder, j.web_base, patience=j.patience, guide=j.guide)
        formats = sent.formats_for(j.project_id, labels[vs.LINK_PRIMARY])
        record.setdefault("screens", {})["S1"] = f"{card['text']} {formats['text']}"
        record["screens_drawn"] = {"S1": {"card": card, "formats": formats}}
        h.record_assert({"card": {"state": "RECORDING", "asks": ivs.kind_recording(name),
                                  "primary": {"id": "try-it-yourself", "text": ivs.TRY_IT_YOURSELF_SOON, "enabled": False},
                                  "progress": "k of N clips done · meanwhile, or recording started"},
                         "video rows": {"disabled": True, "status": iv.FORMAT_RECORDING_SOON},
                         "text row": {"disabled": False, "status": iv.FORMAT_READY_NOW}},
                        record["screens_drawn"]["S1"])
        if card.get("state") != "RECORDING":
            return                                         # READY landed while the screen was read
        assert card.get("asks") == ivs.kind_recording(name), card
        assert (card.get("primary") or {}) == {"id": "try-it-yourself", "text": ivs.TRY_IT_YOURSELF_SOON,
                                                "enabled": False}, card
        words = (card.get("progress") or {}).get("words") or ""
        assert words.endswith(ivs.RECORDING_MEANWHILE) and ("clips done" in words or "is recording" in words), card
        rows = {k: v for k, v in formats["formats"].items() if k != "_on_card"}
        text = next((v for v in rows.values() if v.get("format") == "TEXT"), {})
        video = [v for v in rows.values() if v.get("format") != "TEXT"]
        assert text.get("disabled") is False and text.get("status") == iv.FORMAT_READY_NOW, rows
        assert video and all(v["disabled"] and v.get("status") == iv.FORMAT_RECORDING_SOON for v in video), rows
        assert formats["formats"].get("_on_card") is None, formats


def _screens_ready(j, wire: _Wire, record: dict) -> None:
    """S2, S3 and W1 once READY (spec 154 FR-3): the card *{Face} asks* with *Try it yourself* lit; New link's three
    rows all live for that kind, *AI interviewer · {Face}* named, every status *Ready now*, no credits note (keel-web
    190), no on-card line; W1's replay stays retired; L1 is revisited no more (the lock screen picks no face -- the
    screen's text at lock is IM2's L1). None of them shows a price but another kind's own Set up button (IM2)."""
    persona = _persona(j)
    labels = _labels(j)
    name = fake.FACE_NAMES[FIRST_FACE]
    with j.recorder.step(f"interviewer (S2 / S3, keel-web 187 FR-5 / FR-3(c)): READY in place -- *{name} asks* and *Try "
                         f"it yourself* lit on the card; New link offers *AI interviewer · {name}*, every row *Ready "
                         "now*, no credits note, no on-card line", party="founder", kind="assert") as h:
        persona.sent(j.project_id)
        card = persona.wait_card_state(labels[vs.LINK_PRIMARY], "READY")
        sent = iv.Interviews(j.page, j.recorder, j.web_base, patience=j.patience, guide=j.guide)
        formats = sent.formats_for(j.project_id, labels[vs.LINK_PRIMARY])
        record["screens"]["S2"] = card["text"]
        record["screens"]["S3"] = formats["text"]
        record["screens_drawn"]["S2"] = {"card": card}
        record["screens_drawn"]["S3"] = formats
        rows = {k: v for k, v in formats["formats"].items() if k != "_on_card"}
        h.record_assert({"card": {"state": "READY", "asks": ivs.kind_asks(name),
                                  "primary": {"id": "try-it-yourself", "text": ivs.TRY_IT_YOURSELF, "enabled": True}},
                         "formats": [iv.TEXT_ONLY, iv.ai_format_name(name)],   # spec 159: no CHOICE row
                         "status": iv.FORMAT_READY_NOW, "credits": None, "on_card": None},
                        {"S2": record["screens_drawn"]["S2"], "S3": formats})
        assert card.get("asks") == ivs.kind_asks(name), card
        assert (card.get("primary") or {}) == {"id": "try-it-yourself", "text": ivs.TRY_IT_YOURSELF, "enabled": True}, card
        assert list(rows) == [iv.TEXT_ONLY, iv.ai_format_name(name)], list(rows)   # keel-web 253: two rows
        assert not any(r["disabled"] for r in rows.values()), rows
        assert all(r.get("status") == iv.FORMAT_READY_NOW and r["word"] is None for r in rows.values()), rows
        assert formats["formats"].get("_on_card") is None, formats
        assert "credits" not in formats["text"].lower() or ivs.SETUP_INTERVIEWER in formats["text"], formats["text"]
    with j.recorder.step("interviewer (W1, spec 059 FR-2): the replay reading retires -- keel-web 088 removed *How it "
                         "works* from Sent, and no control of that name is left on the page", party="founder",
                         kind="assert") as h:
        drawn = {"retired": W1_REPLAY_RETIRED, "how_it_works": persona.how_it_works()}
        record["screens_drawn"]["W1"] = drawn
        h.record_assert({"how_it_works": 0}, drawn)
        assert drawn["how_it_works"] == 0, drawn
    with j.recorder.step("interviewer (L1, spec 154 FR-1): the lock screen is revisited no more -- it picks no face "
                         "(keel-cloud 247 FR-1, keel-web 187 FR-7); its text at lock stands as IM2's L1, with no price "
                         "word on it", party="founder", kind="assert") as h:
        l1 = {"text": record["screens"].get("L1") or "", "price words": marks.price_words_on("L1", record["screens"].get("L1"))}
        record["screens_drawn"]["L1"] = l1
        h.record_assert({"price words": []}, l1)
        assert not l1["price words"], l1
    persona.sent(j.project_id)


def _sent_after_set_up(j, record: dict) -> None:
    """Spec 154 FR-3 (keel-web 187 FR-5): on Sent, once the first kind is READY, its card reads *{Face} asks* and *Try
    it yourself* lit; the who-asks band and its Hear are gone (IM30 retired by name). On the guide journey Sent's order
    and counts are read again (G15, G17)."""
    from evals import corpus_scenario                         # noqa: PLC0415 - corpus_scenario reads this leg's record
    persona = _persona(j)
    label = _labels(j)[vs.LINK_PRIMARY]
    name = fake.FACE_NAMES[FIRST_FACE]
    with j.recorder.step(f"interviewer (keel-web 187 FR-5): the kind's card once READY -- *{name} asks* on its line, "
                         "*Try it yourself* lit; no who-asks band on Sent (IM30 retired, spec 154)",
                         party="founder", kind="assert") as h:
        persona.sent(j.project_id)
        card = persona.wait_card_state(label, "READY")
        band = j.page.get_by_test_id("persona-line").count()
        record["card_ready"] = {**card, "band": band, "retired": marks.RETIRED["IM30"]}
        h.record_assert({"state": "READY", "asks": ivs.kind_asks(name),
                         "primary": {"id": "try-it-yourself", "text": ivs.TRY_IT_YOURSELF, "enabled": True},
                         "band": 0}, record["card_ready"])
        assert card.get("state") == "READY" and card.get("asks") == ivs.kind_asks(name), card
        assert (card.get("primary") or {}).get("id") == "try-it-yourself" and card["primary"]["enabled"], card
        assert card["primary"]["text"] == ivs.TRY_IT_YOURSELF and band == 0, card
    corpus_scenario.sent_reading(j, "after the first set-up")


def _hear_the_band(j, record: dict) -> None:
    """Spec 059's name, kept for its readers: spec 154's `_sent_after_set_up` (the band is gone)."""
    _sent_after_set_up(j, record)


def _ready(j, wire: _Wire, record: dict, face: str, what: str, *, link: str = vs.LINK_PRIMARY) -> dict:
    """The fake completes: the kind's view reaches READY within spec 044's 30 s (judgement call 2); the `interviewer
    ready:` line on the local profile."""
    role = _role_ids(j)[link]
    offset = cloud_log.offset(j.stack)
    with j.recorder.step(f"interviewer: {what} reaches READY within {fake.READY_WITHIN_S} s on the fake renderer "
                         f"({fake.FAKE_DELAY_S} s a clip, polled every {fake.POLL_S} s) -- every clip done, readyAt "
                         f"stamped, {fake.FACE_NAMES[face]} asks; the kind's view in the list (keel-cloud 247 FR-5)",
                         party="stack", kind="assert") as h:
        started = time.monotonic()
        trail: list[str] = []
        view: dict = {}
        while time.monotonic() - started < fake.READY_WITHIN_S * j.patience:
            view = fake.view_of(j.get(j.project("/interviewer")) or [], role) or {}
            if not trail or trail[-1] != view.get("status"):
                trail.append(view.get("status"))
            if view.get("status") in ("READY", "FAILED"):
                break
            time.sleep(1)
        took = round(time.monotonic() - started, 1)
        ready_log = cloud_log.wait_lines(j.stack, "interviewer_ready", project_id=j.project_id, since_offset=0)
        record.setdefault("ready", []).append({"what": what, "face": face, "trail": trail, "view": view,
                                               "seconds": took, "role": role,
                                               "log": [x for x in ready_log or [] if x.get("role") == role]})
        record["wire_views"].append(view)
        progress = view.get("progress") or {}
        h.record_assert({"status": "READY", "face": face, "done": "total", "within_s": fake.READY_WITHIN_S,
                         "roleId": role, "log": "interviewer ready: ... role=<this kind> (local)"},
                        {"trail": trail, "view": view, "seconds": took})
        assert view.get("status") == "READY", (trail, view)
        assert (view.get("face") or {}).get("code") == face and view.get("readyAt"), view
        assert progress.get("total") and progress.get("done") == progress.get("total"), view
        assert view.get("failure") is None and "changePrice" not in view, view
        if ready_log is not None:
            assert any(x.get("role") == role for x in ready_log), ready_log
        return {"trail": trail, "view": view}


def _two_gates(j, wire: _Wire, record: dict, founder_id: str, run: str) -> None:
    """Spec 154 FR-1 (keel-cloud 250, moved by 251): the two gates on Keel's door, after the first kind's 1,500. (a) A
    second project created through the API writes NO row (251: the 1,000 is written at a project's first lock), the
    balance unmoved, no `project bought:` line; its lock, uncalibrated, answers its own refusal first and writes nothing;
    the balance then stood in at 0, as the journey's own lock would leave it on Keel's door; (b) a text link on this
    project is served with the owner at 0 (no INACTIVE any more); (c) on a B2B study the other kind's New-link rows read
    *Set up first* (paid: no price) with the on-card line, then that kind is set up for nothing (*Already paid*,
    *Record {Face}*), the balance still 0, and reaches READY; (d) the balance stood in at 900, New project is NOT
    refused (201, no row, no `credits refused:` line); the balance is put back to 0 for the rest of the leg. The lock's
    own SPEND of 1,000 and its 422 at 900 are not walked here (the journey's project locks on its own AI, before Keel's
    door; a second project would have to be calibrated whole) -- tasks.md says so. Nothing at Begin is the closing
    sweep's."""
    roles = _role_ids(j)
    labels = _labels(j)
    with j.recorder.step("interviewer (keel-cloud 251 FR-1 / FR-2): a second project is created through the API for "
                         "NOTHING -- 201, no PROJECT row, no project bought: line, the balance unmoved (2,500 - 1,500); "
                         "its lock, uncalibrated, answers its own refusal before any credit is read and writes no row",
                         party="founder", kind="assert") as h:
        before = wire.credits()
        offset = cloud_log.offset(j.stack)
        status, made = j.call("POST", "/v2/projects", _new_project_body(j), ok=(200, 201))
        project_id = made.get("projectId") or made.get("id") or (made.get("project") or {}).get("projectId")
        after_create = wire.credits()
        locked, lock_body = j.call("POST", f"/v2/projects/{project_id}/lock",
                                   {"expectedRevision": made.get("revision") or 0}, ok=(400, 404, 409, 422))
        rows = stack_ledger.rows(j.stack, founder_id)
        record["second_project"] = {"status": status, "projectId": project_id, "balance_before": before,
                                    "balance_after": after_create, "rows": charge.project_rows(rows, project_id),
                                    "lock": {"status": locked, "code": (lock_body or {}).get("code")},
                                    "balance_after_lock": wire.credits(),
                                    "log": cloud_log.lines(j.stack, "project_bought", project_id=project_id,
                                                           since_offset=offset)}
        h.record_assert({"status": 201, "rows": [], "balance": f"{before} unmoved", "log": [],
                         "lock": {"status": "a refusal of its own", "code": f"not {fake.INSUFFICIENT_PROJECT}"}},
                        record["second_project"])
        assert status in (200, 201) and project_id, made
        assert record["second_project"]["rows"] == [], record["second_project"]
        assert after_create == before == charge.GRANT_CREDITS - fake.RECORD_PRICE, record["second_project"]
        assert locked >= 400 and (lock_body or {}).get("code") != fake.INSUFFICIENT_PROJECT, record["second_project"]
        assert record["second_project"]["balance_after_lock"] == before, record["second_project"]
        assert not record["second_project"]["log"], record["second_project"]
    with j.recorder.step("interviewer: STAND-IN -- the balance at 0, as one project with the interviewer leaves it once "
                         "its first lock is bought (keel-cloud 251: 2,500 - 1,000 at the lock - 1,500)", party="stack",
                         kind="protocol") as h:
        stack_ledger.stand_in_balance(j.stack, founder_id, run, to=0, spec=SPEC, label="zero-at-lock",
                                      what="the balance at 0, as the journey's own lock would have left it on Keel's door")
        h.record_wire({"to": 0}, {"creditsAvailable": wire.credits()})
        assert wire.credits() == 0
    with j.recorder.step("interviewer (keel-cloud 250 FR-7): a text link on this project is served with the owner at 0 "
                         "-- state OPEN, its parts; nothing reads INACTIVE for the balance any more",
                         party="participant", kind="assert") as h:
        made = _send_link(j, "TEXT", ZERO_PERSON)
        response = _participant(j, "GET", made["token"], "/interview")
        body = _json_of(response)
        record["served_at_zero"] = {"balance": wire.credits(), "status": response.status_code,
                                    "state": body.get("state"), "served": charge.served(response.status_code, body),
                                    "inactive_retired": charge.INACTIVE_RETIRED}
        h.record_assert({"balance": 0, "status": 200, "state": charge.OPEN, "served": True}, record["served_at_zero"])
        assert wire.credits() == 0 and charge.served(response.status_code, body), record["served_at_zero"]
        assert body.get("state") != charge.INACTIVE_STATE, body
    if vs.LINK_B2B in roles and not record.get("short"):
        other = labels[vs.LINK_B2B]
        name = fake.FACE_NAMES[fake.PRESELECTED]
        with j.recorder.step(f"interviewer (keel-web 187 FR-3(c), keel-cloud 247 FR-3): New link's two video rows for "
                             f"{other} read *Set up first* (the project has paid: no price) with the on-card line; then "
                             f"that kind is set up from its card for NOTHING -- *Already paid*, *Record {name}* -- 202, "
                             "the balance still 0, no second charge", party="founder", kind="assert") as h:
            sent = iv.Interviews(j.page, j.recorder, j.web_base, patience=j.patience, guide=j.guide)
            rows_before = sent.formats_for(j.project_id, other)
            formats = rows_before["formats"]
            persona = _persona(j)
            persona.sent(j.project_id)
            balance_before = wire.credits()
            ledger_before = _rows(j, record)
            pressed = persona.set_up(other, fake.PRESELECTED)
            record["second_kind"] = {"rows_before": {k: v for k, v in formats.items() if k != "_on_card"},
                                     "on_card": formats.get("_on_card"), "status": pressed["status"],
                                     "popup": pressed["popup"], "view": pressed["body"],
                                     "balance_before": balance_before, "balance_after": wire.credits(),
                                     "ledger_rows_added": _rows(j, record) - ledger_before}
            video = [v for k, v in formats.items() if k != "_on_card" and v.get("format") != "TEXT"]
            h.record_assert({"video rows": {"disabled": True, "status": iv.format_set_up_first(None)},
                             "on_card": iv.format_set_up_on_card(other), "status": 202,
                             "popup": {"paid": "true", "confirm": ivs.record_face(name, None)},
                             "balance": balance_before, "ledger_rows_added": 0}, record["second_kind"])
            assert video and all(v["disabled"] and v.get("status") == iv.format_set_up_first(None) for v in video), video
            assert formats.get("_on_card") == iv.format_set_up_on_card(other), formats
            assert pressed["status"] == 202 and pressed["popup"]["paid"] == "true", pressed
            assert pressed["popup"]["confirm"] == ivs.record_face(name, None), pressed["popup"]
            assert ivs.SETUP_ALREADY_PAID in (pressed["popup"].get("cost") or ""), pressed["popup"]
            assert wire.credits() == balance_before == 0, wire.credits()
            assert record["second_kind"]["ledger_rows_added"] == 0, record["second_kind"]
        _ready(j, wire, record, fake.PRESELECTED, "the second kind's set-up (free)", link=vs.LINK_B2B)
    with j.recorder.step(f"interviewer (keel-cloud 251 FR-1): STAND-IN -- the balance at {NINE_HUNDRED}; New project is "
                         "NOT refused (201, no row, no credits refused: line) -- the 422 moved to the first lock; then the "
                         "balance back to 0", party="stack", kind="assert") as h:
        stack_ledger.stand_in_balance(j.stack, founder_id, run, to=NINE_HUNDRED, spec=SPEC, label="nine-hundred",
                                      what="the balance at 900, under one project, to see New project stay free")
        projects_before = len((j.get("/v2/me/projects") or {}).get("projects") or [])
        offset = cloud_log.offset(j.stack)
        status, body = j.call("POST", "/v2/projects", _new_project_body(j), ok=(200, 201))
        project_id = body.get("projectId") or body.get("id") or (body.get("project") or {}).get("projectId")
        projects_after = len((j.get("/v2/me/projects") or {}).get("projects") or [])
        rows = stack_ledger.rows(j.stack, founder_id)
        record["refused_project"] = {"balance": wire.credits(), "status": status, "projectId": project_id,
                                     "projects": [projects_before, projects_after],
                                     "rows": charge.project_rows(rows, project_id) if project_id else None,
                                     "log": cloud_log.lines(j.stack, "credits_refused", since_offset=offset)}
        h.record_assert({"status": 201, "balance": NINE_HUNDRED, "made": 1, "rows": [], "log": []},
                        record["refused_project"])
        assert status in (200, 201) and project_id, body
        # the project's id on the 201 is the proof it was made (`/v2/me/projects`' count is recorded, not read)
        assert wire.credits() == NINE_HUNDRED, record["refused_project"]
        assert record["refused_project"]["rows"] == [] and not record["refused_project"]["log"], \
            record["refused_project"]
        stack_ledger.stand_in_balance(j.stack, founder_id, run, to=0, spec=SPEC, label="zero-back",
                                      what="the balance back to 0 for the rest of the leg")
        assert wire.credits() == 0


def _new_project_body(j) -> dict:
    """What `POST /v2/projects` takes (the corridor's New project: a name alone), named from the entry."""
    return {"name": f"{j.entry.title} · spec 154's second project", "scope": getattr(j, "scope", None) or "ALL"}


def _retired_doors(j, record: dict) -> None:
    """Spec 154: the doors keel-cloud 247 / keel-web 187 took away, named once -- *Change who asks* (IM10) and its refusal
    at a low balance (IM11), the inactive link (keel-cloud 250: no link is INACTIVE for the balance), L1's carousel."""
    with j.recorder.step("interviewer (spec 154): the change of face, its refusal at a low balance and the inactive "
                         "link are not walked -- the product has no door for them (keel-cloud 247 FR-1 / FR-6, 250 "
                         "FR-7, keel-web 187)", party="stack", kind="note") as h:
        record["retired"] = {"IM10": marks.RETIRED["IM10"], "IM11": marks.RETIRED["IM11"],
                             "inactive": "keel-cloud 250: no link is INACTIVE for the balance; served at 0 instead"}
        h.record_wire({"walked": "nothing"}, record["retired"])


def _role_ids(j) -> dict[str, str]:
    persona = j.get(j.project("/persona")) or {}
    out = {}
    for t in persona.get("respondentTypes") or []:
        out[vs.LINK_B2B if t.get("commercialLink") else vs.LINK_PRIMARY] = t.get("roleId")
    return out


def _served_parts(interview: dict) -> list[dict]:
    """The parts a role's link serves and their items in order -- the gate first in part 1 (094 `PassageComposer`)."""
    parts = []
    for part in interview.get("parts") or []:
        items = [i.get("dimension") for i in part.get("items") or []]
        if int(part.get("part")) == 1 and interview.get("gate"):
            items = [interview["gate"].get("dimension")] + items
        parts.append({"part": int(part.get("part")), "items": items})
    return parts


def _the_recording(j, wire: _Wire, record: dict) -> None:
    """What keel-cloud stored, held to what each role's link serves (the dry run's Interview is a link's, 094 FR-G)."""
    with j.recorder.step("interviewer (094 FR-B): every role's clips in the spoken order, as its link is served; the "
                         "solution passage reads the idea's three lines; no founder's word, the thanks the default; the "
                         "pilot ask last; each clip the fake's one-second file at 0.1 s a word", party="stack",
                         kind="assert") as h:
        # spec 154 FR-3 (keel-cloud 247, document 38): one recording per kind, keyed by role -- merged here as 094's one
        # (the primary kind's face and status, every kind's clips, each with its role) for the marks that read it
        stored = stack_ledger.recordings(j.stack, j.project_id)
        roles_by_link = _role_ids(j)
        per_kind = {link: stored["recordings"].get(role_id) for link, role_id in roles_by_link.items()}
        primary_kind = per_kind.get(vs.LINK_PRIMARY) or {}
        rec = {"face": primary_kind.get("face"), "status": primary_kind.get("status"),
               "readyAt": primary_kind.get("readyAt"),
               "clips": [c for link in (vs.LINK_PRIMARY, vs.LINK_B2B) for c in ((per_kind.get(link) or {}).get("clips") or [])],
               "kinds": {link: {k: (v or {}).get(k) for k in ("face", "status", "readyAt", "chargedAt")}
                         for link, v in per_kind.items()}}
        record["recording"] = rec
        record["schema_version"] = stored.get("schema_version")
        _, idea = wire("GET", "/idea")
        record["idea"] = {"name": idea.get("shortName") or idea.get("what"), "what": idea.get("what"),
                          "how": idea.get("how"), "belief": idea.get("belief")}
        record["word"] = stored.get("pitch") or ""
        roles = {}
        tries = {}
        for link, role_id in roles_by_link.items():
            # spec 154 (keel-cloud 247 FR-4): `try/{roleId}` opens for a kind set up alone -- 409 NOT_READY otherwise
            if not per_kind.get(link):
                status, refused = wire("GET", fake.try_route(role_id), ok=(409,))
                record.setdefault("try_refused", {})[link] = {"status": status, "code": refused.get("code")}
                assert refused.get("code") == fake.NOT_READY, refused
                continue
            _, served = wire("GET", fake.try_route(role_id))
            tries[link] = served
            roles[link] = {"kind": served.get("kind"), "parts": _served_parts(served), "roleId": role_id,
                           # spec 124 FR-2 (keel-cloud 194 FR-1): where the link asks its condition aloud -- before the
                           # gate on a gated link, before the idea elsewhere -- and what the clip says
                           "condition": _condition_place(served),
                           # spec 179 FR-3 (keel-cloud 295 FR-1): the problem check said aloud, where the link serves
                           # one -- the question as served
                           "check": _check_place(served),
                           # spec 175 FR-4 (keel-cloud 288 FR-11b): a money link whose idea film is built says the
                           # plate's two lines in place of the idea paragraph
                           "money_film": fake.is_money_film_link(served)}
        record["roles"] = roles
        record["tries"] = {k: {"tryRun": v.get("tryRun"), "formats": v.get("formats"),
                               "clips": sorted(((v.get("interviewer") or {}).get("clips") or {}).keys())}
                           for k, v in tries.items()}
        record["pilot"] = {"served": {f"try {k}": bool(((v.get("interviewer") or {}).get("clips") or {}).get("pilot"))
                                      for k, v in tries.items()}}
        clip_bytes = fake.fake_clip_bytes(j.stack.keel_cloud)
        off = [c for c in rec.get("clips") or [] if c.get("status") != "DONE"
               or (clip_bytes is not None and c.get("bytes") != clip_bytes)
               or c.get("durationSeconds") != fake.fake_seconds(c.get("script"))]
        h.record_assert({"face": FIRST_FACE, "status": "READY", "roles": sorted(roles), "off the fake": []},
                        {"face": rec.get("face"), "status": rec.get("status"), "roles": roles,
                         "clips": [(c.get("role"), c.get("kind"), c.get("itemId")) for c in rec.get("clips") or []],
                         "off the fake": off, "schema_version": stored.get("schema_version")})
        assert rec.get("face") == FIRST_FACE and rec.get("status") == "READY", rec.get("status")
        assert int(stored.get("schema_version") or 0) >= 38, stored.get("schema_version")   # 38 since keel-cloud 247
        assert not off, off
    record["tries_served"] = tries
    _framing_lines(j, record, tries)
    _follow_up_clips(j, record, tries)


def _follow_up_clips(j, record: dict, tries: dict) -> None:
    """Spec 051 (keel-cloud 103 FR-6), IM27's record and a plain assertion: every role's set holds one FOLLOW_UP clip
    per rung its link walks (the served `followUps[]`: five on a B2B practitioner's link, three on the decision-maker's,
    every rung a B2C link serves), each saying *One more thing.* (keel-cloud 144 FR-2) and the registry's spoken wording, DONE -- and the
    served `clips.followUp` names exactly those rungs. Since keel-cloud 154 (spec 086 FR-5) the spoken wording is filled
    with the project's words (`vs.follow_up_clip`: the job, the idea's name, the founder's item, effort and step), and
    the served `followUps[].spoken` is that filled line."""
    sets = fake.role_sets(record["recording"])
    roles = {}
    for link, served in tries.items():
        want = [f.get("dimension") for f in served.get("followUps") or []]
        spoken_words = {f.get("dimension"): f.get("spoken") for f in served.get("followUps") or []}
        clips = [{"itemId": c.get("itemId"), "script": c.get("script"), "status": c.get("status")}
                 for c in sets.get(link) or [] if c.get("kind") == "FOLLOW_UP"]
        roles[link] = {"want": want, "spoken": spoken_words, "clips": clips,
                       # keel-cloud 154: each rung's clip words as the mirror fills them from the project
                       "said": {d: vs.follow_up_clip(j.entry, served, d) for d in want},
                       "served": sorted(((served.get("interviewer") or {}).get("clips") or {}).get("followUp") or {})}
    record["follow_up_clips"] = {"roles": roles, "full": not record.get("short")}
    with j.recorder.step("interviewer (keel-cloud 103 FR-6): every role holds one FOLLOW_UP clip per rung its link "
                         "walks -- One more thing. (keel-cloud 144) and the rung's spoken wording, DONE -- and serves "
                         "them by rung",
                         party="stack", kind="assert") as h:
        h.record_assert({link: {"rungs": r["want"], "script": f"{fake.ONE_MORE_THING} {{spoken}}"} for link, r in roles.items()},
                        roles)
        for link, r in roles.items():
            # keel-cloud 118: a rung may carry a second *#also* clip (its deciding line's other half); it rides beside
            # the rung's own clip, on a rung the link walks, DONE -- and is not a rung of its own.
            rung_clips = [c for c in r["clips"] if "#also" not in (c["itemId"] or "")]
            also = [c for c in r["clips"] if "#also" in (c["itemId"] or "")]
            assert r["want"] and [c["itemId"] for c in rung_clips] == r["want"], (link, r)
            assert all(c["script"] == fake.follow_up_script(r["said"][c["itemId"]]) and c["status"] == "DONE"
                       for c in rung_clips), (link, r["clips"], r["said"])
            assert all(c["itemId"].split("#")[0] in r["want"] and c["status"] == "DONE"
                       and c["script"].startswith(fake.ONE_MORE_THING) for c in also), (link, also)
            assert all(r["spoken"][d] == r["said"][d] for d in r["want"]), (link, r["spoken"], r["said"])
            assert r["served"] == sorted(r["want"]), (link, r["served"])


def _condition_place(served: dict) -> dict | None:
    """Spec 124 FR-2 (keel-cloud 194 FR-1, `PassageComposer.conditionOf`): `{where, script}` -- `gate` (said after the
    problem passage, before the gate's ITEM) or `idea` (after the OPENING, before the idea) -- for a link that asks a
    condition, else None."""
    condition = fake.condition_of(served)
    if not condition:
        return None
    return {"where": "gate" if served.get("gate") else "idea", "script": fake.condition_clip(condition["question"])}


def _check_place(served: dict) -> dict | None:
    """Spec 179 FR-3 (keel-cloud 295 FR-1, `PassageComposer.checkOf`): `{script}` -- the CHECK clip's words, the
    problem check's question as served -- for a link that serves one, else None."""
    script = fake.check_clip(served)
    return None if script is None else {"script": script}


def _framing_words(served: dict, role: dict, *, with_condition: bool = True) -> dict[str, dict]:
    """Spec 050 FR-1 (keel-cloud 101): what each passage of a role must say, from the interview its link serves -- the
    opening whole; the problem passage whole (`{topic} That's the problem. ...`); the idea passage's opening and close
    (the reveal's three lines between are IM4's), its count part 2's items on the full link and every served item on the
    decision-maker's. Spec 124 FR-3 (keel-cloud 194 FR-2): on a gated part 1 the problem passage says the checks and
    counts the items alone (the gate is not counted); where the condition comes before the idea the opening names the
    check; the CONDITION clip says *{question} Yes or no.* -- `with_condition` False reads a recording from before 194
    (no CONDITION clip), whose passages say 101's words."""
    commercial = served.get("kind") == "COMMERCIAL_LINK"
    counts = {int(part["part"]): len(part["items"]) for part in role["parts"]}
    gated = bool(served.get("gate"))
    place = _condition_place(served) if with_condition else None
    checked = bool(place) and place["where"] == "idea"
    out = {"OPENING": {"whole": fake.opening(served.get("founderFirstName"), commercial, checked=checked)}}
    if place:
        out["CONDITION"] = {"whole": place["script"]}
    # spec 179 FR-3 (keel-cloud 295 FR-1): the CHECK clip says the check's question as served, nothing added -- read
    # where the recording holds one (`role["check"]` on a record since 295)
    if role.get("check") and with_condition:
        out["CHECK"] = {"whole": role["check"]["script"]}
    if 1 in counts:
        out["PROBLEM"] = {"whole": fake.problem_passage(served.get("topic") or "", counts[1] - 1, gated=True)
                          if gated and with_condition else fake.problem_passage(served.get("topic") or "", counts[1])}
    if 2 in counts or commercial:
        n = sum(counts.values()) if commercial else counts[2]
        # spec 071 (keel-cloud 133 FR-6, T018): the problem in one sentence is said before *Now the idea.* where the
        # link serves it -- the decision-maker's `Idea.problem` always, a person's `Reveal.problem` where part 1 is not
        problem = (served.get("idea") or {}).get("problem") if commercial else (served.get("reveal") or {}).get("problem")
        out["SOLUTION"] = {"starts": fake.solution_opening(problem), "ends": fake.solution_close(n)}
    return out


def _says(script: str, want: dict) -> bool:
    script = script or ""
    return (script == want["whole"]) if "whole" in want else (
        script.startswith(want["starts"]) and script.endswith(want["ends"]))


def _framing_lines(j, record: dict, tries: dict) -> None:
    """Spec 050 FR-1, a plain assertion on what keel-cloud stored: every role's opening, problem and idea passages say
    101's framing lines (`harness/interviewer_fake.py`, copied from `PassageComposer`)."""
    with j.recorder.step("interviewer (keel-cloud 101): every role's opening says whose idea it is and the route, the "
                         "problem and the idea passages close on Take a moment and the count", party="stack",
                         kind="assert") as h:
        sets = fake.role_sets(record["recording"])
        out = {}
        for link, served in tries.items():
            # spec 124 FR-2: a recording from before keel-cloud 194 holds no CONDITION clip -- read in 101's words
            since_194 = any(c.get("kind") == "CONDITION" for c in sets.get(link) or []) \
                or not record["roles"][link].get("condition")
            want = _framing_words(served, record["roles"][link], with_condition=since_194)
            have = {c.get("kind"): c.get("script") for c in sets.get(link) or [] if c.get("kind") in want}
            out[link] = {kind: {"want": w, "said": have.get(kind), "ok": _says(have.get(kind), w)}
                         for kind, w in want.items()}
        record["framing"] = out
        h.record_assert({link: {k: "101's words" for k in v} for link, v in out.items()}, out)
        bad = {link: [k for k, v in kinds.items() if not v["ok"]] for link, kinds in out.items()}
        assert out and not any(bad.values()), {link: {k: out[link][k] for k in ks} for link, ks in bad.items() if ks}


def _backfill(j, wire: _Wire, record: dict) -> None:
    """Spec 050 FR-5 (keel-cloud 101 FR-2): a recording in the words from before 101 re-renders its opening, problem
    and idea passages at no charge on the first read, the old clips serving until the new are stored. The stack cannot
    record in old words any more, so it is seeded -- STAND-IN 4, the stored scripts of those clips put back to the old
    words (`stack.ledger.stand_in_old_words`) -- and the first read is the founder's Try it yourself (`GET interviewer/
    try/{roleId}`, 101 judgement call 4: the same `backfill` a stranger's link read runs). Then: one new clip per role
    and kind, stored with today's words, the old ids gone from the set and from what the next read serves, the
    recording READY throughout, and no ledger row.

    Spec 051 FR-8 (keel-cloud 103 FR-6), on the same read: the recording is also made one from before 103 -- STAND-IN 5,
    its FOLLOW_UP clips taken out (`stack.ledger.stand_in_no_follow_ups`) -- so the first read serves `clips.followUp`
    `{}` and queues one line per rung per role at no charge; then each rung's clip is stored again, DONE, in the same
    words (*One more thing.* -- keel-cloud 144 -- and the registry's spoken wording), and served."""
    rec = record["recording"]
    today = {c["id"]: c for c in rec.get("clips") or [] if c.get("kind") in ("OPENING", "PROBLEM", "SOLUTION")}
    old = {cid: fake.before_101(c["kind"], c["script"]) for cid, c in today.items()}
    follow = {(c["role"], c["itemId"]): c for c in rec.get("clips") or [] if c.get("kind") == "FOLLOW_UP"}
    with j.recorder.step("interviewer: STAND-IN -- the stored recording's opening, problem and idea passages put back "
                         "to the words from before keel-cloud 101, and its follow-up clips taken out (a recording "
                         "from before keel-cloud 103)", party="stack", kind="protocol") as h:
        seeded = stack_ledger.stand_in_old_words(j.stack, j.project_id, old)
        removed = stack_ledger.stand_in_no_follow_ups(j.stack, j.project_id)
        h.record_wire({"clips": {cid: (today[cid]["role"], today[cid]["kind"]) for cid in old},
                       "follow-ups": sorted(f"{r}:{d}" for r, d in follow)},
                      {"seeded": seeded, "old words": old, "follow-ups taken out": removed})
        assert seeded == len(old) and old, (seeded, old)
        assert removed == len(follow) and follow, (removed, sorted(follow))
    with j.recorder.step("interviewer (keel-cloud 101 FR-2, 103 FR-6): the first read re-renders the passages in "
                         "today's words and stores each rung's follow-up again, at no charge -- one new clip per role "
                         "and kind, the old clips gone once the new are stored, READY throughout, no ledger row",
                         party="founder", kind="assert") as h:
        rows_before = _rows(j, record)
        roles = _role_ids(j)
        served_before = {link: wire("GET", f"/interviewer/try/{rid}")[1] for link, rid in roles.items()}
        statuses, swapped, followed, waited = [], {}, {}, 0.0
        while waited <= 90 * j.patience:
            # spec 154 (keel-cloud 247): every kind's recording, its clips together (each carries its role)
            kinds = stack_ledger.recordings(j.stack, j.project_id).get("recordings") or {}
            statuses += [(kind or {}).get("status") for kind in kinds.values()]
            clips = [c for kind in kinds.values() for c in (kind or {}).get("clips") or []]
            swapped = {}
            for cid, c in today.items():
                same = [x for x in clips if x.get("role") == c["role"] and x.get("kind") == c["kind"]]
                swapped[cid] = {"role": c["role"], "kind": c["kind"], "now": [(x.get("id"), x.get("status"))
                                                                              for x in same],
                                "ok": len(same) == 1 and same[0].get("id") != cid and same[0].get("status") == "DONE"
                                and same[0].get("script") == c["script"]}
            followed = {}
            for (role, dim), c in follow.items():
                same = [x for x in clips if x.get("role") == role and x.get("kind") == "FOLLOW_UP"
                        and x.get("itemId") == dim]
                followed[f"{role}:{dim}"] = {"now": [(x.get("id"), x.get("status")) for x in same],
                                             "ok": len(same) == 1 and same[0].get("id") != c["id"]
                                             and same[0].get("status") == "DONE"
                                             and same[0].get("script") == c["script"]}
            if all(v["ok"] for v in swapped.values()) and all(v["ok"] for v in followed.values()):
                break
            time.sleep(2)
            waited += 2
        served_after = {link: wire("GET", f"/interviewer/try/{rid}")[1] for link, rid in roles.items()}
        refs = {link: {slot: (((v.get("interviewer") or {}).get("clips") or {}).get(slot) or {}).get("clipId")
                       for slot in ("opening", "problem", "solution")} for link, v in served_after.items()}
        refs_before = {link: {slot: (((v.get("interviewer") or {}).get("clips") or {}).get(slot) or {}).get("clipId")
                              for slot in ("opening", "problem", "solution")} for link, v in served_before.items()}
        still_old = sorted({cid for link in refs.values() for cid in link.values() if cid in today})
        fu_before = {link: sorted((((v.get("interviewer") or {}).get("clips") or {}).get("followUp") or {}))
                     for link, v in served_before.items()}
        fu_after = {link: sorted((((v.get("interviewer") or {}).get("clips") or {}).get("followUp") or {}))
                    for link, v in served_after.items()}
        # the served map is keyed by rung alone (keel-cloud 118: a rung's #also clip is stored beside it, served by its
        # item id off the recording -- finding F-15), so the backfill serves the rungs and stores the #also clips again
        fu_want = {link: sorted(d for r, d in follow if r == link and "#also" not in (d or "")) for link in roles}
        record["backfill"] = {"seeded": len(old), "swapped": swapped, "statuses": sorted(set(statuses)),
                              "waited_s": waited, "served_before": refs_before, "served_after": refs,
                              "ledger_rows_added": _rows(j, record) - rows_before,
                              "follow_ups": {"taken_out": removed, "stored": followed, "served_before": fu_before,
                                             "served_after": fu_after, "want": fu_want}}
        h.record_assert({"swapped": {cid: True for cid in today}, "statuses": ["READY"], "served old ids": [],
                         "ledger rows added": 0, "follow-ups": {"served before": {k: [] for k in fu_want},
                                                                "stored": {k: True for k in followed},
                                                                "served after": fu_want}},
                        {**record["backfill"], "served old ids": still_old})
        assert all(v["ok"] for v in swapped.values()), swapped
        assert all(v["ok"] for v in followed.values()), followed
        assert set(statuses) == {"READY"}, statuses
        assert not still_old, refs
        assert all(v == [] for v in fu_before.values()), fu_before
        assert fu_after == fu_want, (fu_after, fu_want)
        assert record["backfill"]["ledger_rows_added"] == 0, record["backfill"]
    if record.get("follow_up_clips") is not None:
        record["follow_up_clips"]["backfill"] = {**record["backfill"]["follow_ups"],
                                                 "statuses": record["backfill"]["statuses"],
                                                 "ledger_rows_added": record["backfill"]["ledger_rows_added"]}


def _counts(j, wire: _Wire, record: dict) -> dict:
    invitations = (wire("GET", "/invitations")[1]).get("invitations") or []
    standings = j.get(j.project("/standings")) or {}
    return {"invitations": len(invitations), "answered": sum(1 for i in invitations if i.get("status") == "ANSWERED"),
            "pilot": (standings.get("pilot") or {}).get("optedIn"), "ledger": _rows(j, record)}


def _dry_run(j, wire: _Wire, record: dict) -> None:
    """Decision 6: Try it yourself, per role -- the same Interview with clips, on the founder's route; stores nothing."""
    with j.recorder.step("interviewer (decision 6): Try it yourself serves each role's whole interview with its clips "
                         "and `tryRun`, its clips on the founder's own route (206 to a Range), and writes nothing -- "
                         "no invitation, no response, no pilot, no ledger row", party="founder", kind="assert") as h:
        before = _counts(j, wire, record)
        roles = _role_ids(j)
        _, served = wire("GET", f"/interviewer/try/{roles[vs.LINK_PRIMARY]}")
        player = served.get("interviewer") or {}
        opening = (player.get("clips") or {}).get("opening") or {}
        founder_clip = wire.clip(opening.get("url") or "", "bytes=0-99")
        drawn = _dry_run_on_screen(j, served)
        after = _counts(j, wire, record)
        clips = len(_all_clips(player.get("clips") or {})) + sum(
            1 + (1 if v.get("more") else 0) for v in (player.get("items") or {}).values())
        record["dry_run"] = {"tryRun": served.get("tryRun"), "clips": clips, "before": before, "after": after,
                             "writes": drawn["writes"], "founder_clip": founder_clip, "opening_url": opening.get("url"),
                             "mark": player.get("mark"), "screen": drawn}
        h.record_assert({"tryRun": True, "mark": fake.MARK, "url": f"/v2/projects/{j.project_id}/interviewer/clips/",
                         "clip": 206, "before == after": True}, record["dry_run"])
        assert served.get("tryRun") is True and player.get("mark") == fake.MARK, served.get("tryRun")
        assert (opening.get("url") or "").startswith(f"/v2/projects/{j.project_id}/interviewer/clips/"), opening
        assert founder_clip["status"] == 206, founder_clip
        assert before == after, (before, after)
        # spec 160 (keel-web 256 FR-6): the dry run's chip names her too, *· try run* after it
        face_name = ((player.get("face") or {}).get("name")) or fake.FACE_NAMES[FIRST_FACE]
        assert drawn["mark"] == ivs.face_mark(face_name, try_run=True) and drawn["done"]["tryRun"], drawn
        stores = [w for w in drawn["writes"] if w not in drawn["reads"]]
        assert ivs.TRY_NOTHING_STORED in drawn["done"]["text"] and not stores, drawn
        assert drawn["first"]["question"] and drawn["videos"] == 1, drawn
        # keel-web 072 on the dry run: the mic tested, the answer read by the founder's own classify route and held
        # spec 170 (keel-web 266 FR-2): the mic passes on sound -- *Your mic works.*, never the hello's words
        assert drawn["mic"]["after"]["mic_heard"] == ivs.MIC_WORKS, drawn["mic"]
        assert ivs.HELD in drawn["hold"]["status"] and drawn["hold"]["went_on"], drawn["hold"]
        # keel-web 075 FR-4: End's screen says the microphone is off, and nothing listens
        assert drawn["mic_off"]["shown"] and drawn["mic_off"]["text"] == ivs.MIC_OFF, drawn["mic_off"]
        assert drawn["mic_off"]["listening"] is False, drawn["mic_off"]
        # keel-web 096 FR-3: where the gate serves the segment's chip it is asked first and read by the page itself
        # (`readWords`: the cloud's reader knows the gate's question, not the chip's). Spec 074 (keel-web 115): every
        # spoken window is recorded, so the founder's answer goes to their own `interviewer/answer` route (written down,
        # then read; the chip's too, its words read on the page) -- never `classify`
        assert any(r["url"].split("?")[0].endswith(f"/v2/projects/{j.project_id}/interviewer/answer")
                   for r in drawn["reads"]), drawn["reads"]
        assert not any(r["url"].split("?")[0].endswith("/classify") for r in drawn["reads"]), drawn["reads"]
        # spec 075 FR-5 (keel-cloud 144 FR-1, keel-web 126 FR-2): the dry run writes down as a link does -- the hello
        # and the story through the founder's own `interviewer/transcribe`, the story taken (never a miss)
        faults = dry_run_written_down(drawn, (served.get("gate") or {}).get("itemId"), DRY_RUN_STORY)
        h.record_assert({"hello": {"route": "interviewer/transcribe", "status": 200, "text": "hello"},
                         "story": {"route": "interviewer/transcribe", "itemId": (served.get("gate") or {}).get("itemId"),
                                   "status": 200, "text": DRY_RUN_STORY, "held": True, "miss words": []}},
                        {"transcribed": drawn.get("transcribed"), "story": drawn.get("story"), "faults": faults})
        assert not faults, faults
    _dry_run_guard(j, wire, record, served)


def _dry_run_guard(j, wire: _Wire, record: dict, served: dict) -> None:
    """Spec 048 FR-6 / FR-3 on the founder's side: the same cases through the dry run's own classify route
    (`POST /v2/projects/{projectId}/interviewer/classify`, keel-cloud 099 T011) on Try it yourself's items -- the same
    validators, the founder's own routing (the fake for an eval founder), nothing stored; and an item the dry run does
    not serve is 422 ITEM_NOT_ON_FORM."""
    with j.recorder.step("classifier guard (spec 048 FR-6): the cases through Try it yourself's own classify route -- "
                         "no confident wrong answer, the corrections right, nothing stored; an item not on its form "
                         "422 ITEM_NOT_ON_FORM", party="founder", kind="assert") as h:
        items = guard.served_items(served)

        def post(body: dict) -> tuple[int, dict]:
            status, got = j.call("POST", j.project("/interviewer/classify"), body, ok=(200, 409, 422))
            return status, got if isinstance(got, dict) else {}

        before = _counts(j, wire, record)
        report = guard.run(post, items)
        refused, refusal = j.call("POST", j.project("/interviewer/classify"),
                                  {"itemId": "not-an-item-of-this-form", "heard": "yes"}, ok=(422,))
        after = _counts(j, wire, record)
        summary = report.summary()
        record["dry_run_guard"] = {**report.to_json(), "foreign": {"status": refused, "body": refusal},
                                   "before": before, "after": after}
        h.record_assert({"wrong": 0, "refused": 0, "foreign": 422, "before == after": True},
                        {k: v for k, v in summary.items()} | {"foreign": {"status": refused, "body": refusal},
                                                              "before": before, "after": after})
        assert not report.refused and not report.wrong, summary
        assert all(v == "right" for v in report.corrections.values()), report.corrections
        assert (refusal.get("code") if isinstance(refusal, dict) else None) == "ITEM_NOT_ON_FORM", refusal
        assert before == after, (before, after)


def dry_run_written_down(drawn: dict, gate_item: str | None, story: str) -> list[str]:
    """Spec 075 FR-5 (keel-cloud 144 FR-1, keel-web 126 FR-2), judged off what the dry run's screen did: the hello
    written down through the founder's `interviewer/transcribe` (200, *hello*) and never read through `interviewer/
    answer` (126 retired that workaround); the story said into its window written down through the same route on the
    gate's id (200, the words said) and taken -- held, no miss words on its window (*That didn't match an option*,
    126's didn't-catch lines), never tagged *not taken*. The faults, by name; none is right."""
    faults = []
    said = drawn.get("transcribed") or []
    hello = [t for t in said if (t.get("text") or "").strip().lower() == "hello"]
    if not hello or any(t.get("status") != 200 for t in hello):
        faults.append("the hello was not written down through interviewer/transcribe")
    answered = [r for r in drawn.get("answered") or [] if (r.get("heard") or "").strip().lower() == "hello"]
    if answered:
        faults.append("the hello was read through interviewer/answer (the workaround keel-web 126 retired)")
    x = drawn.get("story") or {}
    if not x.get("reached"):
        faults.append("the dry run never reached the story's window")
        return faults
    # spec 076 (S-006's first light-gate walk of 075 FR-5): keel-web's *Test your mic* writes its hello down on the
    # link's first item -- the gate's id (`AiInterviewFlow.firstItemId`) -- so the story is the gate id's other take
    on_gate = [t for t in said if t.get("itemId") == gate_item and t not in hello]
    if len(on_gate) != 1 or on_gate[0].get("status") != 200:
        faults.append(f"the story was not written down once on the gate's id: {on_gate}")
    elif ss.without_done_word(" ".join((on_gate[0].get("text") or "").split())).rstrip(".") \
            != " ".join(story.split()).rstrip("."):
        faults.append(f"the story was written down as {on_gate[0].get('text')!r}")
    # keel-web 274 T0: the long window transcribes up to two minutes (`maxSeconds: 120`); 60 before it
    if on_gate and on_gate[0].get("maxSeconds") not in (None, 60, 120):
        faults.append(f"the story's window sent maxSeconds {on_gate[0].get('maxSeconds')}")
    # spec 172 FR-2 (keel-web 274 FR-2): the close acknowledged -- *Got it. Thank you.* (`ai-story-got-it`), never the
    # short answers' *Got it. Moving on... say no to change*
    hold = x.get("hold") or {}
    if hold.get("ack") != ivs.LONG_GOT_IT or hold.get("held"):
        faults.append(f"the story's close was not acknowledged with *{ivs.LONG_GOT_IT}*: {hold!r}")
    # spec 174 FR-4 (keel-cloud 287 judgement call 4, keel-web 283 FR-3): the founder's dry run serves no follow-up --
    # none on the story's reply, none asked
    served = [t for t in said if t.get("storyFollowUps")]
    asked = (x.get("told") or {}).get("follow_ups") or []
    if served or asked:
        faults.append(f"the dry run served the story's follow-ups: {[t.get('storyFollowUps') for t in served]} / "
                      f"asked {[a.get('question') for a in asked]}")
    seen = " ".join([x.get("sheet_text") or ""] + [str(v.get("status")) for v in x.get("statuses") or []])
    missed = [w for w in DRY_RUN_MISS_WORDS if w in seen]
    if missed or ivs.TAG_NOT_TAKEN in ((x.get("hold") or {}).get("heard") or ""):
        faults.append(f"the story read as a miss: {missed or ivs.TAG_NOT_TAKEN}")
    return faults


def _dry_run_story(player, served: dict) -> dict:
    """Spec 075 FR-5: after the first answer, on to the story -- a segment chip or the gate answered "yes" and held on
    the way -- then the story said into its window (ended by the pause) and its hold read. What it drew."""
    gate = served.get("gate") or {}
    condition = gate.get("condition") or {}
    on_the_way = []
    for _ in range(3):
        player.wait_phase("listening", timeout_s=40)
        q = player.question()
        if q and q in (gate.get("question"), condition.get("question")):
            player.wait_listening()
            player.say("yes", True)
            on_the_way.append({"question": q, "hold": player.hold(timeout_s=30)})
            continue
        try:
            # spec 174 FR-2 (keel-web 283 FR-2): keel-web 274's status line, or 283's record control in its place
            status_before = player.wait_story_window(timeout_s=10)
        except AssertionError:
            return {"reached": False, "question": q, "status": player.status(), "on_the_way": on_the_way}
        player.wait_listening()
        said_at = _now(player)
        # spec 172 FR-2 (keel-web 274 FR-1, FR-2): the story closed by the done word, acknowledged -- no hold on it;
        # spec 174 FR-2 / FR-4 (keel-web 283): closed by the stop where it is drawn, and the dry run serves no follow-up
        told = player.say_story(DRY_RUN_STORY, parts=1)
        hold = {"status": told.get("ack"), "ack": told.get("ack"), "ack_kind": told.get("ack_kind"),
                "held": told.get("held"), "heard": ""}
        statuses = [v for v in player.statuses() if v.get("question") == q]
        return {"reached": True, "question": q, "status_before": status_before, "said": DRY_RUN_STORY,
                "said_at": said_at, "hold": hold, "told": told, "statuses": statuses, "on_the_way": on_the_way,
                "sheet_text": " ".join((player.page.get_by_test_id("ai-sheet").first.text_content() or "").split())
                if player.page.get_by_test_id("ai-sheet").count() else ""}
    return {"reached": False, "on_the_way": on_the_way}


def _dry_run_on_screen(j, served: dict | None = None) -> dict:
    """keel-web 069 FR-007 and 072 on the founder's own page: *Try it yourself* on the specialists' card, *Test your
    mic* ("hello"), *Start the interview* (the opening plays on the one `<video>`), the first question answered aloud
    through the seam and **held** -- the walkthrough's frame of the hold photographed -- then End: *Nothing was
    stored.*, and the page posted nothing but the answer path's reads (the founder's own `interviewer/classify`, which
    store nothing; keel-cloud 099 T011). Spec 075 FR-5 (keel-cloud 144, keel-web 126 FR-2): before End the walk goes on
    to the story (through the gate, held) and says it; every `interviewer/transcribe` the page sent is kept
    (`transcribed`: the item, `maxSeconds`, the status, the words written down) -- the hello's and the story's."""
    j.context.add_init_script(ivs.SPEECH_SEAM)
    j.context.add_init_script(ivs.FLOW_TIMELINE)
    persona = _persona(j)
    persona.sent(j.project_id)
    persona.try_it(j.project_id, _labels(j)[vs.LINK_PRIMARY])
    # the button navigates inside the app; the seam's init script runs on a document's load, so the dry run's own
    # route is loaded once more (same URL) before anything is said
    j.page.reload(wait_until="load")
    player = ivs.Player(j.page, j.recorder, party="founder", patience=j.patience)
    transcribes: list = []

    def keep(response) -> None:
        if response.request.method == "POST" and response.url.split("?")[0].endswith("/interviewer/transcribe"):
            transcribes.append(response)

    j.page.on("response", keep)
    try:
        with player.step("founder tries the interview: Test your mic, Start the interview, one answer aloud and held, "
                         "on to the story, said and written down (keel-web 126), End") as h:
            try:
                j.page.get_by_test_id("ai-intro").wait_for(state="visible", timeout=30_000)
                player.requests.clear()
                mic = player.mic_test("hello")
                player.start()
                player.wait_phase("listening")
                stage = player.stage()
                first = player.sheet()
                player.wait_listening()
                player.say("yes", True)
                player.wait_status(ivs.HELD)
                h.add_screenshot(player.screenshot("try-hold"))     # the walkthrough's frame: the hold
                hold = player.hold()
                where = player.stage()["where"]
                story = _dry_run_story(player, served or {})   # spec 075 FR-5: the story written down
                if story.get("reached"):
                    h.add_screenshot(player.screenshot("try-story"))
                player.end()                                   # the dry run stops at End (069 FR-007)
                done = player.done()
                mic_off = player.mic_off()                     # keel-web 075 FR-4: the dry run's done screen too
            except Exception:
                h.add_screenshot(player.screenshot("try-stuck"))
                h.record_wire({"stuck": True}, player.where_it_stood())
                raise
            h.add_screenshot(player.screenshot("try-done"))
            posts = [r for r in player.requests if r["method"] != "GET"]
            return {"mark": stage["mark"], "first": first, "pilot_where": where, "done": done, "writes": posts,
                    "videos": stage["videos"], "mic": mic, "hold": hold, "mic_off": mic_off,
                    "reads": [r for r in posts if marks.READS.search(r["url"].split("?")[0])],
                    "story": story, "transcribed": [_transcribed(r) for r in transcribes],
                    "answered": [{"url": c["url"], "heard": (c.get("body") or {}).get("heard")}
                                 for c in player.classified if c["url"].split("?")[0].endswith("/interviewer/answer")]}
    finally:
        j.page.remove_listener("request", player._keep)
        j.page.remove_listener("response", keep)


def _transcribed(response) -> dict:
    """One `transcribe` the page sent, read after the walk: the item, `maxSeconds`, the status, the words."""
    body = response.request.post_data_json or {}
    try:
        got = response.json() if response.status == 200 else {}
    except Exception:  # noqa: BLE001 - a body that is not JSON
        got = {}
    return {"itemId": body.get("itemId"), "maxSeconds": body.get("maxSeconds"), "status": response.status,
            "text": got.get("text"), "url": response.url.split("?")[0], "window": body.get("window"),
            # spec 174 FR-4 (keel-cloud 287 judgement call 4): the dry run's story window serves no follow-up
            "storyFollowUps": got.get("storyFollowUps") if isinstance(got, dict) else None}


def _send_link(j, fmt: str, person: str) -> dict:
    """A link made on Sent's *Send more* (keel-web 069 S3): the format picked, *Someone I know*, the name, *Make their
    link* -- the batch keel-web received and the link it drew."""
    persona = _persona(j)
    sent = iv.Interviews(j.page, j.recorder, j.web_base, patience=j.patience, guide=j.guide)
    persona.sent(j.project_id)
    # spec 076 FR-3 (keel-web 127 FR-1): Someone I know is the name alone -- no about typed or sent
    made = sent.send_someone(j.project_id, _labels(j)[vs.LINK_PRIMARY], person, fmt=fmt)
    from evals.corpus_scenario import name_alone_faults                 # noqa: PLC0415 - corpus_scenario imports this
    assert name_alone_faults(made, person) == [], name_alone_faults(made, person)
    if made.get("retried"):
        # runs/DRIFT.md #88, RESOLVED by keel-web 070: a link refused 409 concurrency (an answer read on arrival moved the
        # project behind Sent) is read again and sent once more, silently -- the popup never shows the server's words.
        with j.recorder.step("interviewer (keel-web 070, DRIFT #88 closed): Send more's link was refused 409 "
                             "concurrency behind an arrival reading and keel-web sent it once more on the new "
                             "revision, silently -- made, and no server sentence drawn", party="founder") as h:
            first = made["retried"][0]
            h.record_assert({"retry": 201, "drawn": "no 'expected at revision'"},
                            {"first": first, "status": made["status"], "drawn": made.get("drawn")})
            assert made["status"] == 201, made
            assert "expected at revision" not in (made.get("drawn") or ""), made.get("drawn")
    batch = made["batch"] or {}
    link = (batch.get("links") or [{}])[0]
    assert made["status"] == 201 and made["url"] == link.get("url"), made
    return {"format": batch.get("format"), "url": link.get("url"), "invitationId": link.get("invitationId"),
            "token": _token(link.get("url") or ""), "formats": made["formats"], "by": "keel-web"}


def _ai_link(j, wire: _Wire, record: dict, *, answer: bool) -> None:
    """Decision 5 and FR-H: an AI-interviewer link's interview carries the player -- every clip on the link's own route,
    206 to a Range, 404 for a clip that is not this link's -- and its answers go back with `heard` / `how`."""
    with j.recorder.step("interviewer (FR-H): an AI-interviewer link is made once READY; the stranger's interview "
                         "carries `interviewer` (the face, the mark, every clip in order) and `formats` "
                         "[AI_INTERVIEWER]; its clips answer 206 to a Range, 200 whole, 404 for another role's clip",
                         party="participant", kind="assert") as h:
        made = _send_link(j, "AI_INTERVIEWER", AI_PERSON)
        response = _participant(j, "GET", made["token"], "/interview")
        interview = _json_of(response)
        player = interview.get("interviewer") or {}
        clips = player.get("clips") or {}
        opening = clips.get("opening") or {}
        part = _stranger_clip(j, opening.get("url") or "", "bytes=0-99")
        whole = _stranger_clip(j, opening.get("url") or "")
        own = {c.get("clipId") for c in _all_clips(clips)} | {
            r.get("clipId") for v in (player.get("items") or {}).values() for r in (v.get("clip"), v.get("more")) if r}
        others = [c for c in (record.get("recording") or {}).get("clips") or []
                  if c.get("role") != vs.LINK_PRIMARY and c.get("id") not in own]
        foreign_id = others[0]["id"] if others else str(uuid.uuid4())
        foreign = _stranger_clip(j, f"/v2/i/{made['token']}/interview/clips/{foreign_id}", "bytes=0-99")
        record["ai_link"] = {"made": made, "status": response.status_code, "formats": interview.get("formats"),
                             "face": player.get("face"), "mark": player.get("mark"), "clips": sorted(clips),
                             "items": len(player.get("items") or {}), "own clips": len(own)}
        record["range"] = {"part": part, "whole": whole,
                           "foreign": {**foreign, "what": "another role's clip" if others else "an unknown id"}}
        record["pilot"] = {**record.get("pilot", {}),
                           "served": {**(record.get("pilot") or {}).get("served", {}), "ai link": bool(clips.get("pilot"))}}
        h.record_assert({"format": "AI_INTERVIEWER", "formats": ["AI_INTERVIEWER"], "face": FIRST_FACE,
                         "mark": fake.MARK, "range": {"part": 206, "whole": 200, "foreign": 404}},
                        {"link": record["ai_link"], "range": record["range"]})
        assert made["format"] == "AI_INTERVIEWER" and response.status_code == 200, record["ai_link"]
        assert interview.get("formats") == ["AI_INTERVIEWER"], interview.get("formats")
        assert (player.get("face") or {}).get("code") == FIRST_FACE and player.get("mark") == fake.MARK, player
        assert all((c.get("url") or "").startswith(f"/v2/i/{made['token']}/interview/clips/")
                   for c in _all_clips(clips)), clips
        assert part["status"] == 206 and whole["status"] == 200 and foreign["status"] == 404, record["range"]
    j.tokens["interviewer:ai"] = made["token"]
    record["served_interview"] = interview
    _classifier_guard(j, wire, record, made, interview)
    if not record.get("short"):
        _dry_run_follow_up(j, wire, record, interview, made["token"])
        _dry_run_transcribe(j, wire, record, interview)
    if answer:
        _answer_ai_on_screen(j, wire, record, made, interview)
        _begun_on_screen(j, record, made.get("invitationId"), "the AI link's")


def _chip_ends_it(j, wire: _Wire, record: dict) -> None:
    """Spec 076 FR-5 (keel-cloud 145 FR-5, keel-web 127 FR-3, contract 43): a second AI-interviewer link, made on Sent
    (the name alone), answered on the stranger's own screen: the intro, *Test your mic*, *Start the interview*, the
    segment's chip (where served) and the gate held "yes", then on the story the chip *I can't recall one particular
    {occasion}* tapped -- which ends it: the windows closed, ONE `POST response` with the chip-only body (`recency: true`,
    `anchorChip: CANT_RECALL`, no story, `answers: []`, `format: AI_INTERVIEWER`, no follow-ups), no follow-up route
    call, no pilot ask and no pilot write, the thanks and the done screen, the microphone off. Then the people rows: a
    Yes on Prevalence and *Couldn't recall one particular {occasion}* on part 1's other lines, never on a solution or
    money line. Kept as `record["story_chip"]` (IM22, v12)."""
    from evals import corpus_scenario as cs                            # noqa: PLC0415 - corpus_scenario imports this
    made = _send_link(j, "AI_INTERVIEWER", CHIP_PERSON)
    interview = _json_of(_participant(j, "GET", made["token"], "/interview"))
    gate = interview.get("gate") or {}
    condition = gate.get("condition") or {}
    seen: dict = {}
    routes: list = []

    def keep(response) -> None:
        if response.request.method != "POST":
            return
        name = response.url.split("?")[0].rsplit("/", 1)[-1]
        if name in ("response", "pilot"):
            seen.setdefault(name, []).append({"status": response.status, "body": response.request.post_data_json})
        elif name == "follow-up":
            routes.append(response.status)
    stranger = j.browser.new_context()
    stranger.add_init_script(ivs.SPEECH_SEAM)
    stranger.add_init_script(ivs.FLOW_TIMELINE)
    walked: list[dict] = []
    try:
        page = stranger.new_page()
        page.on("response", keep)
        player = ivs.Player(page, j.recorder, patience=j.patience)
        with player.step("the stranger on a second AI link taps the story's chip, which ends the interview "
                         "(keel-web 127 FR-3)") as h:
            try:
                player.open(made["url"])
                player.mic_test("hello")
                player.start()
                walk = _Walk(player, interview, {"recency": True, "anchorChip": "CANT_RECALL", "answers": []})
                chip = None
                for _ in range(6):
                    player.wait_phase("listening", "held", "confirming", timeout_s=40)
                    player.wait_phase("listening", timeout_s=40)
                    sheet = player.sheet()
                    entry = {"question": sheet["question"], "chip": sheet.get("chip"), "chips": sheet.get("chips"),
                             "did": []}
                    walked.append(entry)
                    if condition and sheet["question"] == condition.get("question"):
                        walk.held(entry, "yes" if (condition.get("inCodes") or ["YES"])[0] == "YES" else "no")
                        continue
                    if sheet["question"] == gate.get("question"):
                        walk.held(entry, "yes")
                        continue
                    chip = sheet.get("chip")
                    player.tap_chip()
                    entry["did"].append("tap the story's chip")
                    break
                done = player.done(timeout_s=40)
                mic_off = player.mic_off()
                h.add_screenshot(player.screenshot("ai-chip-done"))
            except Exception:
                h.add_screenshot(player.screenshot("ai-chip-stuck"))
                h.record_wire({"stuck": True}, player.where_it_stood())
                raise
    finally:
        stranger.close()
    standings = j.get(j.project("/standings")) or {}
    person = vs.PersonInputs(person=CHIP_PERSON, link=vs.LINK_PRIMARY, recency=True, story=None,
                             anchor_chip="CANT_RECALL", picks=[], pilot_opt_in=False, anchoring=None)
    rows, read = cs.chip_people_faults(standings, [person], {CHIP_PERSON: interview})
    responses = seen.get("response") or []
    x = record["story_chip"] = {
        "walked": walked, "chip": chip, "want_chip": vs_screens_gate_chip(interview.get("occasion")),
        "responses": responses, "pilot_writes": len(seen.get("pilot") or []), "follow_up_calls": routes,
        "done": done, "mic_off": mic_off, "rows": read, "row_faults": rows}
    with j.recorder.step("interviewer (keel-cloud 145 FR-5, keel-web 127 FR-3): the story's chip ends the AI "
                         "interview -- one chip-only response, no follow-up, no pilot ask, the thanks and the "
                         "microphone off; the person a Yes on Prevalence and Couldn't recall one particular {occasion} "
                         "on part 1's other lines", party="participant", kind="assert") as h:
        ok, why = marks.chip_ended_it(x)
        h.record_assert({"ok": True}, {"ok": ok, **why})
        assert ok, why
    # spec 088 FR-2: a person who begins and ends at the story's chip has begun -- one row, as any other
    _begun_on_screen(j, record, made.get("invitationId"), "the chip link's")


def vs_screens_gate_chip(occasion: str | None) -> str:
    """keel-web `gateChipWord`: *I can't recall one particular {occasion}*."""
    from harness import vectors_screens                                 # noqa: PLC0415
    return vectors_screens.gate_chip_word(occasion)


def _on_the_try(answers: list[dict], link: dict, tried: dict) -> list[dict]:
    """A link's answers carried onto Try it yourself's own ids (the dry run's interview is the same questions under
    the founder's ids): each item by its dimension, each option by its label."""
    link_items = {i["itemId"]: i for part in link.get("parts") or [] for i in part.get("items") or []}
    try_items = {i.get("dimension"): i for part in tried.get("parts") or [] for i in part.get("items") or []}
    out = []
    for a in answers:
        item = link_items.get(a.get("itemId")) or {}
        mine = try_items.get(item.get("dimension")) or {}
        if not mine:
            continue
        by_label = {o["label"]: o["optionId"] for o in mine.get("options") or []}
        labels = {o["optionId"]: o["label"] for o in item.get("options") or []}
        moved = {**a, "itemId": mine.get("itemId")}
        if "optionIds" in a:
            moved["optionIds"] = [by_label[labels[o]] for o in a["optionIds"]]
        out.append(moved)
    return out


def _dry_run_follow_up(j, wire: _Wire, record: dict, interview: dict, token: str) -> None:
    """Spec 051 FR-6 (keel-cloud 103's founder twin, `POST /v2/projects/{projectId}/interviewer/follow-up`): Try it
    yourself's follow-up, on the wire -- the AI link's person's answers carried onto the dry run's own ids are asked the
    harness's rung with the harness's text, and the rung's clip on the founder's own clip route (206 to a Range); a
    person owed nothing is 204; nothing is stored (no invitation, response, pilot or ledger row). The dry run's screen
    is walked to its first question and End (spec 050), not to its follow-up (judgement call 7)."""
    # read again: the backfill (stand-in 5) stored the follow-up clips anew since the recording was first read
    _, tried = wire("GET", f"/interviewer/try/{_role_ids(j)[vs.LINK_PRIMARY]}")
    person, plan, _ = _ai_person(j, interview, token)
    owed = vs.follow_up_question(j.entry, person.picks, vs.LINK_PRIMARY, interview, token)
    then = vs.follow_up_question(j.entry, person.picks, vs.LINK_PRIMARY, interview, token, asked=(owed["dimension"],))
    clear = next(p for p in j.people if p.link == vs.LINK_PRIMARY and p.recency
                 and vs.follow_up_question(j.entry, p.picks, p.link, interview, token) is None)
    with j.recorder.step("interviewer (keel-cloud 103, 142 FR-1): Try it yourself's follow-up on the founder's twin "
                         f"route -- the harness's rung ({owed['dimension']}) and text with the rung's clip on the "
                         "founder's route; with that rung `asked`, the next one owed or 204; 204 for a person owed "
                         "nothing, nothing stored", party="founder", kind="assert") as h:
        before = _counts(j, wire, record)
        answers = _on_the_try(person.response(token)["answers"], interview, tried)
        asked, got = j.call("POST", j.project("/interviewer/follow-up"), {"answers": answers}, ok=(200,))
        # keel-cloud 142 FR-1 (FR-4: the dry run's twin takes `asked` the same way)
        next_status, next_got = j.call("POST", j.project("/interviewer/follow-up"),
                                       {"answers": answers, "asked": [owed["dimension"]]}, ok=(200, 204))
        none, nothing = j.call("POST", j.project("/interviewer/follow-up"),
                               {"answers": _on_the_try(clear.response(token)["answers"], interview, tried)},
                               ok=(204, 200))
        clip = (got or {}).get("clip") or {}
        fetched = wire.clip(clip.get("url") or "", "bytes=0-99") if clip.get("url") else {}
        after = _counts(j, wire, record)
        want_clip = ((((tried.get("interviewer") or {}).get("clips") or {}).get("followUp") or {})
                     .get(owed["dimension"]) or {}).get("clipId")
        out = {"owed": owed, "status": asked, "body": got, "clear": {"person": clear.person, "status": none},
               "clip": fetched, "want_clip": want_clip, "before": before, "after": after,
               "then": {"asked": [owed["dimension"]], "status": next_status, "body": next_got, "owed": then}}
        record["dry_run"] = {**record.get("dry_run", {}), "follow_up": out}
        h.record_assert({"status": 200, "dimension": owed["dimension"], "text": owed["text"], "clip": 206,
                         "then": {"status": 200 if then else 204, "dimension": (then or {}).get("dimension")},
                         "clear": 204, "before == after": True}, out)
        assert got.get("dimension") == owed["dimension"] and got.get("text") == owed["text"], got
        assert next_status == (200 if then else 204), (next_status, next_got, then)
        if then:
            assert next_got.get("dimension") == then["dimension"] and next_got.get("text") == then["text"], next_got
        assert clip.get("clipId") == want_clip and (clip.get("url") or "").startswith(
            f"/v2/projects/{j.project_id}/interviewer/clips/"), (clip, want_clip)
        assert fetched.get("status") == 206, fetched
        assert none == 204, (none, nothing)
        assert before == after, (before, after)


def _said_audio(words: str) -> str:
    """What the page's recorder hands back for `words` (keel-web 115's fake, `ivs.SPEECH_SEAM`): their UTF-8 bytes
    zero-padded to 20 KiB, base64 -- keel-cloud 136's `FakeTranscriber` trims the padding and hears the words."""
    import base64                                                             # noqa: PLC0415

    raw = words.encode("utf-8")
    return base64.b64encode(raw + b"\x00" * max(0, 20 * 1024 - len(raw))).decode("ascii")


def _dry_run_transcribe(j, wire: _Wire, record: dict, interview: dict) -> None:
    """Spec 075 FR-5 (keel-cloud 144 FR-1, contract 42) on the wire: `POST /v2/projects/{id}/interviewer/transcribe`
    on Try it yourself's own ids, as the link's `transcribe` is -- the dry run's gate id is the story (written down,
    the cap absent or 60), the follow-up twin's `itemId` the follow-up (120), any other served item the mic test; an id
    no role serves and a link's own gate id refused 422 ITEM_NOT_ON_FORM, `maxSeconds` 90 422 SHAPE_MISMATCH, all
    before the transcriber; nothing stored (no invitation, response, pilot or ledger row). The stack's fake transcriber
    serves the route as it serves the link's: it hears the words the recording carries.

    Spec 176 FR-1 (keel-cloud 292 FR-1, contract 103): the window is said, never guessed -- `window: story` on the
    story (the gate's id), `window: follow_up` on the twin's id; a plain recording (no window) is the mic test on the
    gate's id (`story_plain`: written down, nothing kept) and ITEM_NOT_ON_FORM on the twin's (it names no item,
    `follow_up_plain`); a word that is none of the three is 422 SHAPE_MISMATCH before the transcriber (`wrong_word`)."""
    _, tried = wire("GET", f"/interviewer/try/{_role_ids(j)[vs.LINK_PRIMARY]}")
    gate_id = (tried.get("gate") or {}).get("itemId")
    follow_id = ((((record.get("dry_run") or {}).get("follow_up") or {}).get("body")) or {}).get("itemId")
    item_id = next((i.get("itemId") for part in tried.get("parts") or [] for i in part.get("items") or []), None)
    link_gate = (interview.get("gate") or {}).get("itemId")
    language = j.entry.market["language"]
    story, line = DRY_RUN_STORY, "Mostly the chasing, every week."

    def post(item: str | None, words: str, seconds: int | None = None, window: str | None = None) -> dict:
        body = {"itemId": item, "audio": _said_audio(words), "mimeType": "audio/webm", "language": language}
        if seconds is not None:
            body["maxSeconds"] = seconds
        if window is not None:
            body["window"] = window                        # spec 176 FR-1 (keel-cloud 292): the window said
        status, got = j.call("POST", j.project("/interviewer/transcribe"), body, ok=(200, 409, 422))
        return {"itemId": item, "maxSeconds": seconds, "window": window, "status": status,
                **(got if isinstance(got, dict) else {})}

    with j.recorder.step("interviewer (keel-cloud 144 FR-1, contract 42): Try it yourself writes down through its own "
                         "transcribe route -- the story on the dry run's gate id, the follow-up on the twin's id (120), "
                         "an item as the mic test; an id no role serves and a link's gate 422 ITEM_NOT_ON_FORM, 90 s "
                         "422 SHAPE_MISMATCH; nothing stored", party="founder", kind="assert") as h:
        before = _counts(j, wire, record)
        out = {"story": post(gate_id, story, window=fake.WINDOW_STORY),
               "story_60": post(gate_id, story, 60, window=fake.WINDOW_STORY),
               "follow_up": post(follow_id, line, 120, window=fake.WINDOW_FOLLOW_UP), "item": post(item_id, "hello"),
               "unknown": post(str(uuid.uuid4()), story), "link_gate": post(link_gate, story),
               "over": post(gate_id, story, 90, window=fake.WINDOW_STORY),
               # spec 176 FR-1 (keel-cloud 292): the twin's id with no window names no item; a wrong word is refused
               "follow_up_plain": post(follow_id, line, 120), "wrong_word": post(gate_id, story, 120, window="mic_test"),
               "story_plain": post(gate_id, story)}
        after = _counts(j, wire, record)
        out.update({"before": before, "after": after, "ids": {"gate": gate_id, "follow_up": follow_id,
                                                               "item": item_id, "link_gate": link_gate}})
        record["dry_run"] = {**record.get("dry_run", {}), "transcribe": out}
        h.record_assert({"story": {"status": 200, "text": story}, "story_60": {"status": 200, "text": story},
                         "follow_up": {"status": 200, "text": line}, "item": {"status": 200, "text": "hello"},
                         "unknown": {"status": 422, "code": "ITEM_NOT_ON_FORM"},
                         "link_gate": {"status": 422, "code": "ITEM_NOT_ON_FORM"},
                         "over": {"status": 422, "code": "SHAPE_MISMATCH"},
                         "follow_up_plain": {"status": 422, "code": "ITEM_NOT_ON_FORM"},
                         "wrong_word": {"status": 422, "code": "SHAPE_MISMATCH"},
                         "story_plain": {"status": 200, "text": story}, "before == after": True}, out)
        assert gate_id and follow_id and item_id and link_gate and link_gate != gate_id, out["ids"]
        for key, words in (("story", story), ("story_60", story), ("follow_up", line), ("item", "hello"),
                           ("story_plain", story)):
            assert out[key]["status"] == 200 and _norm_words(out[key].get("text")) == _norm_words(words), (key, out[key])
        for key, code in (("unknown", "ITEM_NOT_ON_FORM"), ("link_gate", "ITEM_NOT_ON_FORM"),
                          ("over", "SHAPE_MISMATCH"), ("follow_up_plain", "ITEM_NOT_ON_FORM"),
                          ("wrong_word", "SHAPE_MISMATCH")):
            assert out[key]["status"] == 422 and out[key].get("code") == code, (key, out[key])
        assert before == after, (before, after)


def _classifier_guard(j, wire: _Wire, record: dict, made: dict, interview: dict) -> None:
    """Spec 048 FR-3: the spoken-answer cases (`harness/classifier_cases.py`; 170 since spec 049, keel-cloud 100's
    `readaloud` group among them, held to the same bar and counted on its own) carried onto this AI link's own items
    and sent to the stranger's `POST /v2/i/{token}/interview/classify` -- keel-cloud 099's FakeClassifier, which every
    eval founder gets and the stack runs for everyone (no key) -- before the link is answered: no confident wrong
    answer, the corrections asked come back right, nothing refused, and nothing stored (the link still unanswered)."""
    with j.recorder.step("classifier guard (spec 048 FR-3): the spoken-answer cases carried onto this AI link's items "
                         "and sent to POST /v2/i/{token}/interview/classify -- keel-cloud 099's FakeClassifier: no "
                         "confident wrong answer, every correction asked right, nothing refused, nothing stored",
                         party="participant", kind="assert") as h:
        served = guard.served_items(interview)

        def post(body: dict) -> tuple[int, dict]:
            response = _participant(j, "POST", made["token"], "/interview/classify", body)
            return response.status_code, _json_of(response)

        report = guard.run(post, served)
        _, register = wire("GET", "/invitations")
        row = next((r for r in register.get("invitations") or [] if r.get("invitationId") == made["invitationId"]),
                   {})
        record["classifier_guard"] = {**report.to_json(), "served": [s.shape for s in served],
                                      "link_after": row.get("status")}
        summary = report.summary()
        h.record_assert({"wrong": 0, "refused": 0, "corrections": "right where asked", "link": "not ANSWERED"},
                        {k: v for k, v in summary.items() if k not in ("wrong cases", "refused cases")}
                        | {"wrong cases": summary["wrong cases"], "refused cases": summary["refused cases"],
                           "link": row.get("status")})
        assert not report.refused, summary["refused cases"]
        assert not report.wrong, summary["wrong cases"]
        assert all(v == "right" for v in report.corrections.values()), report.corrections
        assert summary["asked"] >= len([c for c in guard.all_cases() if c.item == "gate"]), summary
        assert summary["groups"].get("readaloud", {}).get("asked"), summary["groups"]
        assert not summary["groups"]["readaloud"]["wrong"], summary["groups"]["readaloud"]
        assert row.get("status") != "ANSWERED", row


def _person_for_the_link(j):
    """The **last** corpus person keel-cloud reads (a gate yes with a story) -- composed, never generated (spec 043
    call 133's rule). The last, because the two answers this leg makes are read on arrival on Keel's door, which has no
    key on this stack, so they stay unread; the leg reads them on the founder's own door before it ends (call 152),
    and the scripted executor repeats its last INTERPRET entry once its readings are spent -- this person's own."""
    names = {p.person for p in vs.readable_people(j.entry)}
    return [p for p in j.people if p.person in names][-1]


#: Importance's control: keel-cloud 158's `pick_one_then_one` (contract 46). Spec 090 FR-2 (keel-web 135 H-8): `pick_two`
#: is never served on contract 47, so its path is retired here.
PICK_CONTROLS = ("pick_one_then_one",)
ORDINALS = ["first", "second", "third", "fourth", "fifth", "sixth"]
NUMBER_WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
#: A cost total said aloud is said in the served currency's word (keel-cloud's FakeClassifier reads these).
CURRENCY_WORDS = {"USD": "dollars", "GBP": "pounds", "EUR": "euros"}


def _closed(answer: dict) -> dict:
    """An answer's closed fields, order taken out -- what the person answered, not how."""
    a = {k: v for k, v in answer.items() if k not in ("heard", "how", "itemId")}
    if "optionIds" in a:
        a["optionIds"] = sorted(a["optionIds"])
    if a.get("costTotal") and a["costTotal"].get("value") is not None:
        a["costTotal"] = {**a["costTotal"], "value": round(float(a["costTotal"]["value"]), 4)}
    return a


def _shared_word(label: str, labels: list[str]) -> str | None:
    """One word of `label` that another label also carries (keel-cloud FakeClassifier's "one word in two labels" --
    "payroll" on the check's payroll item): said alone it is read unsure, never guessed."""
    for word in guard._sig(label):
        if sum(1 for other in labels if any(guard.same(word, w) for w in guard._sig(other))) >= 2:
            return word
    return None


def _status_or_on(player, question: str, *, timeout_s: float = 20) -> str | None:
    """After an answer: the held or the unsure status, or None when the sheet went on to another question first."""
    deadline = time.monotonic() + timeout_s * player.patience
    while time.monotonic() < deadline:
        status = player.status()
        if ivs.HELD in status or ivs.IS_THAT_RIGHT in status:
            return status
        if player.page.get_by_test_id("ai-done").count() or player.question() != question:
            return None
        time.sleep(0.05)
    raise AssertionError({"status never read": (ivs.HELD, ivs.IS_THAT_RIGHT), "it read": player.status(),
                          "phase": player.phase(), "question": question})


def _clearest(indexes: list[int], labels: list[str]) -> int:
    """Of `indexes`, the option whose words no other label holds and which holds no other label ("Yes" sits inside
    "Yes, if it was clearly worth it"): said whole, it is read with confidence. The first, when none is."""
    norm = [guard._norm(label) for label in labels]
    for i in indexes:
        if not any(j != i and (f" {norm[i]} " in f" {norm[j]} " or f" {norm[j]} " in f" {norm[i]} ")
                   for j in range(len(norm))):
            return i
    return indexes[0]


def _wait_next(player, question: str, *, timeout_s: float = 30) -> None:
    """The sheet on another question than `question` (or the end screen). Importance's second ask (*And one more?*,
    keel-cloud 158) is the same item still, never the next question: keel-web 135 writes it under the rows
    (`second-ask`) and leaves `.iv-q` the item's question (H-1), so the same question is the guard."""
    deadline = time.monotonic() + timeout_s * player.patience
    while time.monotonic() < deadline:
        if player.page.get_by_test_id("ai-done").count() or (player.question() and player.question() != question):
            return
        time.sleep(0.1)
    raise AssertionError({"the sheet stayed on": question, "status": player.status(), "phase": player.phase()})


def _presses_between(player, start: float, end: float) -> list[dict]:
    return [e for e in player.timeline() if e.get("kind") == "press" and start <= (e.get("t") or 0) <= end]


def _now(player) -> float:
    return float(player.page.evaluate("() => performance.now()"))


def _question_words(question: str) -> str:
    """The question read aloud as a recogniser writes it down (no punctuation): up to its question mark, its closing
    "or not" left off -- "Would an alert on mismatched deliveries have made your last delivery go better for you"
    (keel-cloud 173's frame, spec 113) --
    which on the relative-advantage ask holds an option's own words (keel-web 072 lit that row as they arrived)."""
    head = re.split(r"[?]", question or "", maxsplit=1)[0]
    words = re.findall(r"[\w'’]+", head)
    if words[-2:] and [w.lower() for w in words[-2:]] == ["or", "not"]:
        words = words[:-2]
    return " ".join(words)


def _back_spots(interview: dict, expected: dict, owes) -> list[str]:
    """Spec 154 (IM16): the questions the way back can be tried on, in the walk's order -- a one-of answered with one
    option that owes no follow-up, not the last item, with another option (within the ordinals) that owes none either
    (`_Walk`'s rule: the wrong first answer must not be asked a follow-up)."""
    answers = {a["itemId"]: a for a in expected.get("answers") or []}
    items = [i for part in interview.get("parts") or [] for i in part.get("items") or []]
    out = []
    for i in items[:-1]:
        a = answers.get(i.get("itemId")) or {}
        picked = a.get("optionIds") or []
        options = [o.get("optionId") for o in i.get("options") or []][:len(ORDINALS)]
        if i.get("control") in PICK_CONTROLS or len(picked) != 1 or a.get("chip") or len(options) < 2:
            continue
        if owes(i, picked[0]):
            continue
        if any(o != picked[0] and not owes(i, o) for o in options):
            out.append(i.get("itemId"))
    return out


def _read_aloud_item(interview: dict, expected: dict, avoid: frozenset = frozenset()) -> str | None:
    """Spec 049 judgement call 1: the question that carries the read-aloud step -- the "better" one (Relative
    advantage, `scale_four` since keel-cloud 159: *A lot better* and *A little better* share words) where the person picks
    one of its options, else the first one-of question whose labels share a word, else the first one-of question."""
    answers = {a["itemId"]: a for a in expected.get("answers") or []}
    items = [i for part in interview.get("parts") or [] for i in part.get("items") or []]

    def one_of(i: dict) -> bool:
        a = answers.get(i.get("itemId")) or {}
        return (i.get("control") not in PICK_CONTROLS + ("cost_total", "segmented_1_to_n",
                                         "segmented_0_to_7", "number_with_unit")
                and len(a.get("optionIds") or []) == 1 and not a.get("chip"))

    labels = lambda i: [o["label"] for o in i.get("options") or []]  # noqa: E731
    for rule in (lambda i: i.get("control") in ("scale_four", "benefit_with_advantages"),
                 lambda i: any(_shared_word(label, labels(i)) for label in labels(i)),
                 lambda i: True):
        for i in items:
            if one_of(i) and rule(i) and i.get("itemId") not in avoid:
                return i.get("itemId")
    return None


class _Walk:
    """What the stranger did on the stage, kept for the record: each sheet, the holds, the "Is that right?" turns,
    the way back, and how each item was answered (`how` the response must then carry)."""

    def __init__(self, player, interview: dict, expected: dict, *, story_by: str = "wait",
                 follow_up: dict | None = None, owes: Callable[[dict, str], bool] | None = None):
        self.player = player
        self.gate = interview.get("gate") or {}
        #: Spec 100 (keel-web 145 FR-1, keel-cloud 166): the screener the AI flow asks -- the gate's chip, or the link's own
        #: `Interview.condition` (no gate) on a step of its own before the idea. Spec 125 FR-2 (keel-web 160 T005): the
        #: decision-maker's AI link asks its screener too, after the opening (it asked none from keel-web 127 to 159).
        self.screener = vs_screens.screener_of(interview) or {}
        #: Spec 125 FR-2 (keel-web 160 FR-1, keel-cloud 194): the condition's clip (`clips.condition`), played on the
        #: condition step before its Yes / No; None on a lock from before 194, which asks it as text.
        self.condition_clip = (((interview.get("interviewer") or {}).get("clips") or {}).get("condition")
                               or {}).get("clipId")
        #: What the condition step drew and heard (`{step, clip, played, at}`), for the record.
        self.condition_seen: dict | None = None
        self.items = {i.get("question"): i for part in interview.get("parts") or [] for i in part.get("items") or []}
        # spec 118 FR-2 (keel-cloud 181, keel-web 155 T020): Ability to pay's item, where served `askedAfter`, shows the
        # pointed-back question of the person's own Price answer under the avatar -- that question is the item too
        for item in list(self.items.values()):
            for pointed in ((item.get("askedAfter") or {}).get("answers") or []):
                if pointed.get("question"):
                    self.items.setdefault(pointed["question"], item)
        #: Spec 118 FR-4c(b): Price's two steps as met -- `{itemId: {said, side, ask, then}}`.
        self.two_steps: dict[str, dict] = {}
        self.order = [i.get("itemId") for part in interview.get("parts") or [] for i in part.get("items") or []]
        self.by_id = {a["itemId"]: a for a in expected.get("answers") or []}
        self.expected = expected
        self.walked: list[dict] = []
        self.holds: list[dict] = []
        self.confirms: list[dict] = []
        self.back: dict | None = None
        self.veto: dict | None = None
        self.how: dict[str, str] = {}
        self.used = {"miss": False, "medium": False, "correction": False, "back": False, "veto": False,
                     "taps": False, "aloud": False}
        self._back_from: dict | None = None
        #: Spec 049: the read-aloud step (IM19), the pick-two by taps (IM20), the pilot's hold (IM14).
        self.aloud_item = _read_aloud_item(interview, expected)
        self.hear_out: dict | None = None
        self.taps: dict | None = None
        #: Spec 089 FR-3: each item's clips as served (`interviewer.items[itemId]`: `clip`, and Importance's `more`).
        self.item_clips = (interview.get("interviewer") or {}).get("items") or {}
        self.pilot_hold: dict | None = None
        #: Spec 050 FR-3 (keel-web 074 FR-2): the story ended by the pause (`wait`, S-005) or by its Save (`save`,
        #: S-006), and what it drew (IM22).
        self.story_by = story_by
        self.story_seen: dict | None = None
        #: Spec 051 FR-6 / FR-7: the follow-ups -- `{"by": "said" | "sound", "plan": [...], "lines": {rung: line}}`
        #: (spec 074: every window on the recorded path, keel-web 115; spec 075: up to two, each asked right after its
        #: item, keel-web 124) -- and what each drew (`follow_ups_met`, in the order met).
        self.follow_up_plan = follow_up or {}
        self.follow_up_seen: dict | None = None
        self.follow_ups_met: list[dict] = []
        #: Spec 075: whether an answer would be owed a follow-up (`owes(item, optionId)`): the way back's wrong first
        #: answer is never one, so the route asks nothing the person's own answers do not owe.
        self.owes = owes or (lambda _item, _option: False)
        # spec 154 (IM16): where the read-aloud question is the only one the way back can be tried on (01-countly's AI
        # reader on keel-cloud 34735d05: Relative advantage alone has an answer owing nothing beside another), the
        # read-aloud moves to the next question its own rule names, so both steps are walked
        if _back_spots(interview, expected, self.owes) == [self.aloud_item]:
            self.aloud_item = _read_aloud_item(interview, expected, frozenset({self.aloud_item})) or self.aloud_item
        #: The item answered last -- the one a follow-up asked on the spot hangs on (keel-web 124 FR-4: Back from it).
        self.last_item: dict | None = None
        #: Spec 074 FR-2 (keel-web 116 FR-2): *End* pressed before the pilot ask (S-005), and what followed.
        self.ended_before_pilot: dict | None = None
        clips = (interview.get("interviewer") or {}).get("clips") or {}
        self.didnt_catch = (clips.get("didntCatch") or {}).get("clipId")
        self.pilot_clip = (clips.get("pilot") or {}).get("clipId")

    # ---- one spoken answer, held
    def held(self, entry: dict, said: str, *, item: dict | None = None, meant: str | None = None,
             labels: list[str] | None = None, keep_turn: bool = True) -> dict | None:
        """`said`, read with confidence and held. Where the read comes back unsure instead (keel-web 072 asks "Is that
        right?" for one word two labels hold, as "Yes" is in "Yes, if it was clearly worth it"), the turn is
        answered -- "yes" when the lit pick is the one meant, else the one meant by its place -- and kept as an "Is that
        right?" turn."""
        p = self.player
        start = _now(p)
        made = p.recorder()["count"]
        p.wait_listening()
        question = p.question()
        p.say(said, True)
        now = _status_or_on(p, question)
        if now is None:
            # straight on, no hold: after a veto the same pick said again is taken as it stands (keel-web 072 call 5)
            entry["did"].append(f"said {said!r}, taken straight on")
            return None
        if ivs.IS_THAT_RIGHT in now and item is not None and meant is not None:
            turn = p.confirming()
            turn.update({"said": said, "meant": [meant], "item": item.get("dimension"), "unasked": True})
            p.wait_listening(newer_than=made)
            index = (labels or []).index(meant) if meant in (labels or []) else None
            answer_with = "yes" if turn["lit"] == [meant] or index is None else f"the {ORDINALS[index]} one"
            again = _now(p)
            p.say(answer_with, True)
            turn["answered"] = answer_with
            hold = _held_or_on(p, turn["question"])
            if hold is not None:
                hold.update({"said": answer_with, "presses": _presses_between(p, again, _now(p))})
                self.holds.append(hold)
            turn["held"] = _held_facts(hold)                # keel-web 074: the answer to it is held too
            _wait_next(p, turn["question"])
            turn.update({"went_on": True, "sent_item": item.get("itemId")})
            if keep_turn:                               # the Back move's first answer is changed later: not kept
                self.confirms.append(turn)
            entry["did"].append(f"said {said!r}: Is that right? -> {answer_with!r}")
            return None
        hold = p.hold()
        hold["said"] = said
        hold["presses"] = _presses_between(p, start, _now(p))
        self.holds.append(hold)
        entry["did"].append(f"said {said!r}, held")
        return hold

    def confirm(self, entry: dict, item: dict, said: str, answer_with: str | None, meant: str,
                labels: list[str]) -> bool:
        """`said`, meant to be read unsure: "Is that right?" -> `answer_with` said (None: the Yes chip tapped). The
        tier is the cloud's and the page's to decide, so a read that comes back sure instead is settled where it lands
        (held on the one meant, or "no" in the hold and the one meant by its place) and False is returned -- the move
        is tried again on a later question."""
        p = self.player
        made = p.recorder()["count"]
        p.wait_listening()
        question = p.question()
        p.say(said, True)
        now = _status_or_on(p, question)
        if now is None or ivs.HELD in now:
            self._settle_held(entry, question, said, meant, labels)
            return False
        turn = p.confirming(timeout_s=1)
        turn.update({"said": said, "meant": [meant], "item": item.get("dimension")})
        # the "Is that right?" clip plays, then the window opens again on the same question
        p.wait_listening(newer_than=made)
        if answer_with is None:
            p.yes(by="tap")
            turn["answered"] = "tap Yes, that's it"
        else:
            p.say(answer_with, True)
            turn["answered"] = answer_with
        # keel-web 074 holds a yes like a confident answer: the hold's presses are counted from after the answer
        start = _now(p)
        # agreed: straight on, no hold; named again: re-read, and held when it is sure
        hold = _held_or_on(p, turn["question"])
        if hold is not None:
            hold.update({"said": answer_with, "presses": _presses_between(p, start, _now(p))})
            self.holds.append(hold)
        turn["held after"] = hold is not None
        turn["held"] = _held_facts(hold)
        _wait_next(p, turn["question"])
        turn["went_on"] = True
        turn["sent_item"] = item.get("itemId")
        self.confirms.append(turn)
        entry["did"].append(f"said {said!r}: Is that right? -> {turn['answered']!r}")
        return True

    def _settle_held(self, entry: dict, question: str, said: str, meant: str, labels: list[str]) -> None:
        """A read that was sure where an unsure one was meant: held on the one meant, it runs out; held on another,
        "no" in the hold and the one meant by its place."""
        p = self.player
        if p.question() != question:
            entry["did"].append(f"said {said!r}, taken straight on")
            return
        lit = [o["label"] for o in p.sheet()["options"] if o["checked"]]
        if lit == [meant]:
            hold = p.hold()
            hold.update({"said": said, "presses": []})
            self.holds.append(hold)
            entry["did"].append(f"said {said!r}, held (sure)")
        else:
            p.veto()
            p.wait_listening()
            p.say(f"the {ORDINALS[labels.index(meant)]} one", True)
            _held_or_on(p, question)
            entry["did"].append(f"said {said!r}, held on {lit}: 'no', then its place")
        _wait_next(p, question)

    # ---- the walk
    def run(self) -> list[dict]:
        p = self.player
        for _ in range(60):
            p.wait_phase("listening", "held", "confirming", timeout_s=40)
            p.wait_phase("listening", timeout_s=40)
            stage, sheet = p.stage(), p.sheet()
            entry = {"where": stage["where"], "question": sheet["question"],
                     "options": [o["label"] for o in sheet["options"]], "mark": stage["mark"], "did": [],
                     "back": _words_of(p, "ai-back")}
            self.walked.append(entry)
            q = sheet["question"]
            if self._back_from and q == self._back_from["next"]:
                self.go_back(entry)
                continue
            if stage["where"] == ivs.LAST_QUESTION:
                self.pilot(entry)
                return self.walked
            if _step_of(p) == "followUp" or stage["where"] == ivs.FOLLOW_UP_KICKER:
                self.follow_up(entry)
                continue
            condition = self.screener
            if condition and q == condition.get("question"):
                # keel-cloud 120 (FR-2): the segment chip, asked before the gate question; the golden people are
                # inside the segment, so the answer is the first code the study lets in (YES / NO). Spec 100: the money
                # link's screener the same, before the idea's passages. Spec 125 FR-2 (keel-web 160): heard first --
                # the condition's clip played, then the window, then the Yes / No
                self.condition_seen = wait_condition_clip(p, self.condition_clip)
                entry["condition_clip"] = self.condition_seen
                self.held(entry, "yes" if (condition.get("inCodes") or ["YES"])[0] == "YES" else "no")
                continue
            if self.gate and q == self.gate.get("question"):
                self.held(entry, "yes" if self.expected.get("recency", True) is not False else "no")
                self.how[self.gate.get("itemId")] = SPOKEN_HOW
                continue
            after_gate = len(self.walked) > 1 and self.walked[-2]["question"] == self.gate.get("question")
            if self.gate and after_gate and q not in self.items:
                self.story(entry)
                continue
            item = self.items.get(q)
            assert item, {"an unknown question on the sheet": q, "served": sorted(self.items)}
            self.last_item = item
            self.answer(entry, item, sheet)
        raise AssertionError({"the interview never reached its pilot ask": self.walked[-3:]})

    def story(self, entry: dict) -> None:
        """The gate's story. keel-web 072: spoken -- never classified, the transcript is the answer. keel-web 074 FR-2
        (spec 050 FR-3): its window says *Take your time. Pause for a few seconds when you're done, or tap Save.*; *Save
        and next* (`ai-save`) is absent until a final is heard; then the story ends by the pause (`story_by` "wait":
        the gap runs, nothing pressed) or by Save (it is read at once) -- held either way, then on (IM22)."""
        p = self.player
        if self.expected.get("anchorChip"):
            # spec 117 FR-4 (keel-web 152 FR-1): the sheet draws both served chips, *I can't recall ...* first; any other
            # chip is tapped by its words (`fake.story_chip_word`: RATHER_NOT_SAY *I'd rather not say*)
            if self.expected["anchorChip"] == "CANT_RECALL":
                p.tap_chip()
            else:
                p.tap_chip_named(fake.story_chip_word(self.expected["anchorChip"], None))
            entry["did"].append("tap the story's chip")
            _wait_next(p, entry["question"])
            return
        story = self.expected.get("story") or ""
        if "RATHER_NOT_SAY" in (self.gate.get("chips") or []) and fake.story_chip_said(fake.STORY_RATHER_NOT_SAY,
                                                                                        story):
            # spec 117 FR-4 (keel-web 152 FR-1): a story that IS the refusal, said, is taken as the chip -- the interview
            # ends with no story and no items, which this person's expected body does not say. Stop by name: script it
            # as the chip (`rather_not_say`), never as a story (no corpus story is one today; a test holds it)
            raise AssertionError({"the scripted story is the refusal said aloud (keel-web 152 ends the interview on "
                                  "it): script the chip instead": story})
        p.wait_listening()
        try:
            status_before = p.wait_story_window(timeout_s=5)
        except AssertionError:
            status_before = p.status()
        save_before = p.save_state()
        reads0 = len(p.classified)
        said_at = _now(p)
        told = None
        if p.stop_drawn():
            # spec 174 FR-2 (keel-web 283 FR-2, FR-3): no Save and no done word on the record control -- the words, the
            # stop, then every follow-up the story's window served, each answered and stopped
            self.story_by = "stop"
            told = p.say_story(story, parts=1)
            save_after = p.save_state()
            pressed_at = _now(p) if (told.get("stopped") or {}).get("pressed") else None
        else:
            # spec 172 FR-2 (keel-web 274 FR-1): a pause never ends the story -- by the wait it is ended by the done
            # word said as its last words; by Save the words are said and Save pressed
            p.say(story if self.story_by == "save" else ss.with_done_word(story), True)
            waited = 0
            while waited < 3_000 * p.patience and not p.save_state()["shown"]:
                p.page.wait_for_timeout(50)
                waited += 50
            save_after = p.save_state()
            pressed_at = None
            if self.story_by == "save" and save_after["shown"]:
                pressed_at = _now(p)
                p.page.get_by_test_id("ai-save").click()
        hold = p.long_close(timeout_s=20)          # spec 172 FR-2: acknowledged, no hold on the story
        if told is not None and told.get("ack") and not hold.get("ack"):
            hold.update(status=told["ack"], ack=told["ack"], ack_kind=told.get("ack_kind"))
        _wait_next(p, entry["question"])
        events = p.timeline()
        held_at = next((e["t"] for e in events if e.get("kind") == "phase" and e.get("value") == "held"
                        and (e.get("t") or 0) >= said_at), None)
        self.story_seen = {
            "by": self.story_by, "question": entry["question"], "said": story, "status_before": status_before,
            "save_before": save_before, "save_after_final": save_after, "pressed": pressed_at is not None,
            "held": hold, "held_phase_seen": held_at is not None,
            "final_to_held_ms": round(held_at - said_at) if held_at is not None else None,
            "press_to_held_ms": round(held_at - pressed_at) if held_at is not None and pressed_at is not None else None,
            "presses": _presses_between(p, said_at, _now(p)), "classified": len(p.classified) - reads0,
            "next": p.question(),
            **({"stopped": told.get("stopped"), "follow_ups": told.get("follow_ups") or [],
                "served_follow_ups": p.served_follow_ups(self.gate.get("itemId"))} if told is not None else {})}
        entry["did"].append("said the story, then " + ("the stop" if self.story_by == "stop" else
                                                       "Save and next" if pressed_at is not None else "the done word"))

    def pilot(self, entry: dict) -> None:
        """The pilot ask -- *Last question*, never skipped: "yes" said, and (keel-web 073 FR-7) held like any confident
        answer -- the ring on Yes, *Finish* on the sheet -- and on by itself to the thanks: nothing pressed."""
        p = self.player
        start = _now(p)
        # spec 074 (keel-web 115): the pilot ask's window records like every other -- "yes" written down through
        # `transcribe` against the first question's item and read on the page (073 FR-7(b))
        _wait_recording_since(p, _played_at(p, self.pilot_clip))
        p.wait_listening()
        p.say("yes", True)
        hold = p.hold(timeout_s=30)
        done = p.done(timeout_s=20)
        hold.update({"said": "yes", "presses": _presses_between(p, start, _now(p)), "pilot": True,
                     "done": bool(done.get("text"))})
        self.holds.append(hold)
        self.pilot_hold = hold
        entry["did"].append("said yes: held, then the thanks with nothing pressed")

    # ---- spec 051 / 075: the follow-ups
    def follow_up(self, entry: dict) -> None:
        """Spec 051 FR-6 / FR-7 as spec 075 has it (keel-web 124, keel-cloud 142): an item's hold ended and the page
        asked the cloud's route with the answers so far and `asked`; a rung on that item plays the rung's FOLLOW_UP
        clip, the sheet says *One more thing* (keel-web 126 FR-5) and the cloud's filled text, and the window is the
        story's -- never classified (the end's, after the last item, says the same, only for a rung still owed). Every window is
        recorded and written down (`transcribe`, `maxSeconds` 120; spec 074, keel-web 115). The first follow-up met is
        walked through two windows by way of *Back* (124 FR-4: Back from a follow-up asked on the spot lands on its
        item; answered again, the follow-up is dropped and asked again):

        * **said** (S-005): the first follow-up's line said into its first window, which ends 4 s after the last sound;
          Back in its hold, the item tapped again, the line said into the second window and ended by *Save and next*,
          held, and on to the next item. The second follow-up (on the last item) is said into one window, ended by the
          pause -- and *End* pressed in its hold (keel-web 116 FR-2, spec 074): the pilot ask follows on the kept stream
          and its window records, nothing let go -- the response's `followUps` RECORDED with both lines, in the order
          asked;
        * **sound** (S-006): a sound in the first window, then quiet: it ends 4 s after the last sound and is written
          down as the stack's fake hears a recording of no words (`FAKE_TRANSCRIPT`); Back in its hold, the item tapped
          again, the second window left silent: it runs to the cap (shortened through the seam, judgement call 2) and
          the question is skipped -- not sent (124 FR-3), no didn't-catch, and the step after it next (the next item,
          or the pilot ask after the last)."""
        p = self.player
        plan = self.follow_up_plan
        by = plan.get("by") or "said"
        x = self.follow_up_seen = self.follow_up_seen or {"by": by, "windows": [], "follow_ups": []}
        sheet = p.sheet()
        asked = next((a for a in plan.get("plan") or [] if a.get("text") == sheet["question"]), {})
        rung = asked.get("dimension")
        line = (plan.get("lines") or {}).get(rung) or ""
        item = self.last_item or {}
        met = {"index": len(self.follow_ups_met), "rung": rung, "on": asked.get("on"), "item": item.get("dimension"),
               "item_question": item.get("question"), "line": line, "windows": []}
        self.follow_ups_met.append(met)
        x["follow_ups"].append(met)
        if met["index"] > 0:
            # the second follow-up: one window, the line said and ended by the pause -- and on the said walk, End in
            # its hold (keel-web 116 FR-2)
            one = self._follow_up_window(entry, "first", met)
            one.update(self._said_take(line, "quiet", end_in_hold=by == "said", step_after=True))
            met["windows"].append(one)
            x["windows"].append(one)
            entry["did"].append(f"follow-up 2 on {rung}: {one.get('ended')}" + (", then End" if by == "said" else ""))
            return
        options = {o["optionId"]: o["label"] for o in item.get("options") or []}
        answered = self.by_id.get(item.get("itemId")) or {}
        meant = [options[o] for o in answered.get("optionIds") or []]
        assert len(meant) == 1 and item.get("control") not in PICK_CONTROLS, \
            {"the follow-up's item is answered again by one tap": item.get("dimension"), "meant": meant}
        # the first window
        first = self._follow_up_window(entry, "first", met)
        if by == "sound":
            first.update(self._recorded_take(first))
        else:
            first.update(self._said_take(line, "quiet"))
        met["windows"].append(first)
        x["windows"].append(first)
        # Back in its hold: the item it hangs on again, tapped again -- and the follow-up asked once more
        p.page.get_by_test_id("ai-back").click()
        _wait_question(p, item.get("question"))
        met["back"] = x["back"] = {"to": p.question(), "lit": p.checked(), "step": _step_of(p),
                                   "item": item.get("dimension")}
        p.tap(meant[0])
        self.how[item["itemId"]] = "TAPPED"
        met["back"]["tapped"] = meant[0]
        deadline = time.monotonic() + 40 * p.patience
        while time.monotonic() < deadline and not (_step_of(p) == "followUp" and p.phase() == "listening"):
            p.page.wait_for_timeout(100)
        second = self._follow_up_window(entry, "second", met)
        if by == "sound":
            second.update(self._silent_window(second))
            # the step after a skip (IM24): the next item where the follow-up hung on one before the last
            second["want_next"] = "item" if self.order and item.get("itemId") != self.order[-1] else "pilot"
        else:
            second.update(self._said_take(line, "save", step_after=True))
        met["windows"].append(second)
        x["windows"].append(second)
        entry["did"].append(f"follow-up 1 on {rung}: {first.get('ended')}, Back and on, then {second.get('ended')}")

    def _follow_up_window(self, entry: dict, which: str, met: dict | None = None) -> dict:
        """What one follow-up window drew as it opened: the sheet's step and where, the kicker, the question, the
        status, *Skip this one*, *Save and next* (none before words), Back -- and the clip that played into it. Spec
        075: the follow-up it belongs to (`rung`, `on`: the item it was asked right after, None at the end)."""
        p = self.player
        p.wait_phase("listening", timeout_s=40)
        sheet = p.sheet()
        events = p.timeline()
        plays = [e for e in events if e.get("kind") == "play"]
        return {"which": which, "opened_at": _now(p), "step": _step_of(p), "where": p.stage()["where"],
                "rung": (met or {}).get("rung"), "on": (met or {}).get("on"), "follow_up": (met or {}).get("index"),
                "kicker": sheet["kicker"], "question": sheet["question"], "status": sheet["status"],
                "skip": _words_of(p, "ai-skip"), "save_before": p.save_state(), "back": _words_of(p, "ai-back"),
                "clip": plays[-1].get("clip") if plays else None, "classified_before": len(p.classified),
                "banner": sheet.get("banner")}

    def _said_take(self, line: str, by: str, *, end_in_hold: bool = False, step_after: bool = False) -> dict:
        """Spec 074 (keel-web 115): a follow-up window the line is said into, recorded -- ended by the pause ("quiet":
        nothing pressed, the recording stopped 4 s after the last sound, written down, held) or by *Save and next* at
        once ("save"). `end_in_hold` (keel-web 116 FR-2): *End* pressed in the hold that follows -- the answers go and
        the pilot ask follows on the kept stream: its window records (`__recordStarts` grows) and nothing is let go
        (`__micReleased` unmoved) until the thanks."""
        p = self.player
        p.wait_listening()
        said_at = _now(p)
        if p.stop_drawn():
            # spec 174 FR-3 (keel-web 283 FR-2, clarified 14:45 ET): the rung's follow-up is a free answer -- closed by
            # the stop after its words, never by the quiet or Save, then acknowledged (no hold)
            p.say(line, True, look=False, stop=False)
            stopped = p.press_stop(said=line)
            closed = p.long_close(timeout_s=20)
            sheet = p.sheet()
            out = {"path": "recorded", "ended": "stop", "said": line, "stopped": stopped, "pressed": stopped["pressed"],
                   "held_status": closed.get("ack"), "heard": sheet["heard"], "banner": sheet.get("banner"),
                   "presses": _presses_between(p, said_at, _now(p)), "classified": len(p.classified),
                   "went_on": closed.get("went_on")}
            if end_in_hold:
                out["after_end"] = self._end_in_hold()
                out["next"] = out["after_end"]["where"]
            elif by == "save" or step_after:
                out.update(_step_after(p, closed.get("question")))
            return out
        p.say(line, True, look=False)
        waited = 0
        while waited < 3_000 * p.patience and not p.save_state()["shown"]:
            p.page.wait_for_timeout(50)
            waited += 50
        save_after = p.save_state()
        pressed_at = None
        if by == "save" and save_after["shown"]:
            pressed_at = _now(p)
            p.page.get_by_test_id("ai-save").click()
        status = p.wait_status(ivs.HELD, timeout_s=20)
        held_at = next((e["t"] for e in p.timeline() if e.get("kind") == "phase" and e.get("value") == "held"
                        and (e.get("t") or 0) >= said_at), None)
        stamps = _record_stamps(p)
        stops = [t for t in stamps["stops"] if t >= said_at]
        sound_at = stamps.get("sound_at")
        sheet = p.sheet()
        out = {"path": "recorded", "ended": by, "said": line, "save_after_final": save_after,
               "pressed": pressed_at is not None, "held_status": status, "heard": sheet["heard"],
               "banner": sheet.get("banner"), "sound_at": sound_at, "stopped_at": stops[0] if stops else None,
               "quiet_to_stop_ms": round(stops[0] - sound_at) if stops and sound_at is not None else None,
               "final_to_held_ms": round(held_at - said_at) if held_at is not None else None,
               "press_to_held_ms": round(held_at - pressed_at) if held_at is not None and pressed_at else None,
               "presses": _presses_between(p, said_at, _now(p)), "classified": len(p.classified)}
        if end_in_hold:
            out["after_end"] = self._end_in_hold()
            out["next"] = out["after_end"]["where"]
        elif by == "save" or step_after:
            # spec 075: on from the follow-up to the step after it -- the next item (one asked on the spot), the end's
            # follow-up or the pilot ask
            question = sheet.get("question")
            hold = p.hold(timeout_s=20)
            out["went_on"] = hold.get("went_on")
            out.update(_step_after(p, question))
        return out

    def _end_in_hold(self) -> dict:
        """keel-web 116 FR-2 (spec 074 FR-2): *End* in the follow-up's hold -- the answers go, the pilot ask follows, its
        clip on the kept stream, and its window records: a recording begun after the press, the microphone's releases
        unmoved."""
        p = self.player
        before = p.recorder()
        pressed_at = _now(p)
        p.end()
        _wait_where(p, ivs.LAST_QUESTION)
        p.wait_phase("listening", timeout_s=40)
        now = p.wait_listening(newer_than=before["count"], timeout_s=20)
        self.ended_before_pilot = {"pressed_at": pressed_at, "starts_before": before["count"],
                                   "starts_after": now["count"], "released_before": before["released"],
                                   "released_after": now["released"], "listening": now["live"],
                                   "where": p.stage()["where"]}
        return self.ended_before_pilot

    def _recorded_take(self, opened: dict) -> dict:
        """The recorded path's window (spec 051 FR-7; spec 074: every window records since keel-web 115, so the
        recogniser's `not-allowed` that once opened it is gone): a sound for a moment, then quiet -- the recording stops
        4 s after the last sound and is written down (`transcribe`, `maxSeconds` 120); the transcript is held."""
        p = self.player
        box = ivs.SpeakBox(p.page)
        started = _wait_recording_since(p, _played_at(p, opened.get("clip")))
        p.wait_listening()
        sound_at = box.speak()
        box.quiet()
        if p.stop_drawn():
            # spec 174 FR-3 (keel-web 283 FR-2): no quiet closes a free window -- the stop after the sound
            stopped = p.press_stop()
            closed = p.long_close(timeout_s=30)
            sheet = p.sheet()
            return {"path": "recorded", "ended": "stop", "recording_started": started, "sound_at": sound_at,
                    "stopped": stopped, "held_status": closed.get("ack"), "heard": sheet["heard"],
                    "banner": sheet.get("banner"), "classified": len(p.classified),
                    "classified_before": opened.get("classified_before")}
        status = p.wait_status(ivs.HELD, timeout_s=30)
        stamps = _record_stamps(p)
        # the last tick the recorder heard the sound (the seam's `__soundAt`), not the walk's own clock
        quiet_at = stamps.get("sound_at") or sound_at
        stops = [t for t in stamps["stops"] if t >= quiet_at]
        sheet = p.sheet()
        return {"path": "recorded", "ended": "quiet", "recording_started": started, "sound_at": sound_at,
                "quiet_at": quiet_at, "stopped_at": stops[0] if stops else None,
                "quiet_to_stop_ms": round(stops[0] - quiet_at) if stops else None, "held_status": status,
                "heard": sheet["heard"], "banner": sheet.get("banner"), "classified": len(p.classified),
                "classified_before": opened.get("classified_before")}

    def _silent_window(self, opened: dict) -> dict:
        """The recorded path's silent window (spec 051 FR-7, IM24): nothing said; the recording runs to the cap
        (`followUpCapMs` through the seam) and the question is skipped -- no didn't-catch, the pilot ask next."""
        p = self.player
        started = _wait_recording_since(p, _played_at(p, opened.get("clip")))
        after = _step_after(p, opened.get("question"), timeout_s=ivs.FOLLOW_UP_SEAM_CAP_MS / 1000 + 30)
        stamps = _record_stamps(p)
        cancels = [t for t in stamps["cancels"] if t >= started]
        catches = [e for e in p.timeline() if e.get("kind") == "play" and e.get("clip") == self.didnt_catch
                   and (e.get("t") or 0) >= started]
        return {"path": "recorded", "ended": "cap", "recording_started": started,
                "cancelled_at": cancels[0] if cancels else None,
                "ran_ms": round(cancels[0] - started) if cancels else None, "cap_ms": ivs.FOLLOW_UP_SEAM_CAP_MS,
                "didnt_catch_played": len(catches), **after}

    def read_aloud(self, entry: dict, item: dict, meant: str, labels: list[str]) -> None:
        """Spec 049 FR-2: the way people answer -- the question's first words read aloud as a final, then within a
        second the option's own words as a final. keel-web 073 lights nothing in the quiet gap after the first and reads
        the two as one utterance -- since keel-web 115 one recording, so one `answer` carrying both. The read is then
        settled where it lands (held on the
        one meant; held on another -> "no" and its place; "Is that right?" -> "yes" or its place), so the response
        still carries the person's own answer."""
        p = self.player
        p.wait_listening()
        question = p.question()
        first = _question_words(question)
        reads0 = len(p.classified)
        start = _now(p)
        p.say(first, True)
        seen = p.hearing[-1] if p.hearing and p.hearing[-1]["said"] == first else None
        # spec 074 (keel-web 115): the same window goes on recording through the quiet after the first words -- the
        # answer said within it lands in the same recording (no recogniser restarts to wait for)
        in_gap = [c["body"] for c in p.classified[reads0:] if (c["body"] or {}).get("itemId") == item["itemId"]]
        between = _now(p) - start
        p.say(meant, True, look=False)
        now = _status_or_on(p, question)
        reads = [c["body"] for c in p.classified[reads0:] if (c["body"] or {}).get("itemId") == item["itemId"]]
        lit = p.checked()
        self.hear_out = {"question": question, "item": item["itemId"], "dimension": item.get("dimension"),
                         "first": first, "second": meant, "between_ms": round(between), "after_first": seen,
                         "reads_in_gap": len(in_gap), "reads": [r.get("heard") for r in reads],
                         "landed": now, "lit": lit, "meant": meant}
        if now is None:
            entry["did"].append(f"read aloud {first!r}, then said {meant!r}: taken straight on")
        elif ivs.IS_THAT_RIGHT in now:
            turn = p.confirming()
            turn.update({"said": f"{first} {meant}", "meant": [meant], "item": item.get("dimension"), "aloud": True})
            p.wait_listening()
            answer_with = "yes" if turn["lit"] == [meant] else f"the {ORDINALS[labels.index(meant)]} one"
            p.say(answer_with, True)
            turn["answered"] = answer_with
            hold = _held_or_on(p, turn["question"])
            if hold is not None:
                hold.update({"said": answer_with, "presses": []})
                self.holds.append(hold)
            turn["held"] = _held_facts(hold)
            _wait_next(p, turn["question"])
            turn.update({"went_on": True, "sent_item": item.get("itemId")})
            self.confirms.append(turn)
            self.hear_out["settled"] = f"Is that right? -> {answer_with}"
            entry["did"].append(f"read aloud {first!r}, then said {meant!r}: Is that right? -> {answer_with!r}")
        else:
            self._settle_held(entry, question, f"{first} {meant}", meant, labels)
            self.hear_out["settled"] = "held" if lit == [meant] else f"held on {lit}: 'no', then its place"
            entry["did"].append(f"read aloud {first!r}, then said {meant!r}")
            return
        _wait_next(p, question)

    def tap_one_then_one(self, entry: dict, item: dict, want: list[str], labels: list[str]) -> None:
        """Spec 089 FR-3 (keel-cloud 158 T010 / T013, keel-web 135 FR-2): Importance by taps, one pick then one more.
        The first tap marks the pick and the item stays -- the same question, nothing goes on by itself for 1.5 s, no
        ring -- while the second ask *And one more?* is put: its ITEM_MORE clip (the item's `more`, recorded at the
        lock) plays and the sheet says it. The second tap -- the other pick, or *Nothing else* where the person has one
        -- completes the item (where the page still draws *Save and next* for it, that is pressed and recorded); the
        next question, `how` TAPPED, the same two codes (or the one) sent."""
        p = self.player
        p.wait_listening()
        question = p.question()
        before = p.save_state()
        second_ask = (item.get("secondAsk") or {})
        one_more = second_ask.get("question") or vs.ONE_MORE
        nothing = (second_ask.get("escape") or {}).get("label") or vs.NOTHING_ELSE_LABEL
        more_clip = ((self.item_clips.get(item["itemId"]) or {}).get("more") or {}).get("clipId")
        tapped_at = _now(p)
        p.tap(want[0])
        p.page.wait_for_timeout(ivs.TAP_WAIT_MS)
        # spec 090 FR-2 (keel-web 135 H-2): at 1.5 s the item's `more` clip may still be playing (`speaking`); what the
        # tap left at that moment is kept apart, and `one` is read once the clip has played and the sheet listens
        at_wait = {**p.save_state(), "question_same": p.question() == question}
        deadline = time.monotonic() + 15 * p.patience
        while time.monotonic() < deadline and more_clip and _played_at(p, more_clip) < tapped_at:
            time.sleep(0.05)                    # the page waits for the clip as for any clip (keel-web 135 FR-2)
        while time.monotonic() < deadline and p.phase() != "listening":
            time.sleep(0.05)
        # keel-web 135 H-1: the second ask is written under the rows (`second-ask`), never in `.iv-q` or the status
        one = {**p.save_state(), "question_same": p.question() == question, "sheet": p.question(),
               "more_played": bool(more_clip) and _played_at(p, more_clip) >= tapped_at, "more_clip": more_clip,
               "second_ask": p.second_ask(), "more_said": p.second_ask() == one_more, "at_tap_wait": at_wait}
        second = want[1] if len(want) > 1 else None
        if second is not None:
            p.tap(second)
        else:
            p.tap_chip_named(nothing)
        two = {**p.save_state(), "pressed": p.chip_pressed()}
        pressed, start = False, None
        end = time.monotonic() + 3 * p.patience
        while time.monotonic() < end and p.question() == question \
                and not p.page.get_by_test_id("ai-done").count():
            if two.get("shown") and p.save_state().get("enabled"):
                start = _now(p)
                p.page.get_by_test_id("ai-save").click()
                pressed = True
                break
            time.sleep(0.05)
        start = start if start is not None else _now(p)
        _wait_next(p, question)
        after = [st for st in p.statuses() if (st.get("t") or 0) >= start and st.get("question") == question]
        self.taps = {"question": question, "item": item["itemId"], "want": want, "before": before, "one": one,
                     "two": {**two, "tapped": second or nothing}, "save_pressed": pressed,
                     "statuses_after": [st.get("status") for st in after], "next": p.question()}
        self.how[item["itemId"]] = "TAPPED"
        entry["did"].append(f"tapped {want[0]!r} (the item stayed, {one_more}), then "
                            f"{(second or nothing)!r}" + (", Save and next" if pressed else ""))

    def one_by_speech(self, entry: dict, item: dict, label: str) -> None:
        """Spec 090 FR-2 (keel-web 135 H-4): Importance by speech with one pick. One option named at the first ask is
        held and marked, and the item's second ask is put (its `more` clip, then listening on the same `.iv-q`, the
        line `second-ask` under the rows); *Nothing else* is tapped there -- the one pick sent with `chip:
        NOTHING_ELSE`, `how` TAPPED (keel-web's `takeSecond` keeps the first pick's words in `heard`)."""
        p = self.player
        second_ask = item.get("secondAsk") or {}
        nothing = (second_ask.get("escape") or {}).get("label") or vs.NOTHING_ELSE_LABEL
        self.held(entry, label)
        deadline = time.monotonic() + 30 * p.patience
        while time.monotonic() < deadline and not p.second_ask():
            if p.page.get_by_test_id("ai-done").count() or p.question() != entry["question"]:
                raise AssertionError({"no second ask after one pick said": entry["question"], "now": p.question()})
            time.sleep(0.05)
        p.wait_listening()
        p.tap_chip_named(nothing)
        entry["did"].append(f"said {label!r}, then tapped {nothing!r} at {p.second_ask() or vs.ONE_MORE!r}")
        self.how[item["itemId"]] = "TAPPED"
        _wait_next(p, entry["question"])

    def go_back(self, entry: dict) -> None:
        """FR-6: from the next question, *Back* -- the previous question reopens with the (wrong) answer said there lit;
        the person's own is tapped, and the interview goes forward again."""
        p = self.player
        back = self._back_from
        self._back_from = None
        went = p.back(by="tap")
        p.tap(back["meant"])
        _wait_next(p, back["question"])
        self.back = {"from": back["next"], "question": back["question"], "button": went["button"], "to": went["to"],
                     "lit_on_return": went["lit"], "said_first": back["said"], "changed_to": back["meant"],
                     "forward": p.question(), "item": back["itemId"]}
        self.how[back["itemId"]] = "TAPPED"
        entry["did"].append(f"Back to {back['question']!r}, tapped {back['meant']!r}, forward again")

    def answer(self, entry: dict, item: dict, sheet: dict) -> None:
        p = self.player
        ans = self.by_id.get(item["itemId"]) or {}
        options = {o["optionId"]: o["label"] for o in item.get("options") or []}
        control = item.get("control")
        labels_shown = [o["label"] for o in sheet["options"]]
        # spec 090 FR-2 (keel-web 135 H-3): Importance with picks is taken before the escape -- one pick with `chip:
        # NOTHING_ELSE` is the pick, then *Nothing else* at the second ask, never the first ask's *None of these*
        if control in PICK_CONTROLS and not self.used["taps"] and ans.get("optionIds"):
            # spec 089 FR-3 (keel-web 135 FR-2): the first Importance by taps -- one pick, *And one more?*, the second
            # (or *Nothing else*) completes it (IM20)
            self.used["taps"] = True
            self.tap_one_then_one(entry, item, [options[o] for o in ans["optionIds"]], labels_shown)
            return
        if control in PICK_CONTROLS and len(ans.get("optionIds") or []) == 1:
            # keel-web 135 H-4: one named is marked and the one more asked -- *Nothing else* there
            self.one_by_speech(entry, item, options[ans["optionIds"][0]])
            return
        if control in PICK_CONTROLS and ans.get("optionIds"):
            # keel-cloud 158 T014: the first ask reads a multi of two -- the person names both at once
            self.held(entry, " and ".join(options[o] for o in ans.get("optionIds") or []))
            self.how[item["itemId"]] = SPOKEN_HOW
            _wait_next(p, entry["question"])
            return
        if ans.get("chip"):
            p.tap_chip()
            entry["did"].append("tap the escape")
            self.how[item["itemId"]] = "TAPPED"
            _wait_next(p, entry["question"])
            return
        if ans.get("scale") is not None or ans.get("number") is not None:
            value = ans.get("scale") if ans.get("scale") is not None else ans.get("number")
            if not self.used["miss"]:
                p.wait_listening()
                p.say("31", True)                       # out of every range here: the didn't-catch clip
                # keel-web 073: read after the quiet gap -- wait for the miss itself, then the window opened again
                entry["missed"] = p.wait_missed()
                p.wait_listening(timeout_s=20)
                entry["did"].append("said 31 (a miss)")
                self.used["miss"] = True
            words = NUMBER_WORDS[int(value)] if str(value).isdigit() and int(value) < len(NUMBER_WORDS) else str(value)
            self.held(entry, f"about {words}")
            self.how[item["itemId"]] = SPOKEN_HOW
            _wait_next(p, entry["question"])
            return
        if ans.get("costTotal"):
            cost = ans["costTotal"]
            value = float(cost.get("value") or 0)
            currency = (item.get("costTotal") or {}).get("currency")
            word = "hours" if cost.get("mode") == "HOURS" else CURRENCY_WORDS.get(currency or "")
            if value.is_integer() and word:
                self.held(entry, f"{int(value)} {word}")
                self.how[item["itemId"]] = SPOKEN_HOW
            else:
                p.unit("HOURS" if cost.get("mode") == "HOURS" else "AMOUNT")
                p.fill_field(str(cost.get("value")))
                p.save()                                # typed words keep *Save and next*
                entry["did"].append(f"typed {cost.get('value')} into the field")
                entry["typed"] = {"itemId": item["itemId"], "value": str(cost.get("value"))}
                self.how[item["itemId"]] = "TYPED"
            _wait_next(p, entry["question"])
            return
        labels = [options[o] for o in ans.get("optionIds") or [] if o in options]
        if item.get("plan") and len(ans.get("optionIds") or []) == 2:
            # spec 118 FR-4c(b) (keel-cloud 185 FR-3 / T015, keel-web 156 T013-T015): up front, then the plan -- the
            # thing's ladder in its two steps, then the plan's the same way, read on the page (`data-ask` plan,
            # planUnder / planOver); the stored answer is the one-off's id, then the plan's
            plan = item["plan"]
            plan_labels = {o["optionId"]: o["label"] for o in plan.get("options") or []}
            self.how[item["itemId"]] = SPOKEN_HOW
            self.ladder(entry, item, labels[0], labels_shown, ("under", "over"), then_wait=False)
            p.wait_ask("plan")
            plan_item = {"itemId": f"{item['itemId']}#plan", "spoken": plan.get("spoken") or {},
                         "options": plan.get("options") or []}
            self.ladder(entry, plan_item, plan_labels[ans["optionIds"][1]], list(plan_labels.values()),
                        ("planUnder", "planOver"), then_wait=False)
            _wait_next(p, entry["question"])
            return
        assert len(labels) == 1, {"item": item["dimension"], "answer": ans}
        meant = labels[0]
        index = labels_shown.index(meant)
        others = [i for i in range(len(labels_shown)) if i != index and i < len(ORDINALS)]
        last_item = self.order and item["itemId"] == self.order[-1]
        # keel-web 072 call 7: Back lands on a step's main ask and asks its follow-ups again -- the way back and the
        # veto are tried on a plain one-of question; since keel-cloud 159 every one-of is (the scale has no advantages ask
        # after it, as `benefit_with_advantages` had)
        plain = True
        self.how[item["itemId"]] = SPOKEN_HOW
        if not self.used["aloud"] and self.aloud_item == item["itemId"]:
            # keel-web 073 / keel-cloud 100: the question's first words read aloud, then the answer (IM19)
            self.used["aloud"] = True
            self.read_aloud(entry, item, meant, labels_shown)
            return
        if not self.used["correction"] and len(labels_shown) >= 3 and index < len(ORDINALS) and others:
            # "the first one, wait, actually the third": the last correction wins, and a correction is read unsure
            # (keel-cloud 099 judgement call 8) -- "Is that right?" with the right one lit, then "yes"
            said = f"the {ORDINALS[others[0]]} one, wait, actually the {ORDINALS[index]}"
            self.used["correction"] = self.confirm(entry, item, said, "yes", meant, labels_shown)
            return
        by_label = {o["label"]: o["optionId"] for o in item.get("options") or []}
        # spec 075 (keel-web 124 FR-1): a wrong first answer that would be owed a follow-up would be asked one right
        # there -- the way back is tried with an answer that owes none
        safe = [i for i in others if not self.owes(item, by_label.get(labels_shown[i]))]
        if not self.used["back"] and safe and not last_item and plain and not self.owes(item, by_label.get(meant)):
            # answered with another option's own words, held; Back from the next question changes it by a tap
            self.used["back"] = True
            wrong = labels_shown[_clearest(safe, labels_shown)]
            self.held(entry, wrong, item=item, meant=wrong, labels=labels_shown, keep_turn=False)
            _wait_next(p, entry["question"])
            self._back_from = {"question": entry["question"], "next": p.question(), "meant": meant, "said": wrong,
                               "itemId": item["itemId"]}
            return
        shared = _shared_word(meant, labels_shown)
        if not self.used["medium"] and shared and index < len(ORDINALS):
            # one word two labels carry ("payroll"): "Is that right?" -> the person names theirs by its place
            self.used["medium"] = self.confirm(entry, item, shared, f"the {ORDINALS[index]} one", meant, labels_shown)
            return
        if not self.used["veto"] and plain:
            # a word of protest in the hold reopens the question; the option said again is held and goes on
            self.used["veto"] = True
            p.wait_listening()
            p.say(meant, True)
            if ivs.IS_THAT_RIGHT in p.wait_status(ivs.HELD, ivs.IS_THAT_RIGHT):
                # unsure, not held: no hold to protest in -- named by its place instead, and the veto tried later
                self.used["veto"] = False
                p.wait_listening()
                p.say(f"the {ORDINALS[index]} one", True)
                _held_or_on(p, entry["question"])
                _wait_next(p, entry["question"])
                entry["did"].append(f"said {meant!r}: unsure, then its place")
                return
            self.veto = p.veto()
            entry["did"].append(f"said {meant!r}, then 'no' in the hold")
            self.held(entry, meant, item=item, meant=meant, labels=labels_shown)
            _wait_next(p, entry["question"])
            return
        if self.price_in_two_steps(entry, item, meant, labels_shown):
            return
        self.held(entry, meant, item=item, meant=meant, labels=labels_shown)   # the option's own words
        _wait_next(p, entry["question"])

    def price_in_two_steps(self, entry: dict, item: dict, meant: str, labels: list[str]) -> bool:
        """Spec 118 FR-4c(b) (keel-cloud 185 FR-3, keel-web 156 FR-5): Price on the AI link as the voice asks it -- a band
        on a side is said as step one's phrase for that side (`vs.step_one`: *Under $800*, *$2,500 or more*), held as a
        side (its two rows lit, nothing stored), then the second step (`ai-sheet[data-ask=under|over]`, the side's line
        and its two rungs, the other four greyed) answered with the band itself. The middle band, *I wouldn't pay for
        this* and a ladder served in one step (a lock before 185) are answered at once: False, nothing done."""
        if vs.step_one(item, meant)[1] is None:
            return False
        self.ladder(entry, item, meant, labels, ("under", "over"))
        return True

    def ladder(self, entry: dict, item: dict, meant: str, labels: list[str], asks: tuple[str, str], *,
               then_wait: bool = True) -> None:
        """One ladder as the voice asks it (`price_in_two_steps`; the plan with `asks` planUnder / planOver): step one's
        side phrase held, the second step's ask awaited, the band said; or the label at once where step one is the
        answer."""
        p = self.player
        said, side = vs.step_one(item, meant)
        if side is None:
            self.held(entry, meant, item=None, meant=meant, labels=labels)
        else:
            self.held(entry, said, item=None, meant=said, labels=labels)
            ask = p.wait_ask(asks[0] if side == "under" else asks[1])
            sheet = p.sheet()
            self.two_steps[item["itemId"]] = {"said": said, "side": side, "ask": ask, "greyed": sheet.get("greyed"),
                                             "line": " ".join((p.second_ask() or "").split()) or None, "then": meant}
            entry["did"].append(f"said {said!r} (step one, the {side} side), then {meant!r} at the second step")
            self.held(entry, meant, item=None, meant=meant, labels=[o["label"] for o in sheet["options"]])
        if then_wait:
            _wait_next(p, entry["question"])


def _step_after(player, question: str | None, *, timeout_s: float = 30) -> dict:
    """Spec 075 (keel-web 124): the page on from a follow-up's window -- whatever the sheet asks next (the next item, the
    end's follow-up, the pilot ask): `next` the header's where-word, `next_step` the sheet's step, `next_question`."""
    deadline = time.monotonic() + timeout_s * player.patience
    while time.monotonic() < deadline:
        if player.question() != question and _step_of(player) is not None:
            break
        player.page.wait_for_timeout(100)
    return {"next": player.stage()["where"], "next_step": _step_of(player), "next_question": player.question()}


def _step_of(player) -> str | None:
    """keel-web 076: the sheet's step (`ai-sheet[data-step]`: gate | item | followUp | pilot)."""
    sheet = player.page.get_by_test_id("ai-sheet")
    return sheet.first.get_attribute("data-step") if sheet.count() else None


def _wait_question(player, question: str | None, *, timeout_s: float = 20) -> None:
    deadline = time.monotonic() + timeout_s * player.patience
    while time.monotonic() < deadline and player.question() != question:
        time.sleep(0.05)
    assert player.question() == question, {"Back landed on": player.question(), "want": question}


def _wait_where(player, where: str, *, timeout_s: float = 30) -> None:
    deadline = time.monotonic() + timeout_s * player.patience
    while time.monotonic() < deadline and player.stage()["where"] != where:
        time.sleep(0.1)
    assert player.stage()["where"] == where, {"the stage never reached": where, "it reads": player.stage()}


def _record_stamps(player) -> dict:
    """The seam recorder's stamps (`harness/interviewer_screens.SPEECH_SEAM`, spec 074): starts, stops, cancels, the
    last tick it heard a sound, and the microphone's releases."""
    return player.page.evaluate("""() => ({ starts: (window.__recordStarts || []).slice(),
        stops: (window.__recordStops || []).slice(), cancels: (window.__recordCancels || []).slice(),
        sound_at: window.__soundAt === undefined ? null : window.__soundAt,
        released: (window.__micReleasedAt || []).slice() })""")


def wait_condition_clip(player, clip_id: str | None, *, timeout_s: float = 20) -> dict:
    """Spec 125 FR-2 (keel-web 160 FR-1, T004): on a lock since keel-cloud 194 the sheet's condition step
    (`[data-testid=ai-sheet][data-step=condition]`, or the gate's step asking its chip) plays `clips.condition` and opens
    the window when it ends -- wait for that play (the timeline's `play` of the clip, the stage's `data-clip`) and the
    window after it, as for the problem clip. With no clip served (a lock from before 194) nothing is waited for: the
    page asks the condition as text and opens the window at once."""
    seen = {"step": _step_of(player), "clip": clip_id, "played": False, "at": None}
    if not clip_id:
        return seen
    deadline = time.monotonic() + timeout_s * player.patience
    while time.monotonic() < deadline and not _played_at(player, clip_id):
        time.sleep(0.05)
    played = _played_at(player, clip_id)
    seen.update(played=bool(played), at=played or None)
    assert played, {"the condition's clip never played": clip_id, "step": seen["step"],
                    "stage": player.stage().get("clip")}
    _wait_recording_since(player, played, timeout_s=timeout_s)
    return seen


def ai_question_count(interview: dict) -> int:
    """Spec 125 FR-2 (keel-web 160 FR-2, `questionCount`): what the AI intro and the counter count -- one for the
    condition where the link asks one (`fake.condition_of`), one for the gate, and every item. *Question 1 of N* is the
    condition where there is one (the gate is 2)."""
    items = sum(len(part.get("items") or []) for part in interview.get("parts") or [])
    return (1 if fake.condition_of(interview) else 0) + (1 if interview.get("gate") else 0) + items


def _played_at(player, clip_id: str | None) -> float:
    """When `clip_id` last began to play on the stage (the timeline's `play`), or 0."""
    plays = [e.get("t") or 0 for e in player.timeline() if e.get("kind") == "play" and clip_id
             and e.get("clip") == clip_id]
    return plays[-1] if plays else 0.0


def _wait_recording_since(player, since: float, *, timeout_s: float = 20) -> float:
    """The first recording begun at or after `since` (a clip's play): when."""
    deadline = time.monotonic() + timeout_s * player.patience
    while time.monotonic() < deadline:
        starts = [t for t in _record_stamps(player)["starts"] if t >= since]
        if starts:
            return starts[0]
        time.sleep(0.05)
    raise AssertionError({"no recording began after": since, "stamps": _record_stamps(player),
                          "status": player.status()})


def _held_or_on(player, question: str, *, timeout_s: float = 20) -> dict | None:
    """After an answer to "Is that right?": the question went on at once (agreed -- None), or the read was held."""
    deadline = time.monotonic() + timeout_s * player.patience
    while time.monotonic() < deadline:
        if player.page.get_by_test_id("ai-done").count() or player.question() != question:
            return None
        if ivs.HELD in player.status():
            return player.hold()
        time.sleep(0.1)
    raise AssertionError({"after Is that right? the sheet stayed": question, "status": player.status()})


def _held_facts(hold: dict | None) -> dict | None:
    """Spec 050 FR-4 (keel-web 074 FR-3): what the hold after an answer to *Is that right?* drew -- `data-phase` held,
    the ring, the lit row's `data-unsure` ("false" once agreed), the status."""
    if hold is None:
        return None
    return {k: hold.get(k) for k in ("phase", "ring", "unsure", "status", "lit", "went_on")}


def _words_of(player, testid: str) -> str | None:
    loc = player.page.get_by_test_id(testid)
    return " ".join((loc.first.text_content() or "").split()) if loc.count() else None


def _slot_clips(clips: dict) -> dict[str, dict]:
    """A player's one-clip slots (`opening`, `pilot`, ...) -- not `followUp`, which since keel-cloud 103 is a map of
    one clip per rung."""
    return {slot: c for slot, c in (clips or {}).items() if c and slot != "followUp"}


def _all_clips(clips: dict) -> list[dict]:
    """Every clip a player's `clips` carries: the slots and each rung's follow-up."""
    return list(_slot_clips(clips).values()) + list(((clips or {}).get("followUp") or {}).values())


def _clip_kinds(interview: dict) -> dict[str, str]:
    """A served interview's clip ids by what they say: the slots' names upper-cased (`opening` -> OPENING), an item's
    clip ITEM, its follow-up ITEM_MORE."""
    player = interview.get("interviewer") or {}
    kinds = {c.get("clipId"): re.sub(r"(?<!^)(?=[A-Z])", "_", slot).upper()
             for slot, c in _slot_clips(player.get("clips") or {}).items()}
    for clip in ((player.get("clips") or {}).get("followUp") or {}).values():
        kinds[clip.get("clipId")] = "FOLLOW_UP"                     # spec 051: one a rung, keyed by dimension
    for item in (player.get("items") or {}).values():
        if item.get("clip"):
            kinds[item["clip"].get("clipId")] = "ITEM"
        if item.get("more"):
            kinds[item["more"].get("clipId")] = "ITEM_MORE"
    return kinds


def _beats_seen(interview: dict, beats: list[dict], starts: dict) -> dict:
    """Spec 050 FR-2 (keel-web 075 FR-1), IM21's record: every beat the stage took, after which clip, how long, what it
    drew, and how many recordings were begun inside it (spec 074: the page's one ear since keel-web 115 -- the
    recogniser's starts are gone); and the passages it is owed after (the served PROBLEM and SOLUTION clips, in the
    spoken order)."""
    kinds = _clip_kinds(interview)
    clips = (interview.get("interviewer") or {}).get("clips") or {}
    out = []
    for b in beats:
        t0, t1 = b.get("t0"), b.get("t1")
        # inside the beat: its `beatMs` from the first tick. The beat is over when its timer fires; a step with no clip
        # after it (keel-web 096: the gate's segment question) opens its window on that very tick, a millisecond before
        # the page's phase attribute flips (measured 2026-10-23: a start at 2006 ms of a 2007 ms beat), so a start at or
        # past `beatMs` is after the beat, not in it
        end = None if t0 is None else t0 + float(ivs.BEAT_MS) if t1 is None else min(t1, t0 + float(ivs.BEAT_MS))
        inside = (lambda ts: sum(1 for t in ts or [] if t0 is not None and t >= t0 and t < end))
        at = (lambda ts: [round(t - t0) for t in ts or [] if t0 is not None and t >= t0 and t < end])
        out.append({**b, "after_kind": kinds.get(b.get("after")),
                    "ms": round(t1 - t0) if t0 is not None and t1 is not None else None,
                    "recordings_in": inside(starts.get("record")), "recordings_at_ms": at(starts.get("record"))})
    return {"beats": out, "expected": [k.upper() for k in ("problem", "solution") if clips.get(k)],
            "beat_ms": ivs.BEAT_MS}


def _norm_words(text: str | None) -> str:
    return " ".join(re.findall(r"[a-z0-9']+", (text or "").replace("’", "'").lower()))


def _mic_off_after_thanks(j, interview: dict, mic_off: dict, starts: dict, events: list[dict], whose: str) -> None:
    """Spec 050 FR-7 (keel-web 075 FR-4), a plain assertion once a link: after the thanks the done screen says
    *Microphone off* (`ai-mic-off`, `role=status`), the seam's recorder no longer runs, and no recording was begun after
    the thanks clip began. Spec 074 FR-2 (keel-web 116 FR-1): the microphone is let go when the thank-you **ends** --
    no release stamped while it plays (under the dev build's StrictMode one is stamped at load, keel-web 116 D-03, so
    the count is read for not moving, never for 0), at least one at or after its end -- and the fact is read once the
    done screen shows it."""
    thanks = (((interview.get("interviewer") or {}).get("clips") or {}).get("thanks") or {}).get("clipId")
    played = [e.get("t") for e in events if e.get("kind") == "play" and thanks and e.get("clip") == thanks]
    since = played[-1] if played else None
    ended = next((e.get("t") for e in events if e.get("kind") == "ended" and thanks and e.get("clip") == thanks
                  and since is not None and (e.get("t") or 0) >= since), None)
    after = [t for t in starts.get("record") or [] if since is not None and t > since]
    released = starts.get("released") or []
    while_it_played = [t for t in released if since is not None and since <= t < (ended if ended is not None else 1e18)]
    after_it_ended = [t for t in released if ended is not None and t >= ended]
    with j.recorder.step(f"interviewer (keel-web 075 FR-4, 116 FR-1): after {whose} thanks the done screen says "
                         "Microphone off and nothing records any more; the microphone was let go when the thank-you "
                         "ended, not before", party="participant", kind="assert") as h:
        h.record_assert({"ai-mic-off": ivs.MIC_OFF, "role": "status", "listening": False,
                         "recordings begun after the thanks": 0, "released while the thanks played": 0,
                         "released after it ended": ">= 1"},
                        {**mic_off, "thanks played at": since, "thanks ended at": ended,
                         "recordings begun after the thanks": len(after),
                         "released while the thanks played": [round(t) for t in while_it_played],
                         "released after it ended": [round(t) for t in after_it_ended]})
        assert mic_off["shown"] and mic_off["text"] == ivs.MIC_OFF and mic_off["role"] == "status", mic_off
        assert mic_off["listening"] is False, mic_off
        assert since is not None and not after, {"thanks": since, "begun after": after}
        assert ended is not None and not while_it_played and after_it_ended, \
            {"thanks": since, "ended": ended, "released": released}


def _pilot_after_end(j, ended: dict, starts: dict) -> None:
    """Spec 074 FR-2 (keel-web 116 FR-2): *End* with the pilot ask to come keeps the stream -- the pilot clip plays and
    its window **records** (a recording begun after the press), and nothing is let go until the thanks."""
    released = [t for t in starts.get("released") or [] if t >= (ended.get("pressed_at") or 0)]
    with j.recorder.step("interviewer (keel-web 116 FR-2): End before the pilot ask -- the pilot ask follows on the kept "
                         "stream and its window records; nothing is let go before the thanks", party="participant",
                         kind="assert") as h:
        h.record_assert({"where": ivs.LAST_QUESTION, "recording begun after End": True, "released at the pilot": "unmoved",
                         "listening": True}, ended)
        assert ended.get("where") == ivs.LAST_QUESTION, ended
        assert ended.get("starts_after", 0) > ended.get("starts_before", 0) and ended.get("listening") is True, ended
        assert ended.get("released_after") == ended.get("released_before"), ended
        assert released, {"no release after End at all": starts.get("released")}


def _answer_ai_on_screen(j, wire: _Wire, record: dict, made: dict, interview: dict) -> None:
    """keel-web 069 FR-008 and 072's answer path on the stranger's own page, through the speech seam (`vite --mode
    test`) with the classifier left real (the stack's FakeClassifier): the intro, *Test your mic* (a sound -> *Your mic
    works.*, spec 170), **Begin**, then every question as `_Walk` answers it -- no *That's my answer* anywhere, a
    confident read held and gone on by itself, "Is that right?" for a correction and for one word two labels carry,
    Back once, a word of protest once -- the pilot ask "yes" and *Finish*; then the one `POST response` keel-web sends:
    `format` AI_INTERVIEWER, `how` and `heard` on every answer as it was given, exactly the person's own answers (the
    changed one included), and the pilot's Yes counted."""
    person, plan, lines = _ai_person(j, interview, made["token"], want=2 if record.get("short") else 1)
    items = {i.get("dimension"): i for part in interview.get("parts") or [] for i in part.get("items") or []}
    recall = ((items.get("commercial.existing_sacrifice") or {}).get("costTotal") or {}).get("recallPeriod")
    expected = person.response(made["token"], recall)
    pilot_before = (j.get(j.project("/standings")) or {}).get("pilot") or {}
    stranger = j.browser.new_context()
    stranger.add_init_script(ivs.SPEECH_SEAM)
    # spec 074 (keel-web 115): both follow-ups are recorded -- the line said on the short form, a sound on the full leg
    by = "said" if record.get("short") else "sound"
    if by == "sound":
        # spec 051 judgement call 2: the follow-up's silent window shortened through the seam
        stranger.add_init_script(ivs.follow_up_cap_seam(ivs.FOLLOW_UP_SEAM_CAP_MS))
    stranger.add_init_script(ivs.FLOW_TIMELINE)
    seen: dict = {}
    replies: list = []

    def keep(response) -> None:
        if response.request.method == "POST" and response.url.endswith(("/interview/response", "/interview/pilot",
                                                                        "/interview/classify", "/interview/answer")):
            seen.setdefault(response.url.rsplit("/", 1)[-1], []).append(
                {"status": response.status, "body": response.request.post_data_json})
        if response.request.method == "POST" and response.url.endswith(("/interview/follow-up",
                                                                        "/interview/transcribe")):
            replies.append(response)                     # read once the walk is over (never inside the handler)
    try:
        page = stranger.new_page()
        page.on("response", keep)
        player = ivs.Player(page, j.recorder, patience=j.patience)
        with player.step("the stranger answers the AI interviewer: the intro, Test your mic, Start the interview, every "
                         "question by voice (held, Is that right?, Back once, one read aloud first), a pick-two by taps "
                         "and Save, the pilot ask held and on by itself") as h:
            try:
                intro = player.open(made["url"])
                mic = player.mic_test("hello")
                h.add_screenshot(player.screenshot("ai-mic-tested"))
                player.start()
                # spec 073 FR-5 (keel-web 113 FR-3): the crop's own classes, recorded -- the frames are keel-web's
                record["ai_band"] = player.band()
                walk = _Walk(player, interview, expected, story_by="wait" if record.get("short") else "save",
                             follow_up={"by": by, "plan": plan, "lines": lines},
                             owes=_owes(j, interview, made["token"]))
                walked = walk.run()
                done = player.done()
                asked = _replies(replies)
                mic_off = player.mic_off()
                h.add_screenshot(player.screenshot("ai-mic-off"))
                beats, starts = player.beats(), player.starts()
                events, statuses = player.timeline(), player.statuses()
                heard_lines = player.heard_lines()              # spec 099: the heard line's states, every window
                saw = player.saw_thats_my_answer()
                record["ai_flow"] = j.feedback["ai_flow"] = {
                    "events": events, "next_presses": sum(1 for e in events if e.get("kind") == "next"
                                                          and e.get("value") != ivs.FINISH),
                    "finish_presses": sum(1 for e in events if e.get("kind") == "next" and e.get("value") == ivs.FINISH)}
            except Exception:
                h.add_screenshot(player.screenshot("ai-stuck"))
                h.record_wire({"stuck": True}, player.where_it_stood())
                raise
            h.add_screenshot(player.screenshot("ai-done"))
    finally:
        stranger.close()
    record["mic_test"] = {**mic, "intro": intro}
    _consent_on_the_intro(j, interview, intro, "the AI link's")
    fu_clips = ((interview.get("interviewer") or {}).get("clips") or {}).get("followUp") or {}
    # keel-cloud 118: a conditional yes owes the rung's #also stem, whose clip the served map (keyed by dimension alone)
    # does not list -- it is read off the stored recording by its item id (finding F-15)
    stored = {c.get("itemId"): c.get("clipId") or c.get("id")
              for c in ((record.get("recording") or {}).get("clips") or []) if isinstance(c, dict)}
    want_clips = {a["dimension"]: (fu_clips.get(a["dimension"] + ("#also" if a.get("also") else "")) or {}).get("clipId")
                  or stored.get(a["dimension"] + ("#also" if a.get("also") else ""))
                  or (fu_clips.get(a["dimension"]) or {}).get("clipId") for a in plan}
    record["follow_up_ai"] = {"plan": plan, "lines": lines, "by": by, "asked": asked, "walk": walk.follow_up_seen,
                              "clips": fu_clips, "want_clips": want_clips, "followUps": interview.get("followUps"),
                              "order": [i.get("dimension") for part in interview.get("parts") or []
                                        for i in part.get("items") or []],
                              # spec 051's one-follow-up keys, for the record's readers: the first asked
                              "owed": plan[0], "line": lines.get(plan[0]["dimension"]),
                              "want_clip": want_clips.get(plan[0]["dimension"])}
    record["beat"] = _beats_seen(interview, beats, starts)
    if walk.story_seen:
        record["story"] = walk.story_seen
    _mic_off_after_thanks(j, interview, mic_off, starts, events, "the AI link's")
    if walk.ended_before_pilot is not None:
        _pilot_after_end(j, walk.ended_before_pilot, starts)
    record["hold"] = {"holds": walk.holds, "veto": walk.veto, "statuses": statuses, "saw_thats_my_answer": saw,
                      "pilot": walk.pilot_hold, "finish_presses": record["ai_flow"]["finish_presses"]
                      + sum(1 for e in events if e.get("kind") == "press" and e.get("testid") == "ai-finish")}
    with j.recorder.step("interviewer (FR-008 / FR-H; keel-web 072): keel-web sent ONE response -- `format` "
                         "AI_INTERVIEWER, `how` and `heard` on every answer as it was given, exactly the person's own "
                         "answers (the one changed through Back included) -- every spoken closed answer recorded and "
                         "read by `interview/answer` (keel-web 115), That's my answer never drawn, and after the pilot "
                         "ask (*Last question*, never "
                         "skipped) one pilot write, counted in the overview's pilot", party="participant",
                         kind="assert") as h:
        responses, pilots = seen.get("response") or [], seen.get("pilot") or []
        # spec 074 (keel-web 115): every spoken closed answer is recorded and read by `interview/answer`; the page sends
        # no `classify` any more (held below)
        classified = seen.get("answer") or []
        stray_classify = seen.get("classify") or []
        body = (responses[0] if responses else {}).get("body") or {}
        _, register = wire("GET", "/invitations")
        row = next((r for r in register.get("invitations") or [] if r.get("invitationId") == made["invitationId"]),
                   {})
        pilot_after = (j.get(j.project("/standings")) or {}).get("pilot") or {}
        sent = {a["itemId"]: _closed(a) for a in body.get("answers") or []}
        want = {a["itemId"]: _closed(a) for a in expected.get("answers") or []}
        top = {k: body.get(k) for k in ("recency", "story", "anchorChip") if k in expected}
        by_item = {a.get("itemId"): a for a in body.get("answers") or []}
        hows = {k: (by_item.get(k) or {}).get("how") for k in walk.how if k in by_item}
        typed = [{"itemId": w["typed"]["itemId"], "typed": w["typed"]["value"],
                  "how": (by_item.get(w["typed"]["itemId"]) or {}).get("how"),
                  "heard": (by_item.get(w["typed"]["itemId"]) or {}).get("heard")} for w in walked if w.get("typed")]
        if typed:
            # Spec 046 FM6 (keel-web 070, DRIFT #89 closed): a value typed into the field carries `heard`.
            record["typed_fields"] = j.feedback["typed_fields"] = typed
        for turn in walk.confirms:
            a = by_item.get(turn["sent_item"]) or {}
            options = {o["optionId"]: o["label"] for o in (next((i for i in items.values()
                                                                  if i.get("itemId") == turn["sent_item"]), {})
                                                            .get("options") or [])}
            turn["sent"] = [options.get(o) for o in a.get("optionIds") or []]
        if walk.back:
            a = by_item.get(walk.back["item"]) or {}
            options = {o["optionId"]: o["label"] for o in (next((i for i in items.values()
                                                                  if i.get("itemId") == walk.back["item"]), {})
                                                            .get("options") or [])}
            record["back"] = {**walk.back, "sent": [options.get(o) for o in a.get("optionIds") or []],
                              "sent_how": a.get("how")}
        record["confirm"] = {"turns": walk.confirms}

        def sent_labels(item_id: str) -> list[str | None]:
            a = by_item.get(item_id) or {}
            options = {o["optionId"]: o["label"] for o in (next((i for i in items.values()
                                                                  if i.get("itemId") == item_id), {})
                                                            .get("options") or [])}
            return [options.get(o) for o in a.get("optionIds") or []]

        # spec 049: the read-aloud step (IM19) and the pick-two by taps (IM20), held to what the response carried
        record["hear_out"] = {**(walk.hear_out or {"never": "no question carried the read-aloud step"}),
                              "hearing": player.hearing, "heard_lines": heard_lines}
        if walk.hear_out:
            record["hear_out"]["sent"] = sent_labels(walk.hear_out["item"])
        if walk.taps:
            record["taps"] = {**walk.taps, "sent": sent_labels(walk.taps["item"]),
                              "sent_how": (by_item.get(walk.taps["item"]) or {}).get("how")}
        if record.get("story"):
            record["story"]["sent"] = body.get("story")                 # IM22: the response carries the story
        record["follow_up_ai"]["sent"] = body.get("followUps")
        record["follow_up_ai"]["sent_old"] = body.get("followUp")
        record["follow_up_ai"]["stored"] = stack_ledger.stored_follow_ups(j.stack, j.project_id).get(
            made["invitationId"])
        record["ai_answers"] = {"body": body, "status": (responses[0] if responses else {}).get("status"),
                                "register_row": row, "by": "keel-web", "walked": walked, "intro": intro,
                                "done": done, "expected": expected, "how": {"want": walk.how, "sent": hows},
                                "classified": len(classified)}
        record["pilot"] = {**record.get("pilot", {}), "answered": "YES" if pilots and pilots[0]["status"] == 204 else None,
                           "before": pilot_before.get("optedIn"), "after": pilot_after.get("optedIn"),
                           "status": pilots[0]["status"] if pilots else None,
                           "asked": [w["where"] for w in walked][-1:]}
        spoken = [k for k, v in walk.how.items() if v == SPOKEN_HOW and k != (interview.get("gate") or {}).get("itemId")]
        h.record_assert({"responses": 1, "format": "AI_INTERVIEWER", "answers": want, "how": walk.how,
                         "top": {k: expected[k] for k in top}, "pilot": 204, "formatUsed": "AI_INTERVIEWER",
                         "That's my answer": "never in the DOM", "answer": f">= {len(spoken)} calls, all 200",
                         "classify": 0,
                         "intro": {"intro": "AI_INTERVIEWER",
                                   "heading": ivs.ai_intro_heading(ivs.intro_founder(interview),
                                                                   ai_question_count(interview))}},
                        {"responses": len(responses), "format": body.get("format"), "answers": sent, "how": hows,
                         "top": top, "pilots": pilots, "row": row, "intro": intro, "walked": walked,
                         "saw That's my answer": saw, "answer": [c["status"] for c in classified],
                         "classify": len(stray_classify),
                         "statuses": [s.get("status") for s in statuses]})
        # spec 160 (keel-web 256 FR-1, FR-2): one button -- *Test your mic* before the hello (`ai-start` after it)
        assert intro["intro"] == "AI_INTERVIEWER" and intro["buttons"] == ["ai-mic-test"], intro
        # spec 125 FR-2 (keel-web 160 FR-2): the heading counts every question -- the condition where the link asks one;
        # spec 160 (keel-web 256 FR-1): *{founder} has {n} questions for you.*
        assert intro["heading"] == ivs.ai_intro_heading(ivs.intro_founder(interview), ai_question_count(interview)), \
            (intro["heading"], ai_question_count(interview))
        assert len(responses) == 1 and responses[0]["status"] in (200, 201), responses
        assert body.get("format") == "AI_INTERVIEWER", body
        assert sent == want, {"sent": sent, "want": want}
        assert top == {k: expected[k] for k in top}, (top, expected)
        assert hows == {k: v for k, v in walk.how.items() if k in by_item}, {"sent": hows, "want": walk.how}
        assert all((by_item.get(k) or {}).get("heard") for k, v in walk.how.items()
                   if v == SPOKEN_HOW and k in by_item), {k: (by_item.get(k) or {}).get("heard") for k in walk.how}
        assert saw is False, "That's my answer (ai-answer) was drawn"
        assert len(classified) >= len(spoken) and all(c["status"] == 200 for c in classified), classified
        assert not stray_classify, stray_classify
        assert len(pilots) == 1 and pilots[0]["status"] == 204, pilots
        assert row.get("formatUsed") == "AI_INTERVIEWER" and row.get("status") == "ANSWERED", row
        # spec 160 (keel-web 256 FR-6): her chip names her -- *{name} · AI interviewer*
        assert all(w["mark"] == ivs.face_mark(fake.FACE_NAMES[FIRST_FACE]) for w in walked), [w["mark"] for w in walked]
    _follow_up_on_the_ai_link(j, record)
    _read_on_arrival(j, wire, record, made["invitationId"], "the AI link's")


def _ai_person(j, interview: dict, token: str, *, want: int = 1):
    """Spec 051: the person who answers the AI link (`_person_for_the_link`, the last read) and the follow-ups the
    harness's own walk asks them on it (spec 075: `vs.follow_up_plan`, keel-web 124's order). Where their own picks
    owe none (01-countly's last reader holds up on every rung), their Commitment is answered *Yes, after trying it
    first* instead -- a support in `Compare`, so no standing moves, and the ladder's last rung against (design §2: it
    is asked too) -- so the walk has a follow-up to meet (judgement call 6). Spec 075 FR-1: where `want` is two (S-005)
    and they are owed fewer, the last served item -- a rung the link walks, one tap -- is answered with its rung's first
    answer against, so the walk meets two follow-ups asked on the spot, the second on the last item. Returns (person,
    the plan, `{rung: the line they say}`)."""
    person = _person_for_the_link(j)
    plan = vs.follow_up_plan(j.entry, person.picks, vs.LINK_PRIMARY, interview, token)
    items = [i for part in interview.get("parts") or [] for i in part.get("items") or []]
    rungs = {f.get("dimension") for f in interview.get("followUps") or []}
    owes = _owes(j, interview, token)

    def earliest_other(person, plan):
        """The earliest one-of rung not yet planned answered with its rung's first answer against, one tap, until the
        walk has `want` follow-ups (spec 154: S-005's second follow-up's rule)."""
        for item in items:
            if len(plan) >= want:
                break
            dimension = item.get("dimension")
            if dimension not in rungs or dimension in {a["dimension"] for a in plan} or not item.get("options") \
                    or item.get("control") == "pick_one_then_one":
                continue
            against = (fake.rung(dimension) or (None, ()))[1]
            if against and against != fake.LOCK_RULE:
                person = vs.with_pick(person, dimension, [against[0]])
                plan = vs.follow_up_plan(j.entry, person.picks, vs.LINK_PRIMARY, interview, token)
        return person, plan

    if not _pick_back_spots(j, items, person, token, owes):
        # spec 154 (IM16; the coordinator's call on S-006, 2026-11-13): where the reader's answers leave the way back no
        # question to be tried on (05-paidly's last reader: Compatibility's and Adoption friction's other answers all
        # owe, Relative advantage answered *No difference*, owed), the earliest question answered with an owed answer
        # that offers two answers owing nothing is answered with the first of them instead -- a support, so no standing
        # held above moves (the report is read before this leg) -- and the follow-up it gave up is taken on the earliest
        # other question, as S-005's second follow-up is. The walk's Back rule is not loosened.
        for item in items[:-1]:
            dimension = item.get("dimension")
            pick = next((p for p in person.picks if p.dimension == dimension), None)
            if pick is None or len(pick.codes or []) != 1 or item.get("control") in PICK_CONTROLS:
                continue
            free = [c for c in _answer_codes(j, dimension)
                    if any(o.get("optionId") == vs.option_id(token, dimension, c) for o in item.get("options") or [])
                    and not owes(item, vs.option_id(token, dimension, c))]
            if owes(item, vs.option_id(token, dimension, pick.codes[0])) and len(free) >= 2:
                person = vs.with_pick(person, dimension, [free[0]])
                plan = vs.follow_up_plan(j.entry, person.picks, vs.LINK_PRIMARY, interview, token)
                person, plan = earliest_other(person, plan)
                break
    if not plan:
        # keel-cloud 118 (FR-1): the conditional yes is served only where the founder's list carries a smaller step
        # (01-countly's does not, so *Yes, after ... first* is not on the sheet); the other conditional yes, Adoption
        # friction's *Yes, if it was clearly worth it*, is a support as well (`Compare.supportingCodes`) and owes its
        # #also follow-up -- so no standing moves either way
        if vs.smaller_step(j.entry) is not None:
            person = vs.with_pick(person, "commercial.commitment", ["yes_after_trying"])
        else:
            person = vs.with_pick(person, "solution.adoption_friction", ["yes_if_worth_it"])
        plan = vs.follow_up_plan(j.entry, person.picks, vs.LINK_PRIMARY, interview, token)
    last = items[-1] if items else {}
    if len(plan) < want and last.get("dimension") in rungs and last.get("dimension") not in {a["dimension"] for a in plan}:
        against = (fake.rung(last["dimension"]) or (None, ()))[1]
        if against != fake.LOCK_RULE and against:
            person = vs.with_pick(person, last["dimension"], [against[0]])
            plan = vs.follow_up_plan(j.entry, person.picks, vs.LINK_PRIMARY, interview, token)
    # spec 154: where the last item is already a planned rung (01-countly on keel-cloud dfdad66a: Commitment's smaller step,
    # its #also, is the last item and the only rung owed, and the last part's other rungs are the lock's), the earliest
    # other one-of rung is answered with its first answer against instead -- one tap, so the walk still meets two
    # follow-ups on the spot, and the later plain one-of questions stay for the way back (IM16) and the veto
    person, plan = earliest_other(person, plan)
    assert len(plan) >= want, {"the AI link's person is asked fewer follow-ups than the walk meets": person.person,
                               "plan": plan, "want": want}
    mine = next((p for p in j.entry.people() if p.person == person.person), None)
    lines = {a["dimension"]: (getattr(mine, "follow_up", None) if getattr(mine, "follow_up_dimension", None)
                              == a["dimension"] else None) or vs.FOLLOW_UP_LINES[a["dimension"]][0] for a in plan}
    return person, plan, lines


def _answer_codes(j, dimension: str) -> list[str]:
    """The stranger's answer codes for `dimension`, in the registry's order (Relative advantage's scale of four)."""
    from instructions import registry as registry_mod                    # noqa: PLC0415
    if dimension == registry_mod.BENEFIT_KEY:
        return list(registry_mod.BENEFIT_CODES)
    try:
        return list(j.registry.by_key(dimension).fixed_answer_codes) if j.registry is not None else []
    except Exception:  # noqa: BLE001 - a dimension the registry does not hold: none
        return []


def _pick_back_spots(j, items: list[dict], person, token: str, owes) -> list[str]:
    """`_back_spots` over the reader's picks before the walk: a one-of answered with one code owing nothing, not the last
    item, with another option owing nothing."""
    out = []
    for item in items[:-1]:
        dimension = item.get("dimension")
        pick = next((p for p in person.picks if p.dimension == dimension), None)
        options = [o.get("optionId") for o in item.get("options") or []][:len(ORDINALS)]
        if pick is None or len(pick.codes or []) != 1 or item.get("control") in PICK_CONTROLS or len(options) < 2:
            continue
        meant = vs.option_id(token, dimension, pick.codes[0])
        if not owes(item, meant) and any(o != meant and not owes(item, o) for o in options):
            out.append(item.get("itemId"))
    return out


def _owes(j, interview: dict, token: str) -> Callable[[dict, str], bool]:
    """Spec 075: whether answering `item` with the option `optionId` would owe a follow-up on the AI link (the ladder's
    against codes and second stems, by their option ids) -- a lock rule's rung or Current solution's (both read off the
    founder's own answers) counts as owing, so the way back is never tried there."""
    rungs = {f.get("dimension") for f in interview.get("followUps") or []}

    def owes(item: dict, option_id: str | None) -> bool:
        dimension = item.get("dimension")
        if dimension not in rungs or option_id is None:
            return False
        entry = fake.rung(dimension)
        if entry is None:
            return False
        if entry[1] == fake.LOCK_RULE or dimension == "problem.current_solution_satisfaction":
            return True
        codes = list(entry[1]) + list((fake.ALSO.get(dimension) or ((),))[0])
        return any(vs.option_id(token, dimension, c) == option_id for c in codes)
    return owes


def _replies(responses: list) -> list[dict]:
    """The follow-up route's and `transcribe`'s answers the page received, in order: what was sent and what came."""
    out = []
    for response in responses:
        try:
            got = response.json() if response.status == 200 else {}
        except Exception:  # noqa: BLE001 - a 204
            got = {}
        out.append({"route": response.url.rsplit("/", 1)[-1], "status": response.status,
                    "sent": response.request.post_data_json, "body": got})
    return out


def _consent_on_the_intro(j, interview: dict, intro: dict, whose: str) -> None:
    """Spec 051 FR-9, a plain assertion on the AI intro: the served consent line (keel-cloud 103, D17) is drawn, and
    the old door line is gone."""
    from evals.corpus_scenario import CONSENT_GONE, CONSENT_TEXT        # noqa: PLC0415 - the one copy of the line

    with j.recorder.step(f"interviewer (keel-cloud 103 FR-8, D17): {whose} intro says the name travels with the words "
                         "and may be quoted; Nothing here asks for your name is gone", party="participant",
                         kind="assert") as h:
        text = " ".join((intro.get("text") or "").split())
        h.record_assert({"served": CONSENT_TEXT, "drawn": True, "gone": CONSENT_GONE},
                        {"served": interview.get("consentText"), "intro": text})
        assert interview.get("consentText") == CONSENT_TEXT, interview.get("consentText")
        assert CONSENT_TEXT in text and CONSENT_GONE not in text, text


def _follow_up_on_the_ai_link(j, record: dict) -> None:
    """Spec 051 FR-6 / FR-7 as spec 075 has it (keel-web 124, keel-cloud 142): what the AI link's follow-ups did, held
    -- the route asked after each item of a rung the link walks (and once more after the last item) with the answers so
    far and `asked`, answering 200 exactly on the harness's planned rungs (`vs.follow_up_plan`), each with the
    harness's text and the rung's FOLLOW_UP clip (the route's own `clip`), `asked` the rungs asked before it, and no
    call once two were asked; every window opened on that clip with that text, the sheet's step `followUp` under *One
    more thing* right after its item and at the end alike (keel-web 126), the story's status, *Skip this one*, no *Save
    and next* before words, nothing classified, no banner (keel-web 115 FR-3); every window recorded (spec 074): on the
    said walk the first follow-up's line in its first window ended 4 s after the last sound and in its second by Save,
    the second follow-up's in one window by the pause, each written down (`transcribe` `maxSeconds` 120) -- the
    response's `followUps` RECORDED with both lines in the order asked; on the sound walk the first window 4 s after the
    sound and the second, silent, at the cap -- skipped and not sent, no didn't-catch, the next step after it, and the
    cloud storing that rung as never answered."""
    x = record["follow_up_ai"]
    plan = x["plan"]
    rungs = [a["dimension"] for a in plan]
    by_rung = {a["dimension"]: a for a in plan}
    want_clips = x.get("want_clips") or {}
    routes = [a for a in x.get("asked") or [] if a["route"] == "follow-up"]
    ok = [r for r in routes if r["status"] == 200]
    walk = x.get("walk") or {}
    windows = walk.get("windows") or []
    met = walk.get("follow_ups") or []
    order = x.get("order") or []
    with j.recorder.step(f"interviewer (keel-cloud 142, keel-web 124): the AI link's follow-ups on {rungs} -- each "
                         f"right after its item under One more thing, the {x['by']} path, the first in two windows by way "
                         "of Back", party="participant", kind="assert") as h:
        if x["by"] == "said":
            want_sent = [{"dimension": a["dimension"], "text": x["lines"][a["dimension"]], "how": SPOKEN_HOW,
                          "skipped": False} for a in plan]
            want_kinds = [["quiet", "save"], ["quiet"]][:len(plan)]
        else:
            want_sent = None
            want_kinds = [["quiet", "cap"]] + [["quiet"]] * (len(plan) - 1)
        h.record_assert({"plan": [{k: a.get(k) for k in ("dimension", "text", "on")} for a in plan],
                         "routes 200": rungs, "clips": want_clips, "windows": want_kinds, "banner": None,
                         "sent": want_sent}, x)
        assert routes and all(r["status"] in (200, 204) for r in routes), routes
        assert list(dict.fromkeys(r["body"].get("dimension") for r in ok)) == rungs, \
            {"asked": [r["body"].get("dimension") for r in ok], "plan": rungs}
        for r in routes:
            asked_before = (r["sent"] or {}).get("asked") or []
            assert len(asked_before) < ivs.MAX_FOLLOW_UPS, {"a call once two were asked": r["sent"]}
        for r in ok:
            rung = r["body"].get("dimension")
            a = by_rung[rung]
            assert ((r["sent"] or {}).get("asked") or []) == rungs[:rungs.index(rung)], \
                {"asked": (r["sent"] or {}).get("asked"), "want": rungs[:rungs.index(rung)]}
            assert r["body"].get("spoken") == a["spoken"], r
            assert r["body"].get("text") == a["text"], {"route": r["body"].get("text"), "harness": a["text"]}
            assert (r["body"].get("clip") or {}).get("clipId") == want_clips.get(rung), (r["body"].get("clip"), want_clips)
        assert [m.get("rung") for m in met] == rungs, {"met": [m.get("rung") for m in met], "plan": rungs}
        assert [[w.get("ended") for w in m.get("windows") or []] for m in met] == want_kinds, met
        for m in met:
            a = by_rung[m["rung"]]
            spot = a.get("on") is not None
            assert m.get("on") == a.get("on") and (not spot or m.get("item") == a.get("on")), m
            for w in m.get("windows") or []:
                kicker = ivs.FOLLOW_UP_KICKER                  # keel-web 126 FR-5: one kicker, spot or end
                assert w["step"] == "followUp" and w["where"] == kicker and w["kicker"] == kicker, w
                assert w["question"] == a["text"] and w["clip"] == want_clips.get(m["rung"]), w
                assert w["status"] == ivs.STORY and w["skip"] == ivs.FOLLOW_UP_SKIP, w
                assert w["save_before"]["shown"] is False, w
                assert w.get("classified", w["classified_before"]) == w["classified_before"], w     # never classified
                assert w.get("banner") is None, w                       # keel-web 115 FR-3: no banner on the one path
        # keel-web 124 FR-4: Back from the first follow-up lands on the item it hangs on
        back = (met[0].get("back") or {}) if met else {}
        assert back.get("to") == met[0].get("item_question") and back.get("step") == "item", back
        # spec 074: every window written down is one `transcribe` of the follow-up's own item (one id an interview,
        # whichever rung it asks), in the windows' order
        follow_item = {r["body"].get("itemId") for r in ok}
        heard_all = [a for a in x.get("asked") or [] if a["route"] == "transcribe"
                     and (a["sent"] or {}).get("itemId") in follow_item]
        first, second = met[0]["windows"][:2]
        assert first["ended"] == "quiet" and not first.get("presses") and not first.get("pressed"), first
        assert first["quiet_to_stop_ms"] is not None and abs(first["quiet_to_stop_ms"] - ivs.SILENCE_FREE_MS) <= 500, \
            first
        if x["by"] == "said":
            said = [(m, w) for m in met for w in m["windows"] if w.get("ended") in ("quiet", "save")]
            assert len(heard_all) == len(said) and all(t["status"] == 200 for t in heard_all), heard_all
            for (m, w), t in zip(said, heard_all):
                w["transcribed"] = [t]
                assert t["sent"].get("maxSeconds") == 120, t["sent"]
                assert _norm_words(t["body"].get("text")) == _norm_words(m["line"]), (t["body"], m["line"])
            assert second["ended"] == "save" and second["pressed"], second
            assert second["final_to_held_ms"] is not None and second["final_to_held_ms"] < marks.GAP_FREE_MS, second
            assert [q.get("testid") for q in second.get("presses") or []] == ["ai-save"], second
            # the first follow-up asked on the spot goes on to the next item; End in the second's hold (116 FR-2)
            assert second.get("next_step") == "item", second
            if len(met) > 1:
                assert met[1]["windows"][0].get("after_end") is not None, met[1]
        else:
            heard = heard_all
            first["transcribed"] = heard
            assert len(heard) == 1 and heard[0]["status"] == 200, heard
            assert heard[0]["sent"].get("maxSeconds") == 120, heard[0]["sent"]
            assert FAKE_TRANSCRIPT in (first["heard"] or "").lower(), first
            assert second["ran_ms"] is not None and second["ran_ms"] >= 0.95 * second["cap_ms"], second
            assert second["didnt_catch_played"] == 0, second
            # the step after the follow-up: the next item where it hung on one before the last, else the pilot ask
            assert second.get("want_next") in ("item", "pilot") and second.get("next_step") == second["want_next"], \
                second
            # keel-cloud 142 FR-2: the first owed rung with nothing sent is stored once as never answered
            stored = x.get("stored")
            assert stored is None or {"dimension": met[0]["rung"], "text": None, "how": None, "skipped": True} \
                in stored, stored
        assert x.get("sent") == want_sent, {"sent": x.get("sent"), "want": want_sent}
        assert x.get("sent_old") is None, {"the deprecated followUp was sent": x.get("sent_old")}


def _read_on_arrival(j, wire: _Wire, record: dict, invitation_id: str, whose: str) -> None:
    """keel-cloud 095 FR-A / FR-E, on Keel's door: an answer with words is read on arrival -- the founder presses
    nothing -- and its INTERPRET HOLD says why (`read-on-arrival:<invitationId>`); since keel-cloud 096 no batch writes
    the brief. On this stack Keel's own AI has no key, so each job fails at once and is refunded; the batch still ends.
    Nothing here starts a reading."""
    with j.recorder.step(f"interviewer (keel-cloud 095): {whose} answer is read on arrival -- no POST readings; the "
                         "newest batch ends; its INTERPRET HOLD carries read-on-arrival:<invitationId>, and no batch "
                         "writes the brief (096; Keel's AI has no key on this stack: each job refunded)", party="stack",
                         kind="assert") as h:
        deadline = time.monotonic() + 60 * j.patience
        batch: dict = {}
        while time.monotonic() < deadline:
            batches = j.get(j.project("/readings")) or []
            batch = batches[0] if isinstance(batches, list) and batches else {}
            if invitation_id in (batch.get("invitationIds") or []) and batch.get("status") not in ("RUNNING",
                                                                                                    "PENDING"):
                break
            time.sleep(1)
        rows = stack_ledger.rows(j.stack, record["founder_id"])
        mine = [x for x in rows if (x.get("reason") or "") == f"read-on-arrival:{invitation_id}"]
        record.setdefault("arrivals", []).append({"invitationId": invitation_id, "batch": batch,
                                                  "holds": [x for x in mine if x.get("kind") == "HOLD"]})
        h.record_assert({"batch": "ends with this answer in it", "HOLD reason": f"read-on-arrival:{invitation_id}"},
                        {"batch": batch, "rows": [(x["kind"], x.get("action"), x["credits"], x.get("reason"))
                                                  for x in rows if x.get("action") in marks.READ_ACTIONS]})
        assert invitation_id in (batch.get("invitationIds") or []), batch
        assert batch.get("status") not in ("RUNNING", "PENDING"), batch
        assert [x for x in mine if x.get("kind") == "HOLD" and x.get("action") == "INTERPRET"], mine
        # spec 088 (keel-cloud 156, price version 12): the story's reading is priced 0 -- its HOLD is written at 0 (was
        # -10), so a reading never moves the balance; its cost is inside the person's one INTERVIEW row
        priced = [x for x in mine if x.get("kind") == "HOLD" and int(x.get("credits") or 0) != -charge.READ_PRICES[
            "INTERPRET"]]
        assert not priced, {"a reading HOLD not at 0 (price version 12)": priced}


def _read_what_is_left(j, wire: _Wire, record: dict) -> None:
    """Call 152: the answers read on arrival failed on Keel's keyless door and wait unread; keel-cloud 095 FR-D reads
    every unread answer of the founder's projects when an agent next connects -- S-007's runtime, on S-007's script,
    which would spend S-007's readings on them (found once: S-007's standings moved by one person). So, back on their
    own door with this journey's runtime still connected, the founder asks for the reading on the wire, and the leg
    leaves nothing unread."""
    with j.recorder.step("interviewer (call 152): back on their own door, the founder's session reads what Keel's "
                         "keyless door left unread, so the next agent to connect finds nothing of this project's to "
                         "read", party="founder", kind="assert") as h:
        status, started = wire("POST", "/readings", {}, ok=(201, 409))
        deadline = time.monotonic() + 60 * j.patience
        batch = started if isinstance(started, dict) else {}
        while status == 201 and time.monotonic() < deadline:
            batches = j.get(j.project("/readings")) or []
            batch = batches[0] if isinstance(batches, list) and batches else {}
            if batch.get("status") not in ("RUNNING", "PENDING"):
                break
            time.sleep(1)
        again, nothing = wire("POST", "/readings", {}, ok=(201, 409))
        record["left_unread"] = {"status": status, "batch": batch, "after": {"status": again, "body": nothing}}
        h.record_assert({"batch": "DONE", "failed": [], "after": "409 NOTHING_TO_READ"}, record["left_unread"])
        assert status == 201 and batch.get("status") == "DONE" and not batch.get("failed"), record["left_unread"]
        # a reading's refusal names itself in `rule` (`ReadingRefusal`), not `code`
        assert again == 409 and (nothing.get("code") or nothing.get("rule")) == "NOTHING_TO_READ", record["left_unread"]
    with j.recorder.step("interviewer (keel-cloud 104, spec 052; was 096's brief): the readings wrote no themes; the "
                         "founder comes back (GET overview on the session the agent is bound to) and every THEMES job "
                         "started -- at most one a failing dimension -- ends on this journey's own runtime",
                         party="founder", kind="assert") as h:
        briefs = lambda: [i for i in (j.get(f"/v2/inference-interactions?project_id={j.project_id}") or [])  # noqa: E731
                          if i.get("screen") == "THEMES"]
        before = briefs()
        j.get(j.project("/overview"))
        deadline = time.monotonic() + 60 * j.patience
        after = briefs()
        ended = {"APPLIED", "RESULT_INVALID", "DOMAIN_REFUSED", "JOB_FAILED", "APPLY_ERROR", "ABANDONED"}
        seen = {x.get("interaction_id") for x in before}
        quiet = time.monotonic() + 10 * j.patience          # none due: no THEMES appears, and none is waited for
        while time.monotonic() < deadline:
            fresh = [b for b in after if b.get("interaction_id") not in seen]
            if (fresh and all(b.get("status") in ended for b in fresh)) or (not fresh and time.monotonic() > quiet):
                break
            time.sleep(1)
            after = briefs()
        new = [b.get("status") for b in after if b.get("interaction_id") not in seen]
        record["themes_on_return"] = {"before": [b.get("status") for b in before], "new": new}
        h.record_assert({"new THEMES": "each one that ends (a lost race's retries aside); none when no failing "
                                       "dimension's answers moved"}, record["themes_on_return"])
        assert all(s in ended or s == "STATE_CONFLICT" for s in new), new


def _begin(j, wire: _Wire, record: dict, token: str, invitation_id: str, whose: str, *, twice: bool = False) -> None:
    """Spec 088 FR-2 (keel-cloud 156, contract 45) as keel-cloud 250 left it (spec 154 FR-1): the scripted person presses
    Begin on the wire, as keel-web 131's intro does -- `POST /v2/i/{token}/interview/begin` 204 -- and the ledger holds
    **no** INTERVIEW row under `interview:<invitationId>` (the row is 0 and never written at price version 17), the
    balance unmoved. `twice`: a second Begin on the same link is 204 too and writes nothing either."""
    with j.recorder.step(f"interviewer (spec 154 FR-1, keel-cloud 250): {whose} person presses Begin on the wire -- "
                         "204, NO INTERVIEW row, the balance unmoved"
                         + ("; a second Begin writes none either" if twice else ""), party="participant",
                         kind="assert") as h:
        before = wire.credits()
        first = _participant(j, "POST", token, vs.BEGIN_PATH)
        rows = stack_ledger.rows(j.stack, record["founder_id"])
        after = wire.credits()
        out = {"invitationId": invitation_id, "status": first.status_code, "balance_before": before,
               "balance_after": after, "rows": charge.rows_for(rows, invitation_id),
               "faults": charge.charged_once(rows, invitation_id, j.project_id)}
        if twice:
            again = _participant(j, "POST", token, vs.BEGIN_PATH)
            rows_again = stack_ledger.rows(j.stack, record["founder_id"])
            out["second"] = {"status": again.status_code, "rows_added": len(rows_again) - len(rows),
                             "under_the_key": len(charge.rows_for(rows_again, invitation_id)),
                             "balance_after": wire.credits()}
        record.setdefault("begins", []).append(out)
        h.record_assert({"status": charge.BEGIN_STATUS, "rows": 0, "balance": before,
                         **({"second": {"status": charge.BEGIN_STATUS, "rows_added": 0}} if twice else {})}, out)
        assert first.status_code == charge.BEGIN_STATUS, out
        assert not out["rows"] and not out["faults"] and after == before, out
        if twice:
            assert out["second"]["status"] == charge.BEGIN_STATUS and out["second"]["rows_added"] == 0, out


def _begun_on_screen(j, record: dict, invitation_id: str | None, whose: str) -> None:
    """Spec 088 FR-2's browser half as keel-cloud 250 left it (spec 154 FR-1): the stranger pressed Begin on the intro,
    which from keel-web 131 posts `interview/begin` -- and the ledger holds NO `INTERVIEW` row under the link's key
    (price version 17 writes none). The 131 marker is kept: before it the page posts nothing, so nothing is owed."""
    built = charge.web_131_built()
    rows = stack_ledger.rows(j.stack, record["founder_id"])
    mine = charge.rows_for(rows, invitation_id or "")
    out = {"invitationId": invitation_id, "rows": mine, "web_131": built,
           "faults": charge.charged_once(rows, invitation_id or "", j.project_id) if built else []}
    record.setdefault("begins_on_screen", []).append(out)
    title = (f"interviewer (spec 154 FR-1, keel-cloud 250): {whose} Begin, pressed on the screen, wrote NO INTERVIEW row"
             if built else f"interviewer (spec 088 FR-2): SKIPPED -- {charge.WEB_131_PENDING}: {whose} Begin on the "
                           "screen posts no charge yet; the row is recorded, never two asserted")
    with j.recorder.step(title, party="stack", kind="assert" if built else "note") as h:
        if built:
            h.record_assert({"rows under the key": 0}, out)
        else:                                       # a note: what was seen, nothing owed of the page yet
            h.request, h.response = {"rows under the key": "0 or 1", "skipped": charge.WEB_131_PENDING}, out
        assert invitation_id, out
        assert len(mine) == 0, out
        if built:
            assert not out["faults"], out


def _inactive_link(j, wire: _Wire, record: dict, founder_id: str, run: str) -> None:
    """Spec 088 FR-3 (keel-cloud 156 FR-3, contract 45): the link's own gate, on Keel's door. The balance stood in at
    29 (one under an interview), two fresh text links are made and each opened: 200 `{state: INACTIVE, message: "This
    link is no longer active."}` -- no number, no *credits* -- and nothing written; the page draws the one line
    (keel-web 131: skipped until it merges). At 30 the first is served (state OPEN, its parts); its Begin writes the one
    row and drops the balance to 0, and the begun link is still served there while the never-begun one reads INACTIVE.
    The balance is put back where it stood for the rest of the leg."""
    under = charge.INACTIVE_BELOW - 1
    stood = wire.credits()
    with j.recorder.step(f"interviewer (spec 088 FR-3): STAND-IN -- the balance lowered to {under}, one under an "
                         "interview", party="stack", kind="protocol") as h:
        delta = stack_ledger.stand_in_balance(j.stack, founder_id, run, to=under, spec=SPEC, label="inactive-under",
                                              what=f"the balance lowered to {under} to see a link inactive")
        h.record_wire({"row": delta}, {"creditsAvailable": wire.credits()})
        assert wire.credits() == under
    with j.recorder.step(f"interviewer (spec 088 FR-3, keel-cloud 156): two text links made at {under} credits and "
                         "opened -- each 200 INACTIVE \"This link is no longer active.\", no number, no credits; "
                         "nothing written", party="participant", kind="assert") as h:
        revision = int((j.get(j.project("/persona")) or {}).get("revision") or 0)
        status, made = wire("POST", "/invitations/batch", {
            "expectedRevision": revision, "respondentType": vs.LINK_PRIMARY, "format": "TEXT",
            "people": [{"personName": name} for name in WAITING_PERSONS]})
        links = made.get("links") or []
        rows_before = _rows(j, record)
        opened = []
        for link in links:
            got = _participant(j, "GET", _token(link.get("url") or ""), "/interview")
            opened.append({"invitationId": link.get("invitationId"), "status": got.status_code, "body": _json_of(got),
                           "faults": charge.inactive_faults(got.status_code, _json_of(got))})
        x = record["inactive"] = {"balance": under, "made": status, "links": links, "opened": opened,
                                  "ledger_rows_added": _rows(j, record) - rows_before}
        h.record_assert({"status": 200, "body": charge.INACTIVE_BODY, "ledger_rows_added": 0}, x)
        assert status == 201 and len(links) == len(WAITING_PERSONS), made
        assert all(not o["faults"] for o in opened), opened
        assert x["ledger_rows_added"] == 0, x
    first, second = links
    _inactive_on_screen(j, record, first.get("url") or "")
    with j.recorder.step(f"interviewer (spec 088 FR-3): STAND-IN -- the balance raised to {charge.INACTIVE_BELOW}, "
                         "exactly one interview", party="stack", kind="protocol") as h:
        delta = stack_ledger.stand_in_balance(j.stack, founder_id, run, to=charge.INACTIVE_BELOW, spec=SPEC,
                                              label="inactive-at-one",
                                              what=f"the balance raised to {charge.INACTIVE_BELOW} to see a link served")
        h.record_wire({"row": delta}, {"creditsAvailable": wire.credits()})
        assert wire.credits() == charge.INACTIVE_BELOW
    first_token, second_token = _token(first.get("url") or ""), _token(second.get("url") or "")
    with j.recorder.step(f"interviewer (spec 088 FR-3): at {charge.INACTIVE_BELOW} credits the first link is served -- "
                         "state OPEN, its parts", party="participant", kind="assert") as h:
        got = _participant(j, "GET", first_token, "/interview")
        x["at_one"] = {"status": got.status_code, "state": _json_of(got).get("state"),
                       "parts": len(_json_of(got).get("parts") or [])}
        h.record_assert({"status": 200, "state": charge.OPEN}, x["at_one"])
        assert charge.served(got.status_code, _json_of(got)), x["at_one"]
    _begin(j, wire, record, first_token, first.get("invitationId"), "the first waiting link's")
    with j.recorder.step("interviewer (spec 088 FR-3): the Begin dropped the balance to 0 -- the begun link is still "
                         "served, the never-begun one reads INACTIVE", party="participant", kind="assert") as h:
        balance = wire.credits()
        begun = _participant(j, "GET", first_token, "/interview")
        waiting = _participant(j, "GET", second_token, "/interview")
        x["after_begin"] = {"balance": balance,
                            "begun": {"status": begun.status_code, "state": _json_of(begun).get("state")},
                            "waiting": {"status": waiting.status_code, "body": _json_of(waiting),
                                        "faults": charge.inactive_faults(waiting.status_code, _json_of(waiting))}}
        h.record_assert({"balance": f"< {charge.INACTIVE_BELOW}", "begun": charge.OPEN,
                         "waiting": charge.INACTIVE_BODY}, x["after_begin"])
        assert balance is not None and balance < charge.INACTIVE_BELOW, x["after_begin"]
        assert charge.served(begun.status_code, _json_of(begun)), x["after_begin"]
        assert not x["after_begin"]["waiting"]["faults"], x["after_begin"]
    with j.recorder.step(f"interviewer (spec 088 FR-3): STAND-IN -- the balance put back to {stood} for the rest of the "
                         "leg", party="stack", kind="protocol") as h:
        delta = stack_ledger.stand_in_balance(j.stack, founder_id, run, to=stood, spec=SPEC, label="inactive-back",
                                              what=f"the balance put back to {stood} after the inactive link")
        h.record_wire({"row": delta}, {"creditsAvailable": wire.credits()})
        assert wire.credits() == stood


def _inactive_on_screen(j, record: dict, url: str) -> None:
    """Spec 088 FR-3, the page (keel-web 131): an inactive link opened in the stranger's browser draws the one line,
    *This link is no longer active.*, with no number and no *credits*. Until 131 merges keel-web has no such page: the
    step is a note, skipped (`interview_charge.WEB_131_PENDING`), and nothing is opened."""
    if not charge.web_131_built():
        with j.recorder.step(f"interviewer (spec 088 FR-3): SKIPPED -- {charge.WEB_131_PENDING}: the inactive page's "
                             "one line is not asserted", party="participant", kind="note") as h:
            h.request, h.response = {"skipped": charge.WEB_131_PENDING}, {"url": url}
        record["inactive"]["page"] = {"skipped": charge.WEB_131_PENDING}
        return
    stranger = j.browser.new_context()
    try:
        page = stranger.new_page()
        with j.recorder.step("interviewer (spec 088 FR-3, keel-web 131): the inactive link's page draws the one line "
                             "-- no number, no credits", party="participant", kind="assert") as h:
            page.goto(url, wait_until="load")
            page.get_by_text(charge.INACTIVE_MESSAGE).first.wait_for(state="visible", timeout=20_000)
            text = page.locator("body").inner_text()
            faults = charge.page_faults(text)
            record["inactive"]["page"] = {"text": text, "faults": faults}
            h.add_screenshot(ivs.Player(page, j.recorder, patience=j.patience).screenshot("inactive-link"))
            h.record_assert({"line": charge.INACTIVE_MESSAGE, "number or credits": None}, record["inactive"]["page"])
            assert not faults, faults
    finally:
        stranger.close()


def _choice_intro_on_screen(j, url: str) -> dict:
    """A Let-them-choose link's intro on the stranger's own page (P0c): both offered. Read only -- the answer in
    writing goes on the wire (call 154: the text player behind *Answer in writing* is the text link's, walked on every
    journey already)."""
    stranger = j.browser.new_context()
    try:
        page = stranger.new_page()
        player = ivs.Player(page, j.recorder, patience=j.patience)
        with player.step(f"the stranger opens a Let-them-choose link: Talk to {fake.FACE_NAMES[FIRST_FACE]}, or "
                         "Answer in writing -- and taps *Hear* (keel-web 087 FR-3)") as h:
            drawn = player.open(url)
            h.add_screenshot(player.screenshot("choice-intro"))
            drawn["hear"] = player.hear(wait_s=_hear_wait(j))
            h.add_screenshot(player.screenshot("choice-intro-heard"))
            return drawn
    finally:
        stranger.close()


def _choice_link(j, wire: _Wire, record: dict) -> None:
    with j.recorder.step("interviewer (FR-H): a Let-them-choose link is made and its intro read on the stranger's "
                         "screen; the person's scripted posts composed (spec 088: Begin, then the response)",
                         party="participant", kind="protocol") as h:
        made = _send_link(j, "CHOICE", CHOICE_PERSON)
        interview = _json_of(_participant(j, "GET", made["token"], "/interview"))
        intro = _choice_intro_on_screen(j, made["url"])
        person = _person_for_the_link(j)
        items = {i.get("dimension"): i for part in interview.get("parts") or [] for i in part.get("items") or []}
        recall = ((items.get("commercial.existing_sacrifice") or {}).get("costTotal") or {}).get("recallPeriod")
        (begin_path, _), (response_path, body) = person.scripted_posts(made["token"], recall, format="TEXT")
        h.record_wire({"made": made, "posts": [begin_path, response_path]}, {"intro": intro})
        assert begin_path == vs.BEGIN_PATH
    # spec 088 FR-2: the scripted person is charged as a real one is -- Begin before the response (and once only)
    _begin(j, wire, record, made["token"], made["invitationId"], "the Let-them-choose link's", twice=True)
    with j.recorder.step("interviewer (FR-H): the Let-them-choose link answered in writing -- `format` TEXT, which the "
                         "register reads as `formatUsed` TEXT", party="participant", kind="assert") as h:
        posted = _participant(j, "POST", made["token"], response_path, body)
        _, register = wire("GET", "/invitations")
        row = next((r for r in register.get("invitations") or [] if r.get("invitationId") == made["invitationId"]),
                   {})
        owed = vs.follow_up_question(j.entry, person.picks, vs.LINK_PRIMARY, interview, made["token"])
        stored = stack_ledger.stored_follow_ups(j.stack, j.project_id).get(made["invitationId"])
        # spec 058 FR-3 (IM29): *Hear <name>* on this intro played her hello, the choice buttons enabled throughout
        record["hear_intro"] = {**(intro.pop("hear", None) or {}), "face": FIRST_FACE,
                                "hello": _hello(record, FIRST_FACE)}
        record["choice"] = {"made": made, "formats": interview.get("formats"),
                            "player": bool(interview.get("interviewer")), "response": posted.status_code,
                            "register_row": row, "intro": intro,
                            "follow_up": {"owed": owed, "sent": None, "stored": stored}}
        h.record_assert({"format": "CHOICE", "formats": ["TEXT", "AI_INTERVIEWER"], "player": True,
                         "formatUsed": "TEXT"}, record["choice"])
        assert made["format"] == "CHOICE" and interview.get("formats") == ["TEXT", "AI_INTERVIEWER"], record["choice"]
        assert interview.get("interviewer") and posted.status_code in (200, 201), record["choice"]
        assert row.get("format") == "CHOICE" and row.get("formatUsed") == "TEXT", row
        assert intro["intro"] == "CHOICE" and intro["buttons"] == ["choice-talk", "choice-write"], intro
        # keel-cloud 103 / 142 FR-2: a response that owes a follow-up and sends none stores its first owed rung once,
        # as never answered (the list of document 32)
        assert owed and stored == [{"dimension": owed["dimension"], "text": None, "how": None, "skipped": True}], stored
    _read_on_arrival(j, wire, record, made["invitationId"], "the Let-them-choose link's")


def _recorded_link(j, wire: _Wire, record: dict) -> None:
    """keel-cloud 099 FR-4 / FR-7 (contract 18) on the wire: an AI link answered from the recorded path -- the page
    keel-web draws where a browser cannot listen sends each window's recording to `POST /v2/i/{token}/interview/answer`.
    A recording under the silence floor comes back `heard` "", unclear, reason silence (nothing transcribed); one over it
    is written down by the stack's fake transcriber and read by its fake classifier, `how` RECORDED; and the one
    response, its spoken answers `how` RECORDED with what was heard, is accepted and stored as answered."""
    import base64                                                             # noqa: PLC0415

    with j.recorder.step("interviewer (keel-cloud 099 FR-4 / FR-7): an AI link answered from the recorded path -- "
                         "silence under the floor is read as silence and never transcribed, a recording over it is "
                         "transcribed (the fake) and classified, and a response with how RECORDED is accepted",
                         party="participant", kind="assert") as h:
        # the revision off GET persona, not GET overview: on Keel's keyless door a read of the overview would start the
        # stale brief (keel-cloud 096 FR-D), fail it, and leave this staleness "tried" -- no brief on the return later
        revision = int((j.get(j.project("/persona")) or {}).get("revision") or 0)
        status, made = wire("POST", "/invitations/batch", {
            "expectedRevision": revision, "respondentType": vs.LINK_PRIMARY, "format": "AI_INTERVIEWER",
            "people": [{"personName": RECORDED_PERSON}]})
        link = (made.get("links") or [{}])[0]
        token = _token(link.get("url") or "")
        interview = _json_of(_participant(j, "GET", token, "/interview"))
        gate = interview.get("gate") or {}
        # spec 088 FR-2: the page's Begin before the first window -- the script's first post
        _begin(j, wire, record, token, link.get("invitationId"), "the recorded link's")

        def answer(audio: bytes) -> dict:
            response = _participant(j, "POST", token, "/interview/answer", {
                "itemId": gate.get("itemId"), "audio": base64.b64encode(audio).decode("ascii"),
                "mimeType": "audio/webm", "language": j.entry.market["language"]})
            return {"status": response.status_code, **_json_of(response)}

        silence, sounded = answer(SILENT_WEBM), answer(SOUNDED_WEBM)
        person = _person_for_the_link(j)
        items = {i.get("dimension"): i for part in interview.get("parts") or [] for i in part.get("items") or []}
        recall = ((items.get("commercial.existing_sacrifice") or {}).get("costTotal") or {}).get("recallPeriod")
        (_, _), (response_path, body) = person.scripted_posts(token, recall, format="AI_INTERVIEWER")
        body["answers"] = [{**a, "how": "RECORDED", "heard": _heard_for(a, interview)} for a in body["answers"]]
        follow_up = _recorded_follow_up(j, token, interview, person, body)
        posted = _participant(j, "POST", token, response_path, body)
        _, register = wire("GET", "/invitations")
        row = next((r for r in register.get("invitations") or [] if r.get("invitationId") == link.get("invitationId")),
                   {})
        stored = stack_ledger.stored_follow_ups(j.stack, j.project_id).get(link.get("invitationId"))
        follow_up["stored"] = stored
        record["recorded"] = {"made": {"status": status, "invitationId": link.get("invitationId")},
                              "silence": silence, "sounded": sounded, "status": posted.status_code,
                              "response": _json_of(posted), "body": body, "register_row": row,
                              "follow_up": follow_up}
        h.record_assert({"silence": {"status": 200, "heard": "", "unclear": True, "reason": "silence"},
                         "sounded": {"status": 200, "heard": FAKE_TRANSCRIPT}, "response": "201",
                         "register": {"status": "ANSWERED", "formatUsed": "AI_INTERVIEWER"}},
                        {k: v for k, v in record["recorded"].items() if k != "body"})
        assert status == 201 and token, made
        assert silence["status"] == 200 and silence.get("heard") == "" and silence.get("unclear") is True, silence
        assert silence.get("reason") == "silence", silence
        assert sounded["status"] == 200 and sounded.get("heard") == FAKE_TRANSCRIPT, sounded
        assert sounded.get("picks") == ["Yes"] and sounded.get("confidence") == "high", sounded
        assert posted.status_code in (200, 201), record["recorded"]["response"]
        assert row.get("status") == "ANSWERED" and row.get("formatUsed") == "AI_INTERVIEWER", row
        # spec 051 (keel-cloud 103): the follow-up, recorded and written down in its two-minute window, then stored
        want = {"dimension": follow_up["owed"]["dimension"], "text": FAKE_TRANSCRIPT, "how": "RECORDED",
                "skipped": False}
        assert follow_up["route"]["status"] == 200 and follow_up["route"]["body"].get("dimension") == want[
            "dimension"], follow_up["route"]
        assert follow_up["route"]["body"].get("text") == follow_up["owed"]["text"], follow_up["route"]
        assert follow_up["over"]["status"] == 422 and follow_up["heard"]["status"] == 200, follow_up
        assert follow_up["heard"].get("text") == FAKE_TRANSCRIPT, follow_up["heard"]
        assert follow_up["wrong"]["status"] == 422 and follow_up["wrong"]["body"].get("code") == "SHAPE_MISMATCH", \
            follow_up["wrong"]
        # keel-cloud 142: with the rung asked the route has nothing more for this person; two on one rung and both
        # forms at once are refused
        then = vs.follow_up_question(j.entry, person.picks, vs.LINK_PRIMARY, interview, token,
                                     asked=(follow_up["owed"]["dimension"],))
        assert follow_up["then"]["status"] == (200 if then else 204), (follow_up["then"], then)
        if then:
            assert follow_up["then"]["body"].get("dimension") == then["dimension"], follow_up["then"]
        for refused in ("twice", "both"):
            assert follow_up[refused]["status"] == 422 and follow_up[refused]["body"].get("code") == "SHAPE_MISMATCH", \
                follow_up[refused]
        assert body.get("followUps") == [want] and stored == [want], {"sent": body.get("followUps"), "stored": stored}
        assert "followUp" not in body, body
    _recorded_pilot(j, record, token, interview, link.get("invitationId"))
    _read_on_arrival(j, wire, record, link.get("invitationId"), "the recorded link's")


def _recorded_follow_up(j, token: str, interview: dict, person, body: dict) -> dict:
    """Spec 051 FR-6 on the wire, the recorded link's follow-up in the page's order (keel-web 076 FR-9): the answers to
    `POST .../interview/follow-up` (the harness's rung and text), the window's recording to `transcribe` against the
    follow-up's own id -- refused 422 at `maxSeconds` 90 (60 or 120 only), written down at 120 (the stack's fake hears
    "yes") -- a response naming another rung refused 422 SHAPE_MISMATCH (the cloud walks the ladder too), and the
    words put on `body` as `followUp` RECORDED."""
    import base64                                                             # noqa: PLC0415

    owed = vs.follow_up_question(j.entry, person.picks, vs.LINK_PRIMARY, interview, token)
    assert owed is not None, {"the recorded link's person is owed no follow-up": person.person}
    route = _participant(j, "POST", token, "/interview/follow-up", {"answers": body["answers"]})
    asked = _json_of(route)
    # keel-cloud 142 FR-1: the same answers with that rung `asked` -- the next owed rung, or none
    then = _participant(j, "POST", token, "/interview/follow-up", {"answers": body["answers"],
                                                                   "asked": [owed["dimension"]]})

    def transcribe(seconds: int) -> dict:
        # spec 176 FR-1 (keel-cloud 292): the rung's why names its window
        got = _participant(j, "POST", token, "/interview/transcribe", {
            "itemId": asked.get("itemId"), "audio": base64.b64encode(SOUNDED_WEBM).decode("ascii"),
            "mimeType": "audio/webm", "language": j.entry.market["language"], "maxSeconds": seconds,
            "window": fake.WINDOW_FOLLOW_UP})
        return {"status": got.status_code, **_json_of(got)}

    over, heard = transcribe(90), transcribe(120)
    other = next(r for r in fake.walks(vs.LINK_PRIMARY, vs.is_b2b(j.entry)) if r != owed["dimension"])
    wrong = _participant(j, "POST", token, "/interview/response", {
        **body, "followUps": [{"dimension": other, "text": heard.get("text") or "x", "how": "RECORDED"}]})
    one = {"dimension": asked.get("dimension"), "text": heard.get("text"), "how": "RECORDED", "skipped": False}
    # keel-cloud 142 FR-2: two on one rung, and the old `followUp` beside the list, are SHAPE_MISMATCH
    twice = _participant(j, "POST", token, "/interview/response", {**body, "followUps": [one, dict(one, text="y")]})
    both = _participant(j, "POST", token, "/interview/response", {**body, "followUps": [one], "followUp": one})
    body["followUps"] = [one]
    return {"owed": owed, "route": {"status": route.status_code, "body": asked}, "over": over, "heard": heard,
            "then": {"status": then.status_code, "body": _json_of(then)},
            "wrong": {"status": wrong.status_code, "body": _json_of(wrong), "dimension": other},
            "twice": {"status": twice.status_code, "body": _json_of(twice)},
            "both": {"status": both.status_code, "body": _json_of(both)}}


def _recorded_pilot(j, record: dict, token: str, interview: dict, invitation_id: str | None = None) -> None:
    """Spec 049 FR-6 (keel-web 073 FR-7(b)) on the wire, in the page's own order: the answers go first (`toPilot` sends
    the response, then asks the pilot), then the pilot ask's recording is written down through `POST .../transcribe`
    against the first question's item (no `expected`, 073 D-02) and read on the page; a "yes" is held and goes on, and
    the page posts `POST .../pilot {pilotOptIn: true}`. The stack's fake transcriber hears "yes" for any recording over
    the floor, so the opt-in must be written. **DRIFT #91, RESOLVED by keel-cloud 102** (spec 050 FR-6): `transcribe` is
    served on an answered AI link while its pilot opt-in is not yet recorded (the item word `pilot`, yes / no
    expected), so the step REQUIRES transcribe 200 "yes", then `POST pilot` 204, the stored opt-in true
    (`stack.ledger.pilot_opt_in`), and the window closed after it (a second transcribe 409)."""
    import base64                                                             # noqa: PLC0415

    gate = interview.get("gate") or {}
    first = gate.get("itemId") or next((i.get("itemId") for part in interview.get("parts") or []
                                        for i in part.get("items") or []), None)
    # No `GET standings` here: on Keel's keyless door it starts the stale brief (keel-cloud 096 FR-D) right after this
    # link's answer made it stale, fails it, and leaves the staleness "tried" -- no brief on the founder's return (the
    # sibling of 048 call 14). The opt-in's count is IM6's, on the AI link, over the same route.
    with j.recorder.step("interviewer (keel-web 073 FR-7(b), DRIFT #91): the recorded link's pilot ask, after its "
                         "answers went -- the recording written down through transcribe against the first question's "
                         "item, the fake's \"yes\" read on the page, and the pilot's opt-in written",
                         party="participant", kind="assert") as h:
        written = _participant(j, "POST", token, "/interview/transcribe", {
            "itemId": first, "audio": base64.b64encode(SOUNDED_WEBM).decode("ascii"), "mimeType": "audio/webm",
            "language": j.entry.market["language"]})
        got = {"status": written.status_code, **_json_of(written)}
        out: dict = {"itemId": first, "transcribe": got, "drift": "#91 resolved (keel-cloud 102)"}
        record["recorded"]["pilot"] = out
        opted_before = stack_ledger.pilot_opt_in(j.stack, j.project_id, invitation_id) if invitation_id else None
        heard = (got.get("text") or "").strip().lower()
        pilot = _participant(j, "POST", token, "/interview/pilot", {"pilotOptIn": True}) \
            if written.status_code == 200 and heard == FAKE_TRANSCRIPT else None
        out["pilot"] = pilot.status_code if pilot is not None else None
        out["opted_in"] = {"before": opted_before,
                           "after": stack_ledger.pilot_opt_in(j.stack, j.project_id, invitation_id)
                           if invitation_id else None}
        again = _participant(j, "POST", token, "/interview/transcribe", {
            "itemId": first, "audio": base64.b64encode(SOUNDED_WEBM).decode("ascii"), "mimeType": "audio/webm",
            "language": j.entry.market["language"]})
        out["transcribe_after_pilot"] = again.status_code
        h.record_assert({"transcribe": {"status": 200, "text": FAKE_TRANSCRIPT}, "pilot": 204,
                         "opted_in": {"before": False, "after": True}, "transcribe_after_pilot": 409}, out)
        assert written.status_code == 200 and heard == FAKE_TRANSCRIPT, got
        assert out["pilot"] == 204, out
        assert out["opted_in"] == {"before": False, "after": True}, out["opted_in"]
        assert again.status_code == 409, out


def _heard_for(answer: dict, interview: dict) -> str:
    """What a recorded answer was heard as: the option's own words, the value, or the escape's (composed here)."""
    for part in interview.get("parts") or []:
        for item in part.get("items") or []:
            if item.get("itemId") != answer.get("itemId"):
                continue
            labels = {o["optionId"]: o["label"] for o in item.get("options") or []}
            if answer.get("chip"):
                return (item.get("escape") or {}).get("label") or "I can't say"
            if answer.get("costTotal"):
                return str(answer["costTotal"].get("value"))
            if answer.get("scale") is not None:
                return str(answer["scale"])
            words = [labels.get(o, "") for o in answer.get("optionIds") or []]
            return " and ".join(w for w in words if w) or "yes"
    return "yes"


def _change_face(j, wire: _Wire, record: dict) -> None:
    with j.recorder.step(f"interviewer (decision 3): *Change who asks · 400 AI credits* -- "
                         f"{fake.FACE_NAMES[CHANGED_FACE]} -- charges 400 once, the line goes back to RECORDING and "
                         "then READY on the new face; the old clips serve until then and are gone after",
                         party="founder", kind="assert") as h:
        old = (record.get("recording") or {}).get("clips") or []
        old_ai = record["ai_link"]["made"]["token"]
        before = wire.credits()
        persona = _persona(j)
        persona.sent(j.project_id)
        pressed = persona.record(CHANGED_FACE)
        status, view = pressed["status"], pressed["body"]
        record["wire_views"].append(view)
        drawn_after = persona.line()
        ready = _ready(j, wire, record, CHANGED_FACE, "the change of face")
        after = wire.credits()
        stored = (stack_ledger.recording(j.stack, j.project_id).get("recording") or {})
        gone = _stranger_clip(j, f"/v2/i/{old_ai}/interview/clips/{old[0]['id']}", "bytes=0-99") if old else {}
        record["change"] = {"face": CHANGED_FACE, "face_before": FIRST_FACE,
                            "face_after": (view.get("face") or {}).get("code"), "status": status,
                            "balance_before": before, "balance_after": after,
                            "trail": [view.get("status")] + ready["trail"],
                            "ready_face": stored.get("face"), "old_clip_after_ready": gone.get("status"),
                            "popup": pressed["popup"], "line_after_press": drawn_after}
        h.record_assert({"face": CHANGED_FACE, "charged": fake.CREDITS, "trail": "RECORDING ... READY",
                         "old clip": 404}, record["change"])
        assert status == 200 and record["change"]["face_after"] == CHANGED_FACE, view
        assert pressed["popup"]["title"] == ivs.CHANGE_FACE_TITLE, pressed["popup"]
        assert pressed["popup"]["confirm"] == f"Record {fake.FACE_NAMES[CHANGED_FACE]}", pressed["popup"]
        # spec 088: exactly the change's 400 -- a reading landing meanwhile is priced 0 since price version 12
        assert before - after == fake.CREDITS, record["change"]
        assert stored.get("face") == CHANGED_FACE and stored.get("status") == "READY", stored.get("status")
        assert not old or gone.get("status") == 404, gone
    record["recording_after_change"] = {"face": stored.get("face"), "clips": len(stored.get("clips") or [])}


def _low_balance(j, wire: _Wire, record: dict, founder_id: str, run: str) -> None:
    with j.recorder.step(f"interviewer: STAND-IN -- the balance lowered to {LOW_BALANCE}, under one change of face",
                         party="stack", kind="protocol") as h:
        delta = stack_ledger.stand_in_balance(j.stack, founder_id, run, to=LOW_BALANCE, spec=SPEC)
        h.record_wire({"row": delta}, {"creditsAvailable": wire.credits()})
        assert wire.credits() == LOW_BALANCE
    with j.recorder.step(f"interviewer (decision 3): at {LOW_BALANCE} credits a change of face is REFUSED 422 "
                         "INSUFFICIENT_CREDITS_FOR_INTERVIEWER with required / available and keel-cloud's sentence; "
                         f"nothing is charged and {fake.FACE_NAMES[CHANGED_FACE]} still asks", party="founder",
                         kind="assert") as h:
        rows_before = _rows(j, record)
        persona = _persona(j)
        persona.sent(j.project_id)
        persona.wait_state("READY")
        pressed = persona.record(FIRST_FACE)
        status, body = pressed["status"], pressed["body"]
        _, view = wire("GET", "/interviewer")
        record["low_balance"] = {"status": status, "body": body, "balance": LOW_BALANCE,
                                 "balance_after": wire.credits(), "ledger_rows_added": _rows(j, record) - rows_before,
                                 "face_before": CHANGED_FACE, "face_after": (view.get("face") or {}).get("code"),
                                 "popup": pressed.get("popup_text"), "refusal_drawn": pressed.get("refusal")}
        want = fake.INSUFFICIENT_REMEDY.format(required=fake.CREDITS, available=LOW_BALANCE)
        h.record_assert({"status": 422, "code": fake.INSUFFICIENT, "required": fake.CREDITS, "available": LOW_BALANCE,
                         "remedy": want}, record["low_balance"])
        assert body.get("code") == fake.INSUFFICIENT and body.get("required") == fake.CREDITS, body
        assert body.get("available") == LOW_BALANCE and body.get("remedy") == want, body
        assert record["low_balance"]["ledger_rows_added"] == 0 and view.get("status") == "READY", record["low_balance"]
        # the popup draws the server's words, its balance sentence left off (keel-web 069 `withoutBalance`)
        assert want.split(" You have")[0] in (pressed.get("popup_text") or ""), pressed


def _retry(j, wire: _Wire, record: dict) -> None:
    """Step 9: a clip the fake fails once is retried by the recorder, READY still arrives, and the retry is free. The
    fake's seams (`FakeInterviewerRenders.failOnce` / `failScripts`) are reachable from a test's own Spring context and
    from nothing the stack sets (DRIFT #86), so the retry is read off the recording where it happened and is otherwise
    unmeasured, never passed."""
    # spec 154 (keel-cloud 247): every kind's recording, their clips together
    kinds = stack_ledger.recordings(j.stack, j.project_id).get("recordings") or {}
    stored = {"status": sorted({(k or {}).get("status") for k in kinds.values()}),
              "clips": [c for k in kinds.values() for c in (k or {}).get("clips") or []]}
    retried = [c for c in stored.get("clips") or [] if int(c.get("attempts") or 0) >= 2]
    with j.recorder.step("interviewer (FR-E): a clip retried by the recorder on its own -- read off the stored "
                         "recording; the fake's fail-once seam is not reachable from the stack (DRIFT #86)",
                         party="stack", kind="note") as h:
        h.record_wire({"seam": "FakeInterviewerRenders.failOnce / failScripts"},
                      {"retried": [(c.get("kind"), c.get("attempts"), c.get("status")) for c in retried]})
    if retried:
        record["retry"] = {"clip": retried[0], "status": stored.get("status"), "ledger_rows_added": 0}


#: The scorecard's one line on the remote profile (amendment 2026-10-17 to spec 051): nothing is owed there.
REMOTE_MARKS = ("none owed on the remote profile: the AI walk (IM14-IM25), Try it yourself and the clips need the local "
                "database and keel-web's test build (window.__keelSpeech), which staging does not serve, and the text "
                "links' stories are typed there, so IM26 (speak or type) is unmeasured")


def _score(j, record: dict, *, require: list[str], note: str | None = None) -> None:
    """The interviewer marks over the record, written into the bundle; the leg fails on any owed mark unmet. `note`
    says, in one line on the card and the step, why nothing is owed (the remote profile)."""
    card = marks.scorecard(record)
    card["owed"] = list(require)
    if note:
        card["note"] = note
    run_dir = Path(j.recorder.run_dir)
    (run_dir / "interviewer.json").write_text(json.dumps(record, indent=2, default=str) + "\n", encoding="utf-8")
    (run_dir / "interviewer-marks.json").write_text(json.dumps(card, indent=2, default=str) + "\n", encoding="utf-8")
    owing = f"{', '.join(require)} owed" if require else (note or "none owed")
    with j.recorder.step(f"interviewer marks v{marks.INTERVIEWER_MARKS_VERSION}: {card['met']} of {card['measured']} "
                         f"met ({owing})", party="stack", kind="assert") as h:
        owed = {c["mark"]: c for c in card["checks"] if c["mark"] in require}
        h.record_assert({m: True for m in require}, {m: {"ok": c["ok"], "detail": c["detail"]}
                                                     for m, c in owed.items()})
        unmet = [m for m, c in owed.items() if not (c["measured"] and c["ok"])]
        assert not unmet, {m: owed[m] for m in unmet}
