"""Spec 181 (FR-2, FR-3, FR-6): the topics back-test -- `make topics`.

The founder, 2026-12-02: *"read all the limitations, extract key topics, and then add limitations underneath that"*;
*"match it against the topic rather than the sentence"*; *"the topics are the same ubiquitous language which the person
would use."* keel-cloud 307 (one limitation is one clause; the topics reading at the confirm) and 308 (the board by
topic, matched by mechanism, coded twice) leave their instructions' back-test here. Ten cases (`fixtures/topics/`: the
nine holdout entries and payroll's 29 Nov words) are read in three legs, each scored apart so a miss in one never hides
a miss in the next:

- `atoms`: beat 3 (`story-turn.md`) on the founder's run-on answer, then `StoryChecks.clauseFaults` and the one repair
  turn exactly as `StoryService.readTurn` runs them -> the `limits` (and the costs heard);
- `topics`: `STORY_TOPICS` on the case's expected atoms, `StoryTopics.check`, the repair turn, the fallback;
- `match`: `EXPERIENCE_READ` on each stranger's phrasing set in a short story of that person, against the board of the
  case's expected topics; `ExperienceReading.check` and its repair turn; then `EXPERIENCE_CODE` twice and a third on a
  difference, settled by `ExperienceCoding.settle` -- as `ExperienceReadings.readOne` / `code` run them.

Every request, context, check and settle is keel-cloud's own code: `evals/tools/topics_request/TopicsSeam.java`,
compiled at run time against the sibling's `build/classes/java/main` (the instructions read from the sibling at the sha
the sheet names), one JVM answering one JSON line a question. The call is spec 180's (`evals.story_reads.read_once`):
Sonnet 5.5 at medium, adaptive thinking, the `StructuredOutput` tool offered, `tool_choice` unset, 120 s.

PASS iff, on every run, every leg holds its rules (FR-3; `RULES` below); a FAIL names the case, the leg and the rule,
and nothing is scored around. `DRY=1` builds and prints every request and calls nothing. The key is
`ANTHROPIC_API_KEY` (or `KEEL_ANTHROPIC_API_KEY`) in the shell -- read into the header alone, never echoed, never
written. Money: one run of all legs at N=3 is about 400 small calls, about $6-8 at list; the run stops itself at
`--max-usd` (15 by default) and says so.
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import glob
import hashlib
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import threading
import time
from pathlib import Path

from evals import story_reads as sr
from harness import story_plan as sp
from harness.evidence import RUNS_DIR, _git_info
from stack.config import REPO_ROOT, load_config

FIXTURES = REPO_ROOT / "fixtures" / "topics"
SEAM_SOURCE = REPO_ROOT / "evals" / "tools" / "topics_request" / "TopicsSeam.java"
SEAM_CLASS = "com.keeldiscovery.cloud.application.TopicsSeam"
INSTRUCTIONS = Path("src/main/resources/keel/inference-instructions")
RESOURCES = Path("src/main/resources")
CLASSES = Path("build/classes/java/main")
JAVA_SOURCES = Path("src/main/java")
OPENAPI = Path("canon/openapi-v2.yaml")
#: The classes the seam cannot run without (307's and 308's): their absence names a cloud before 308.
NEEDED_CLASSES = ("com/keeldiscovery/cloud/application/story/StoryTopics.class",
                  "com/keeldiscovery/cloud/application/ExperienceCoding.class")
#: The instructions the three legs read (the sheet records each one's sha256), and 308's candidates instruction (read by
#: no leg here -- recorded so the sheet names the whole set 308 changed).
INSTRUCTION_FILES = ("story-turn.md", "story-topics.md", "experience-read.md", "experience-code.md",
                     "topic-candidates.md")
#: The jars keel-cloud's classes need beside them to load (the newest of each in the Gradle cache).
GRADLE_CACHE = Path.home() / ".gradle" / "caches" / "modules-2" / "files-2.1"
JARS = (("com.fasterxml.jackson.core", "jackson-annotations"), ("com.fasterxml.jackson.core", "jackson-core"),
        ("com.fasterxml.jackson.core", "jackson-databind"), ("tools.jackson.core", "jackson-core"),
        ("tools.jackson.core", "jackson-databind"), ("org.slf4j", "slf4j-api"),
        ("org.springframework", "spring-core"), ("org.springframework", "spring-beans"),
        ("org.springframework", "spring-context"))
#: The contract the cloud must carry (308's): a sibling below it is not the master this spec runs on.
CONTRACT_MIN = 114
CLOUD_ENV = "KEEL_CLOUD_DIR"

LEGS = ("atoms", "topics", "match")
RUNS = 3
THREADS = 4
TIMEOUT_S = 120
MAX_USD = 15.0
SLUG = "topics"
SHEET_NAME = "topics.md"

#: FR-3: the gate.
MAX_P90_S = 6.0          # the two confirm-time legs (the founder waits on them); the match leg's is reported only
SHARE = 0.9              # "at least 9 of 10"
NONE_SHARE = 0.8         # the other-mechanism phrasings on none
UNSURE_SHARE = 0.1       # unsure at most 1 in 10
#: FR-3: a cost said inside a limitation row -- the words of a cost as the rule names them (a wait, a delay, *takes
#: long*, *prone to errors*), beside each case's own cost atoms.
COST_MARKERS = re.compile(r"\b(wait|waits|waited|waiting|delay|delays|delayed|takes? (?:a )?long|took (?:a )?long|"
                          r"taking (?:a )?long|takes? (?:much )?longer|takes? ages|slow|slows|slowed|"
                          r"prone to errors?)\b", re.IGNORECASE)
#: The topics' repair line (`StoryService.topics`).
TOPICS_REPAIR = ". Answer again: every row in exactly one topic or in moved_to_costs, and fix only what is named."

#: FR-3's rules, by leg -- each FAIL is named by one of these.
A_COST, A_CLAUSE, A_COUNT, A_STABLE, A_RUNG, A_READ = (
    "no row holds a cost", "no row fails clauseFaults after the repair",
    "the count of rows equals rows_expected's limits in at least 9 of 10 cases a run",
    "the same split across the runs in at least 9 of 10 cases", "prose 0 and p90 <= 6 s",
    "every case read (no refusal, no call lost)")
T_CLEAN, T_GROUP, T_STABLE, T_PERSONA, T_SPOKEN, T_RUNG = (
    "StoryTopics.check clean without the fallback in every run",
    "the grouping equals topics_expected in at least 9 of 10 cases a run",
    "the same grouping across the runs in at least 9 of 10 cases",
    "the persona's language: at least 9 of 10 headings a run carry a trade word of the case and none of another's",
    "every excerpt passes the spoken-form guard", "prose 0 and p90 <= 6 s")
M_RIGHT, M_STABLE, M_COST, M_NONE, M_UNSURE, M_READ = (
    "the coded topic equals the expected one for at least 9 of 10 phrasings a run",
    "the same answer across the runs for at least 9 of 10 phrasings",
    "never a cost phrasing counted on a topic",
    "the same consequence of another mechanism lands on none in at least 8 of 10 a run",
    "unsure at most 1 in 10 phrasings a run", "every phrasing read (no call lost)")
RULES = {"atoms": (A_COST, A_CLAUSE, A_COUNT, A_STABLE, A_RUNG, A_READ),
         "topics": (T_CLEAN, T_GROUP, T_STABLE, T_PERSONA, T_SPOKEN, T_RUNG),
         "match": (M_RIGHT, M_STABLE, M_COST, M_NONE, M_UNSURE, M_READ)}


class Refused(RuntimeError):
    """A reason to stop before the first call -- printed as one sentence, exit 2."""


class SeamError(RuntimeError):
    """The seam answered an error: keel-cloud's own code refused the question (a fault of the harness or the cloud)."""


class OverBudget(RuntimeError):
    """The run reached `--max-usd`: nothing more is called."""


# ----------------------------------------------------------------------------------------------- the fixtures

def load_cases(needle: str | None = None) -> dict[str, dict]:
    """The ten cases by name (FR-1), narrowed to those whose name holds `needle`."""
    cases = {}
    for path in sorted(FIXTURES.glob("*.json")):
        if needle and needle not in path.stem:
            continue
        cases[path.stem] = json.loads(path.read_text(encoding="utf-8"))
    return cases


def limit_rows(case: dict) -> list[str]:
    return [r["text"] for r in case["founder"]["rows_expected"] if r["tag"] == "limit"]


def cost_rows(case: dict) -> list[str]:
    return [r["text"] for r in case["founder"]["rows_expected"] if r["tag"] == "cost"]


def case_spec(case: dict, *, topics: list | None = None) -> dict:
    """What the seam builds the case's story from: the person, the window, the way, the expected rows and costs, and
    (the match leg) the expected topics."""
    spec = {"person": case["person"], "window": case.get("window"), "occasion_stem": case.get("occasion_stem"),
            "act": case.get("act"), "steps": case.get("steps") or [], "limits": limit_rows(case),
            "costs": cost_rows(case)}
    if topics is not None:
        spec["topics"] = [{k: t[k] for k in ("heading", "definition", "excerpt", "rows")} for t in topics]
    return spec


def story_text(case: dict, stranger: dict) -> str:
    """FR-2: the stranger's phrasing set as a short story of that person -- the case's opening (the time and the way,
    no limitation), then the phrasing."""
    return f"{case['opening'].strip()} {stranger['says'].strip()}"


# ------------------------------------------------------------------------------------------------- the cloud

def cloud_path(arg: str | None, env) -> Path:
    if arg:
        return Path(arg).expanduser().resolve()
    if (env.get(CLOUD_ENV) or "").strip():
        return Path(env[CLOUD_ENV]).expanduser().resolve()
    return Path(load_config(validate=False).keel_cloud)


def newest_jar(group: str, artifact: str) -> Path:
    found = [Path(p) for p in glob.glob(str(GRADLE_CACHE / group / artifact / "*" / "*" / f"{artifact}-*.jar"))
             if not p.endswith(("-sources.jar", "-javadoc.jar"))]
    if not found:
        raise Refused(f"make topics refuses: no {group}:{artifact} jar under {GRADLE_CACHE} -- build keel-cloud once "
                      "(`./gradlew --offline compileJava`) so the Gradle cache holds it")
    return max(found, key=lambda p: sr._version(p.parent.parent.name))


def classes_current(keel_cloud: Path) -> Path:
    """The sibling's compiled classes, current with its sources: every class the seam needs present, and no source file
    newer than the newest class (a commit made after the build that changed no source does not make them stale)."""
    classes = keel_cloud / CLASSES
    for rel in NEEDED_CLASSES:
        if not (classes / rel).is_file():
            raise Refused(f"make topics refuses: no {classes / rel} -- the sibling is not a keel-cloud with 307 and 308 "
                          f"compiled (`./gradlew --offline compileJava` in {keel_cloud}, a read-only build)")
    newest_class = max(p.stat().st_mtime for p in classes.rglob("*.class"))
    newest_source = max((p.stat().st_mtime for p in (keel_cloud / JAVA_SOURCES).rglob("*.java")), default=0)
    if newest_source > newest_class:
        raise Refused(f"make topics refuses: a source under {keel_cloud / JAVA_SOURCES} is newer than its classes -- run "
                      f"`./gradlew --offline compileJava` in {keel_cloud} first")
    return classes


def contract_of(keel_cloud: Path) -> tuple[int | None, str | None]:
    path = keel_cloud / OPENAPI
    if not path.is_file():
        return None, None
    raw = path.read_bytes()
    m = re.search(rb"x-keel-contract: (\d+)", raw)
    return (int(m.group(1)) if m else None), hashlib.sha256(raw).hexdigest()


class Seam:
    """keel-cloud's own code behind one JVM: `seam(op, **kw)` -> the value, or `SeamError`. Thread-safe."""

    def __init__(self, keel_cloud: Path, work: Path):
        classes = classes_current(keel_cloud)
        javac, java = shutil.which("javac"), shutil.which("java")
        if not javac or not java:
            raise Refused("make topics refuses: no javac/java on PATH (JDK 21, the cloud's)")
        jars = [newest_jar(g, a) for g, a in JARS]
        cp = os.pathsep.join([str(classes), str(keel_cloud / RESOURCES)] + [str(j) for j in jars])
        out = work / "classes"
        out.mkdir(parents=True, exist_ok=True)
        done = subprocess.run([javac, "-cp", cp, "-d", str(out), str(SEAM_SOURCE)], capture_output=True, text=True,
                              timeout=180)
        if done.returncode != 0:
            raise Refused(f"make topics refuses: the seam did not compile against {classes}: "
                          f"{done.stderr.strip()[-800:]}")
        self.err = open(work / "seam.stderr.log", "w", encoding="utf-8")
        self.proc = subprocess.Popen([java, "-cp", f"{cp}{os.pathsep}{out}", SEAM_CLASS,
                                      str(keel_cloud / INSTRUCTIONS)], stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=self.err, text=True, encoding="utf-8", bufsize=1)
        self.lock = threading.Lock()
        self.jars = [str(j) for j in jars]

    def __call__(self, op: str, **kw):
        line = json.dumps({"op": op, **kw}, ensure_ascii=False)
        with self.lock:
            self.proc.stdin.write(line + "\n")
            self.proc.stdin.flush()
            answer = self.proc.stdout.readline()
        if not answer:
            raise SeamError(f"{op}: the seam closed (see seam.stderr.log)")
        data = json.loads(answer)
        if not data.get("ok"):
            raise SeamError(f"{op}: {data.get('error')}")
        return data["value"]

    def close(self):
        try:
            self.proc.stdin.close()
            self.proc.wait(timeout=10)
        except Exception:                                                  # noqa: BLE001 - closing is best effort
            self.proc.kill()
        self.err.close()


# ------------------------------------------------------------------------------------------------- the calls

class Caller:
    """The calls of one run: the request from the seam, the body in the executor's shape, `read_once`; every read
    recorded by leg (seconds, tokens, prose, errors) and the dollars held to the budget."""

    def __init__(self, seam, key: str, *, post=None, max_usd: float = MAX_USD, folder: Path | None = None):
        self.seam, self.key, self.post, self.max_usd, self.folder = seam, key, post, max_usd, folder
        self.lock = threading.Lock()
        self.calls: list[dict] = []
        self.n = 0

    def usd(self) -> float:
        with self.lock:
            return round(sum(c["usd"] for c in self.calls), 4)

    def __call__(self, leg: str, kind: str, context: dict, repair: str | None = None, *, tag: str = "") -> dict:
        if self.usd() >= self.max_usd:
            raise OverBudget(f"the run reached ${self.max_usd:.2f}; nothing more is called")
        request = self.seam("request", kind=kind, context=context, repair=repair)
        read = sr.read_once(sr.body_of(request), self.key, post=self.post, timeout_s=TIMEOUT_S)
        tin, tout = int(read.get("input_tokens") or 0), int(read.get("output_tokens") or 0)
        usd = tin * sr.USD_PER_MTOK_IN / 1e6 + tout * sr.USD_PER_MTOK_OUT / 1e6
        result = result_of(read)
        row = {"leg": leg, "kind": kind, "tag": tag, "secs": read.get("secs"), "input_tokens": tin,
               "output_tokens": tout, "usd": usd, "prose": bool(read.get("prose")), "error": read.get("error"),
               "stop": read.get("stop"), "repair": repair is not None}
        with self.lock:
            self.n += 1
            n = self.n
            self.calls.append(row)
        if self.folder is not None:
            (self.folder / f"{n:04d}-{leg}-{kind.lower()}-{re.sub(r'[^a-z0-9.-]+', '-', tag.lower())}.json").write_text(
                json.dumps({"call": row, "repair": repair, "result": result, "text": read.get("text")}, indent=1,
                           ensure_ascii=False, default=str), encoding="utf-8")
        return {"read": read, "result": result, "row": row}


def result_of(read: dict) -> dict | None:
    env = read.get("envelope")
    if isinstance(env, dict) and isinstance(env.get("result"), dict):
        return env["result"]
    return None


# ------------------------------------------------------------------------------------------------ the scoring

def _stem(word: str) -> str:
    """A word's plain stem for the persona check: lower case, the possessive and one suffix off, a final e off."""
    w = word.lower().replace("’", "'")
    w = re.sub(r"'s$", "", w)
    if w.endswith("ies") and len(w) > 4:
        w = w[:-3] + "y"
    elif w.endswith("ing") and len(w) > 5:
        w = w[:-3]
    elif w.endswith("ed") and len(w) > 4:
        w = w[:-2]
    elif w.endswith("es") and len(w) > 4:
        w = w[:-2]
    elif w.endswith("s") and not w.endswith("ss") and len(w) > 3:
        w = w[:-1]
    if w.endswith("e") and len(w) > 3:
        w = w[:-1]
    return w


def stems(text: str) -> set[str]:
    return {_stem(w) for w in re.findall(r"[A-Za-z]+(?:[-'’][A-Za-z]+)*", text or "")}


def trade_words(case: dict) -> set[str]:
    return {_stem(w) for t in case["founder"]["topics_expected"] for w in t["words"]}


def atoms_in(row: str, case: dict) -> list[int]:
    """The `rows_expected` atoms a row read holds, by the words each atom is known by (FR-3: stable by meaning, judged
    by the tags, never by wording)."""
    low = " ".join(str(row or "").lower().replace("’", "'").split())
    return [i for i, r in enumerate(case["founder"]["rows_expected"])
            if any(m.lower() in low for m in r.get("match") or [])]


def holds_cost(row: str, case: dict) -> str | None:
    """Why a limitation row holds a cost (a cost atom's words, or a wait / delay / *takes long* / *prone to errors*),
    else None."""
    rows = case["founder"]["rows_expected"]
    tagged = [rows[i]["text"] for i in atoms_in(row, case) if rows[i]["tag"] == "cost"]
    if tagged:
        return f"the cost atom '{tagged[0]}'"
    m = COST_MARKERS.search(str(row or ""))
    return f"'{m.group(0)}'" if m else None


_NUMBER_WORDS = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
                 "seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand "
                 "million billion dozen percent").split()


def spoken_faults(excerpt: str, founder_said: str) -> list[str]:
    """FR-3: the harness's Python model of the respondent-question refusals on an excerpt -- one sentence, at most 20
    words, no number the founder did not say, none of the refused characters."""
    text = " ".join(str(excerpt or "").split())
    faults = []
    if not text:
        return ["empty"]
    if len(re.findall(r"[.!?](?=\s|$)", text)) != 1 or not text.endswith((".", "?", "!")):
        faults.append("not one sentence")
    if sp.words(text) > sp.STEM_MAX_WORDS:
        faults.append(f"over {sp.STEM_MAX_WORDS} words ({sp.words(text)})")
    said = founder_said.lower()
    said_words = set(re.findall(r"[a-z]+", said))
    for digits in re.findall(r"\d+(?:[.,]\d+)?", text):
        if digits not in said:
            faults.append(f"the number {digits} the founder did not say")
    for word in re.findall(r"[a-z]+", text.lower()):
        if word in _NUMBER_WORDS and word not in said_words:
            faults.append(f"the number '{word}' the founder did not say")
    if sp.REFUSED_CHARACTERS.search(text) or re.search(r"[„«»]", text):
        faults.append("a refused character")
    return faults


def founder_said(case: dict) -> str:
    return " ".join([case["founder"]["short_answer"]] + [r["text"] for r in case["founder"]["rows_expected"]])


def _ints(value) -> list[int]:
    return [int(k) for k in (value or []) if isinstance(k, (int, float)) and not isinstance(k, bool) and k == int(k)]


# ----------------------------------------------------------------------------------------------- the atoms leg

def atoms_once(case_name: str, case: dict, run: int, seam, call) -> dict:
    """FR-2 `atoms`: beat 3 on the founder's answer, the verdict of `StoryService.readTurn`'s loop each attempt (one
    repair turn), then the rows scored: costs held, clause faults after the repair, the count, the split by atom."""
    context = seam("turn_context", case=case_spec(case), words=case["founder"]["short_answer"])
    repair, result, verdicts, secs, error = None, None, [], [], None
    for attempt in (1, 2):
        got = call("atoms", "TURN", context, repair, tag=f"{case_name}-r{run}-a{attempt}")
        secs.append(got["row"]["secs"])
        if got["result"] is None:
            error = got["row"]["error"] or "no result read"
            break
        result = got["result"]
        verdict = seam("turn_verdict", context=context, result=result, attempt=attempt)
        verdicts.append(verdict)
        if verdict.get("done") or verdict.get("refused"):
            break
        repair = verdict.get("repair")
    if verdicts and verdicts[-1].get("refused"):
        error = "the cloud refuses the founder after its repair turn (a slot still missing)"
    if verdicts and verdicts[-1].get("returned"):
        error = f"the reading asked instead of reading: {str((result or {}).get('ask'))[:120]}"
    limits = [str(x).strip() for x in (result or {}).get("limits") or [] if str(x).strip()]
    heard = (result or {}).get("heard") or {}
    costs = [str(x) for x in ((result or {}).get("costs") or heard.get("costs") or
                              ([heard["cost"]] if heard.get("cost") else []))]
    rows = case["founder"]["rows_expected"]
    n_limits = len(limit_rows(case))
    per_row = []
    for row in limits:
        ids = atoms_in(row, case)
        per_row.append({"row": row, "atoms": [i for i in ids if rows[i]["tag"] == "limit"],
                        "cost": holds_cost(row, case)})
    clause = seam("clause_faults", limits=limits, agreed=[]) if limits else []
    # a row holding no atom is -1 (never a str beside the ints: sorted together)
    split = sorted(tuple(r["atoms"]) or (-1,) for r in per_row)
    return {"leg": "atoms", "case": case_name, "run": run, "secs": secs, "error": error,
            "repaired": len(verdicts) > 1, "first_faults": (verdicts[0].get("clauses") or []) if verdicts else [],
            "limits": limits, "costs": costs, "rows": per_row, "clause_faults": clause,
            "count": len(limits), "count_want": n_limits, "count_ok": error is None and len(limits) == n_limits,
            "cost_rows": [r for r in per_row if r["cost"]], "split": [list(s) for s in split],
            "fused": [r["row"] for r in per_row if len(r["atoms"]) > 1],
            "unmatched": [r["row"] for r in per_row if not r["atoms"]]}


# ----------------------------------------------------------------------------------------------- the topics leg

def topics_once(case_name: str, case: dict, run: int, seam, call, others: dict[str, set]) -> dict:
    """FR-2 `topics`: `STORY_TOPICS` on the expected atoms as `StoryService.topics` runs it -- the check, one repair
    turn, the fallback -- then the grouping, the headings' language and the excerpts' spoken form."""
    spec = case_spec(case)
    limits = spec["limits"]
    context = seam("topics_context", case=spec)
    repair, used, faults, secs, repaired = None, None, ["the reading could not be had"], [], 0
    for attempt in (1, 2):
        got = call("topics", "STORY_TOPICS", context, repair, tag=f"{case_name}-r{run}-a{attempt}")
        secs.append(got["row"]["secs"])
        if got["result"] is None:
            faults = [f"the reading could not be had: {got['row']['error'] or 'no result'}"]
            break
        faults = seam("topics_check", result=got["result"], limits=len(limits))
        if not faults:
            used, repaired = got["result"], attempt - 1
            break
        repair = "REFUSED: " + "; ".join(faults) + TOPICS_REPAIR
    fallback = used is None
    read = seam("topics_read", result=used) if used else {"topics": seam("topics_fallback", limits=limits),
                                                          "moved": []}
    topics, moved = read["topics"], read["moved"]
    grouping = sorted(sorted(t["rows"]) for t in topics)
    want = sorted(sorted(t["rows"]) for t in case["founder"]["topics_expected"])
    own = trade_words(case)
    foreign = set().union(*[w for name, w in others.items() if name != case_name]) - own if others else set()
    said = founder_said(case)
    headings = []
    for t in topics:
        words = stems(t.get("heading") or "")
        headings.append({"heading": t.get("heading"), "own": sorted(words & own), "foreign": sorted(words & foreign),
                         "ok": bool(words & own) and not (words & foreign)})
    excerpts = [{"excerpt": t.get("excerpt"), "faults": spoken_faults(t.get("excerpt"), said)} for t in topics]
    return {"leg": "topics", "case": case_name, "run": run, "secs": secs, "fallback": fallback,
            "faults": [] if not fallback else faults, "repaired": repaired, "topics": topics, "moved": moved,
            "grouping": grouping, "grouping_want": want, "grouping_ok": not fallback and not moved and grouping == want,
            "headings": headings, "excerpts": excerpts, "error": None}


# ------------------------------------------------------------------------------------------------ the match leg

def match_once(case_name: str, case: dict, index: int, run: int, seam, call) -> dict:
    """FR-2 `match`: one stranger's story read against the board of the case's expected topics, as
    `ExperienceReadings.readOne` and `code` run it -- the read, its one repair turn, the atoms coded a second time, a
    third coding on the atoms that differ, `ExperienceCoding.settle` -- and the coded topics scored."""
    stranger = case["strangers"][index]
    spec = case_spec(case, topics=case["founder"]["topics_expected"])
    tag = f"{case_name}-s{index}-r{run}"
    context = seam("read_context", case=spec, text=story_text(case, stranger))
    secs = []
    got = call("match", "EXPERIENCE_READ", context, None, tag=tag + "-read")
    secs.append(got["row"]["secs"])
    out = {"leg": "match", "case": case_name, "index": index, "run": run, "says": stranger["says"],
           "expect": stranger["expect"], "kind": stranger.get("kind"), "error": None}
    result = got["result"]
    if result is None:
        return out | {"secs": secs, "error": got["row"]["error"] or "no result read"}
    problems = seam("read_check", case=spec, result=result)
    if problems:
        again = call("match", "EXPERIENCE_READ", context, "REFUSED: " + "; ".join(problems), tag=tag + "-reread")
        secs.append(again["row"]["secs"])
        if again["result"] is not None:
            still = seam("read_check", case=spec, result=again["result"])
            if len(still) <= len(problems):
                result, problems = again["result"], still
    first = {"limits_hit": _ints(result.get("limits_hit")), "hits": result.get("hits"),
             "own_limits": result.get("own_limits"), "pain": result.get("pain")}
    atoms = seam("code_atoms", case=spec, result=result)
    votes, third, second, coded = {}, None, None, None
    if atoms:
        sec = call("match", "EXPERIENCE_CODE", seam("code_context", case=spec, atoms=atoms), None, tag=tag + "-code2")
        secs.append(sec["row"]["secs"])
        second = sec["result"]
        if second is not None and not seam("code_check", case=spec, result=second, atoms=atoms):
            diff = seam("code_differing", case=spec, result=result, second=second)
            votes = diff["votes"]
            if diff["differing"]:
                thr = call("match", "EXPERIENCE_CODE", seam("code_context", case=spec, atoms=diff["differing"]), None,
                           tag=tag + "-code3")
                secs.append(thr["row"]["secs"])
                if thr["result"] is not None and not seam("code_check", case=spec, result=thr["result"],
                                                          atoms=diff["differing"]):
                    third = thr["result"]
            coded = seam("code_settle", case=spec, result=result, second=second, third=third)
            coded["second_stood"] = True
        else:
            second = None
    if coded is None:
        # no atom, or the second coding not had / out of shape: the first read stands (ExperienceReadings.code)
        topics_n = len(case["founder"]["topics_expected"])
        coded = {"limits_hit": [k for k in first["limits_hit"] if 0 <= k < topics_n],
                 "own_limits": list(first["own_limits"] or [])[:4], "unsure": [], "atoms": len(atoms),
                 "agreed": 0, "third": 0, "unsure_n": 0, "second_stood": False}
    agreed = sum(1 for a in atoms if votes.get(str(a["n"])) == a["first"])
    coded_set = sorted(set(_ints(coded.get("limits_hit"))))
    expect = stranger["expect"]
    right = coded_set == [expect] if isinstance(expect, int) else coded_set == []
    return out | {"secs": secs, "problems": problems, "first": first, "atoms": atoms, "coded": coded,
                  "coded_set": coded_set, "right": right, "cost_on_topic": expect == "cost" and bool(coded_set),
                  "unsure": bool(coded.get("unsure")), "agreed": agreed, "atoms_n": len(atoms),
                  "second_had": second is not None, "third_had": third is not None,
                  "key": json.dumps(coded_set) + ("u" if coded.get("unsure") else "")}


# ----------------------------------------------------------------------------------------------- the verdict

def rung(calls: list[dict], leg: str) -> dict:
    rows = [c for c in calls if c["leg"] == leg]
    secs = sorted(float(c["secs"] or 0) for c in rows)
    n = len(secs)
    return {"n": n, "p50": round(statistics.median(secs), 1) if secs else 0.0,
            "p90": round(secs[int(0.9 * (n - 1))], 1) if secs else 0.0, "max": round(secs[-1], 1) if secs else 0.0,
            "prose": sum(1 for c in rows if c["prose"]), "errors": sum(1 for c in rows if c["error"]),
            "repairs": sum(1 for c in rows if c["repair"]),
            "usd": round(sum(c["usd"] for c in rows), 2),
            "tokens_in": sum(c["input_tokens"] for c in rows), "tokens_out": sum(c["output_tokens"] for c in rows)}


def _share(ok: int, n: int) -> float:
    return ok / n if n else 1.0


def _runs(rows: list[dict]) -> list[int]:
    return sorted({r["run"] for r in rows})


def verdict(rows: list[dict], calls: list[dict], legs: tuple[str, ...], runs: int) -> dict:
    """FR-3: per leg, every rule with its numbers and its breaks (each naming the case and the run), and the verdict."""
    out: dict = {"legs": {}, "reasons": []}
    for leg in legs:
        mine = [r for r in rows if r["leg"] == leg]
        r = rung(calls, leg)
        checks: dict[str, dict] = {}
        if leg == "atoms":
            checks[A_READ] = _hold([f"{x['case']} r{x['run']}: {x['error']}" for x in mine if x["error"]])
            checks[A_COST] = _hold([f"{x['case']} r{x['run']}: row '{c['row']}' holds {c['cost']}" for x in mine
                                    for c in x["cost_rows"]], counted=sum(len(x["cost_rows"]) for x in mine),
                                   of=sum(len(x["limits"]) for x in mine), what="rows holding a cost")
            checks[A_CLAUSE] = _hold([f"{x['case']} r{x['run']}: {f}" for x in mine for f in x["clause_faults"]],
                                     counted=sum(len(x["clause_faults"]) for x in mine), what="clause faults")
            checks[A_COUNT] = _per_run(mine, "count_ok", SHARE,
                                       lambda x: f"{x['case']} r{x['run']}: {x['count']} rows, {x['count_want']} expected")
            checks[A_STABLE] = _stable(mine, lambda x: json.dumps(x["split"]), runs)
            checks[A_RUNG] = _rung_rule(r)
        elif leg == "topics":
            checks[T_CLEAN] = _hold([f"{x['case']} r{x['run']}: fell back ({'; '.join(x['faults'])[:200]})"
                                     for x in mine if x["fallback"]], counted=sum(1 for x in mine if x["fallback"]),
                                    of=len(mine), what="fallbacks")
            checks[T_GROUP] = _per_run(mine, "grouping_ok", SHARE,
                                       lambda x: f"{x['case']} r{x['run']}: {x['grouping']}"
                                                 f"{' moved ' + str(x['moved']) if x['moved'] else ''}, "
                                                 f"expected {x['grouping_want']}")
            checks[T_STABLE] = _stable(mine, lambda x: json.dumps([x["grouping"], x["moved"]]), runs)
            heads = [dict(h, case=x["case"], run=x["run"]) for x in mine for h in x["headings"]]
            checks[T_PERSONA] = _per_run(heads, "ok", SHARE,
                                         lambda h: f"{h['case']} r{h['run']}: '{h['heading']}'"
                                                   + (f" holds {h['foreign']} of another case" if h["foreign"]
                                                      else " holds no trade word of the case"))
            checks[T_SPOKEN] = _hold([f"{x['case']} r{x['run']}: '{e['excerpt']}' -- {'; '.join(e['faults'])}"
                                      for x in mine for e in x["excerpts"] if e["faults"]],
                                     counted=sum(1 for x in mine for e in x["excerpts"] if e["faults"]),
                                     of=sum(len(x["excerpts"]) for x in mine), what="excerpts refused")
            checks[T_RUNG] = _rung_rule(r)
        else:
            checks[M_READ] = _hold([f"{x['case']} s{x['index']} r{x['run']}: {x['error']}" for x in mine
                                    if x["error"]])
            read = [x for x in mine if not x["error"]]
            checks[M_RIGHT] = _per_run(read, "right", SHARE, _match_miss, total=mine)
            checks[M_STABLE] = _stable(read, lambda x: x["key"], runs, key=lambda x: (x["case"], x["index"]))
            checks[M_COST] = _hold([_match_miss(x) for x in read if x["cost_on_topic"]],
                                   counted=sum(1 for x in read if x["cost_on_topic"]),
                                   of=sum(1 for x in read if x["expect"] == "cost"), what="cost phrasings on a topic")
            others = [x for x in read if x.get("kind") == "other-mechanism"]
            checks[M_NONE] = _per_run(others, "right", NONE_SHARE, _match_miss)
            checks[M_UNSURE] = _per_run(read, "unsure", UNSURE_SHARE, _match_miss, at_most=True)
            atoms_n = sum(x.get("atoms_n", 0) for x in read if x.get("second_had"))
            agreed = sum(x.get("agreed", 0) for x in read if x.get("second_had"))
            r["agreement"] = f"{agreed}/{atoms_n}"
            r["thirds"] = sum(1 for x in read if x.get("third_had"))
        held = all(c["ok"] for c in checks.values())
        out["legs"][leg] = {"rung": r, "checks": checks, "pass": held}
        for rule, c in checks.items():
            if not c["ok"]:
                out["reasons"].append(f"{leg}: {rule} -- " + ("; ".join(c["breaks"][:6]) or c["line"])
                                      + (f" (+{len(c['breaks']) - 6} more)" if len(c["breaks"]) > 6 else ""))
    out["pass"] = bool(out["legs"]) and not out["reasons"]
    return out


def _hold(breaks: list[str], *, counted: int | None = None, of: int | None = None, what: str = "breaks") -> dict:
    n = len(breaks) if counted is None else counted
    line = f"{n} {what}" + (f" of {of}" if of is not None else "")
    return {"ok": not breaks, "line": line, "breaks": breaks}


def _per_run(rows: list[dict], field: str, share: float, miss, *, at_most: bool = False,
             total: list[dict] | None = None) -> dict:
    """A share held on EVERY run (FR-3, *PASS iff, on every run*): per run the count of `field` over the run's rows."""
    lines, ok, breaks = [], True, []
    for run in _runs(total if total is not None else rows):
        mine = [r for r in rows if r["run"] == run]
        n = len(mine) if total is None else len([r for r in total if r["run"] == run])
        hit = sum(1 for r in mine if r.get(field))
        held = (_share(hit, n) <= share) if at_most else (_share(hit, n) >= share)
        ok = ok and held
        lines.append(f"r{run} {hit}/{n}")
        if at_most:
            breaks += [miss(r) for r in mine if r.get(field)] if not held else []
        else:
            breaks += [miss(r) for r in mine if not r.get(field)] if not held else []
    misses = [miss(r) for r in rows if (r.get(field) if at_most else not r.get(field))]
    return {"ok": ok, "line": ", ".join(lines) or "nothing read", "breaks": breaks, "misses": misses}


def _stable(rows: list[dict], key_of, runs: int, *, key=lambda x: x["case"]) -> dict:
    groups: dict = {}
    for r in rows:
        groups.setdefault(key(r), {})[r["run"]] = key_of(r)
    items = sorted(groups.items(), key=lambda kv: str(kv[0]))
    stable = [k for k, by in items if len(set(by.values())) == 1 and len(by) == runs]
    n = len(items)
    held = _share(len(stable), n) >= SHARE
    unstable = [f"{k if isinstance(k, str) else ' s'.join(map(str, k))}: " +
                " / ".join(f"r{run} {v}" for run, v in sorted(by.items())) for k, by in items if k not in stable]
    return {"ok": held, "line": f"{len(stable)}/{n}" + ("" if runs > 1 else " (one run: nothing to compare)"),
            "breaks": unstable if not held else [], "misses": unstable}


def _rung_rule(r: dict) -> dict:
    breaks = []
    if r["prose"]:
        breaks.append(f"prose {r['prose']}")
    if r["n"] and r["p90"] > MAX_P90_S:
        breaks.append(f"p90 {r['p90']} s over {MAX_P90_S:.0f} s")
    return {"ok": not breaks, "line": f"prose {r['prose']}, p90 {r['p90']} s", "breaks": breaks}


def _match_miss(x: dict) -> str:
    want = x["expect"]
    got = x.get("coded_set")
    own = (x.get("coded") or {}).get("own_limits")
    return (f"{x['case']} s{x['index']} r{x['run']} ({x.get('kind')}): expected {want}, coded {got}"
            + (f", own {own}" if own else "") + (" UNSURE" if x.get("unsure") else "")
            + f" -- \"{_cell(x.get('says'), 70)}\"")


# ------------------------------------------------------------------------------------------------- the sheet

def _cell(text, n: int = 90) -> str:
    s = " ".join(str("" if text is None else text).split()).replace("|", "\\|")
    return s if len(s) <= n else s[: n - 1] + "…"


def sheet_markdown(meta: dict, rows: list[dict], v: dict) -> str:
    out = [f"# The topics back-test -- spec 181 (keel-cloud 307 / 308), {meta.get('started')}", "",
           f"keel-cloud `{meta.get('cloud')}`{' (dirty)' if meta.get('cloud_dirty') else ''} at `{meta.get('cloud_path')}` "
           f"(contract {meta.get('contract')}, `canon/openapi-v2.yaml` sha256 `{meta.get('openapi_sha')}`), "
           f"keel-e2e-eval `{meta.get('eval')}`; {meta.get('cases')} cases, legs {', '.join(meta.get('legs') or [])}, "
           f"N={meta.get('runs')} on `{sr.MODEL}` at `{sr.EFFORT}` through the Messages API in the executor's shape "
           f"(StructuredOutput offered, tool_choice unset, adaptive thinking, {TIMEOUT_S} s); {meta.get('seconds')} s; "
           f"bundle `{meta.get('bundle')}`.", "",
           "The instructions as read (sha256, first 16): " + ", ".join(f"`{k}` `{s}`" for k, s in
                                                                       (meta.get("instructions") or {}).items()) + ".",
           "", "Corrections to the fixtures' expectations before this run: " + (meta.get("corrections") or "none") + ".",
           ""]
    if meta.get("dry"):
        out += ["**DRY: every request built and printed, nothing called, nothing paid.**", ""]
        return "\n".join(out) + "\n"
    if meta.get("stopped"):
        out += [f"**STOPPED: {meta['stopped']} -- the sheet holds what was read before the stop.**", ""]
    out += ["## Verdict", "", f"- **{'PASS' if v['pass'] else 'FAIL'}**"
            + ("" if v["pass"] else " -- every break below names the case, the leg and the rule"),
            f"- cost: {meta.get('input_tokens')} in / {meta.get('output_tokens')} out over {meta.get('calls')} calls, "
            f"about ${meta.get('usd')} at list", ""]
    for leg, data in v["legs"].items():
        r = data["rung"]
        out += [f"### {leg} -- {'PASS' if data['pass'] else 'FAIL'}", "",
                f"- rung: n={r['n']} calls, p50={r['p50']} s, p90={r['p90']} s, max={r['max']} s, prose={r['prose']}, "
                f"errors={r['errors']}, repair turns={r['repairs']}, ${r['usd']}"
                + (f"; first-and-second coding agreement {r['agreement']} atoms (no bar: the baseline), third "
                   f"codings {r['thirds']}" if leg == "match" else "")
                + (" (timings reported only on this leg)" if leg == "match" else "")]
        for rule, c in data["checks"].items():
            out.append(f"- {'held' if c['ok'] else '**BROKEN**'} -- {rule}: {c['line']}")
            shown = c["breaks"] or [m for m in c.get("misses") or []]
            for b in shown[:40]:
                out.append(f"  - {'' if c['ok'] else 'FAIL '}{b}")
        out.append("")
    out += _rows_atoms([r for r in rows if r["leg"] == "atoms"])
    out += _rows_topics([r for r in rows if r["leg"] == "topics"])
    out += _rows_match([r for r in rows if r["leg"] == "match"])
    return "\n".join(out) + "\n"


def _rows_atoms(rows: list[dict]) -> list[str]:
    if not rows:
        return []
    out = ["## atoms -- every case, every run", "",
           "The rows read after the repair turn, each with the atoms of `rows_expected` it holds (`?` / `-1` none, two = fused) "
           "and any cost it holds; the costs heard; the clause faults (code's, after the repair).", "",
           "| case | run | s | rows / want | repaired | rows read (atoms) | costs heard | faults |", "|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["case"], r["run"])):
        read = "; ".join(f"{_cell(x['row'], 80)} {x['atoms'] or '?'}" + (f" COST {x['cost']}" if x["cost"] else "")
                         for x in r["rows"]) or "—"
        faults = "; ".join(_cell(f, 60) for f in r["clause_faults"]) + (f" ERROR {r['error']}" if r["error"] else "")
        out.append(f"| `{r['case']}` | {r['run']} | {'+'.join(str(s) for s in r['secs'])} | {r['count']} / "
                   f"{r['count_want']} | {'yes' if r['repaired'] else ''} | {read} | "
                   f"{_cell('; '.join(r['costs']), 120)} | {faults} |")
    return out + [""]


def _rows_topics(rows: list[dict]) -> list[str]:
    if not rows:
        return []
    out = ["## topics -- every case, every run", "",
           "| case | run | s | grouping / expected | moved | fallback | headings (trade words) | excerpts refused |",
           "|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["case"], r["run"])):
        heads = "; ".join(f"{_cell(h['heading'], 50)} {h['own'] or ''}{' FOREIGN ' + str(h['foreign']) if h['foreign'] else ''}"
                          for h in r["headings"])
        refused = "; ".join(f"{_cell(e['excerpt'], 60)} ({', '.join(e['faults'])})" for e in r["excerpts"] if e["faults"])
        out.append(f"| `{r['case']}` | {r['run']} | {'+'.join(str(s) for s in r['secs'])} | {r['grouping']} / "
                   f"{r['grouping_want']} | {r['moved'] or ''} | {'YES' if r['fallback'] else ''} | {heads} | {refused} |")
    return out + [""]


def _rows_match(rows: list[dict]) -> list[str]:
    if not rows:
        return []
    out = ["## match -- every phrasing, every run", "",
           "`expect`: the topic's index, `none` (the same consequence of another mechanism, or their own) or `cost`. "
           "`read` the first read's `limits_hit` / own; `coded` the settled topics after the two (or three) codings.", "",
           "| case | s | run | kind | expect | read hit / own | atoms (agreed) | coded | unsure | right | says |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["case"], r["index"], r["run"])):
        if r.get("error"):
            out.append(f"| `{r['case']}` | {r['index']} | {r['run']} | {r['kind']} | {r['expect']} | ERROR "
                       f"{_cell(r['error'], 60)} | | | | no | {_cell(r['says'], 60)} |")
            continue
        first = r["first"]
        out.append(f"| `{r['case']}` | {r['index']} | {r['run']} | {r['kind']} | {r['expect']} | "
                   f"{first['limits_hit']} / {_cell(first['own_limits'], 50)} | {r['atoms_n']} ({r['agreed']}) | "
                   f"{r['coded_set']} {_cell(r['coded'].get('own_limits') or '', 40)} | "
                   f"{'yes' if r['unsure'] else ''} | {'yes' if r['right'] else '**no**'} | {_cell(r['says'], 60)} |")
    return out + [""]


# ------------------------------------------------------------------------------------------------------ the run

def main(argv=None, *, post=None, env=None, seam_factory=None) -> int:
    parser = argparse.ArgumentParser(description="spec 181: the topics back-test")
    parser.add_argument("--k", default=None, help="a case needle")
    parser.add_argument("--n", type=int, default=RUNS, help="runs per case")
    parser.add_argument("--leg", default="all", choices=("all",) + LEGS, help="the leg(s) to run")
    parser.add_argument("--dry-run", action="store_true", help="build and print every request, call nothing")
    parser.add_argument("--cloud", default=None, help=f"the keel-cloud checkout (else ${CLOUD_ENV}, else stack.toml)")
    parser.add_argument("--max-usd", type=float, default=MAX_USD, help="stop calling at this many dollars")
    parser.add_argument("--out", default=None, help="the run folder (default runs/<stamp>-topics)")
    args = parser.parse_args(argv)
    env = os.environ if env is None else env
    try:
        return _run(args, post=post, env=env, seam_factory=seam_factory)
    except Refused as exc:
        print(str(exc), file=sys.stderr)
        return 2


def _run(args, *, post, env, seam_factory) -> int:
    keel_cloud = cloud_path(args.cloud, env)
    cases = load_cases(args.k)
    if not cases:
        raise Refused(f"make topics refuses: no case in {FIXTURES} holds {args.k!r}")
    legs = LEGS if args.leg == "all" else (args.leg,)
    key = next(((env.get(name) or "").strip() for name in sr.KEY_NAMES if (env.get(name) or "").strip()), "")
    if not args.dry_run and not key:
        raise Refused(f"make topics refuses: none of {', '.join(sr.KEY_NAMES)} is set in this shell -- "
                      "`ANTHROPIC_API_KEY=$(security find-generic-password -s keel-anthropic-api-key -w) make topics` "
                      "(inline, never echoed); DRY=1 builds the requests and calls nothing")
    contract, openapi_sha = contract_of(keel_cloud)
    if seam_factory is None and (contract is None or contract < CONTRACT_MIN):
        raise Refused(f"make topics refuses: {keel_cloud} carries contract {contract}, not {CONTRACT_MIN} or later -- "
                      f"the cloud master with 307 and 308 (`CLOUD=` or ${CLOUD_ENV} names it)")
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    bundle = Path(args.out) if args.out else RUNS_DIR / f"{stamp}-{SLUG}"
    bundle.mkdir(parents=True, exist_ok=bool(args.out))
    started = time.monotonic()
    cloud = _git_info(keel_cloud)
    instructions = {}
    for name in INSTRUCTION_FILES:
        path = keel_cloud / INSTRUCTIONS / name
        instructions[name] = hashlib.sha256(path.read_bytes()).hexdigest()[:16] if path.is_file() else "missing"
    all_cases = load_cases()
    others = {name: trade_words(c) for name, c in all_cases.items()}
    meta = {"started": stamp, "cloud": str(cloud.get("commit") or "unknown")[:8], "cloud_dirty": cloud.get("dirty"),
            "cloud_path": str(keel_cloud), "eval": str((_git_info(REPO_ROOT).get("commit") or "unknown"))[:7],
            "contract": contract, "openapi_sha": openapi_sha, "instructions": instructions,
            "cases": len(cases), "legs": list(legs), "runs": args.n, "bundle": str(bundle), "dry": args.dry_run,
            "corrections": None}
    seam = seam_factory() if seam_factory else Seam(keel_cloud, bundle / "work")
    try:
        if args.dry_run:
            return _dry(seam, cases, legs, bundle, meta, started)
        (bundle / "calls").mkdir(exist_ok=True)
        caller = Caller(seam, key, post=post, max_usd=args.max_usd, folder=bundle / "calls")
        rows = _legs(seam, caller, cases, legs, args.n, others, meta)
    finally:
        if not seam_factory:
            seam.close()
    meta["seconds"] = round(time.monotonic() - started)
    meta["calls"] = len(caller.calls)
    meta["input_tokens"] = sum(c["input_tokens"] for c in caller.calls)
    meta["output_tokens"] = sum(c["output_tokens"] for c in caller.calls)
    meta["usd"] = round(caller.usd(), 2)
    v = verdict(rows, caller.calls, legs, args.n)
    if meta.get("stopped"):
        v["pass"] = False
        v["reasons"].insert(0, f"stopped: {meta['stopped']}")
    (bundle / SHEET_NAME).write_text(sheet_markdown(meta, rows, v), encoding="utf-8")
    (bundle / "verdict.json").write_text(json.dumps({"meta": meta, "verdict": v, "rows": rows}, indent=1,
                                                    ensure_ascii=False, default=str), encoding="utf-8")
    print(f"\n=== {'PASS' if v['pass'] else 'FAIL'} -- ${meta['usd']} over {meta['calls']} calls in {meta['seconds']} s")
    for leg, data in v["legs"].items():
        r = data["rung"]
        print(f"{leg}: {'PASS' if data['pass'] else 'FAIL'} (n={r['n']} p50={r['p50']} p90={r['p90']} prose={r['prose']})")
        for rule, c in data["checks"].items():
            print(f"  {'ok ' if c['ok'] else 'BROKEN'} {rule}: {c['line']}")
    print(f"sheet: {bundle / SHEET_NAME}")
    return 0 if v["pass"] else 1


def _jobs(cases: dict, legs: tuple, runs: int) -> list[tuple]:
    jobs = []
    for leg in legs:
        for name, case in cases.items():
            for run in range(1, runs + 1):
                if leg == "match":
                    jobs += [(leg, name, i, run) for i in range(len(case["strangers"]))]
                else:
                    jobs.append((leg, name, None, run))
    return jobs


def _legs(seam, caller, cases, legs, runs, others, meta) -> list[dict]:
    rows: list[dict] = []
    stop = threading.Event()

    def one(job):
        leg, name, index, run = job
        if stop.is_set():
            return None
        try:
            if leg == "atoms":
                return atoms_once(name, cases[name], run, seam, caller)
            if leg == "topics":
                return topics_once(name, cases[name], run, seam, caller, others)
            return match_once(name, cases[name], index, run, seam, caller)
        except OverBudget as exc:
            stop.set()
            meta["stopped"] = str(exc)
            return None
        except Exception as exc:                                         # noqa: BLE001 - a row in error, never a crash
            base = {"leg": leg, "case": name, "run": run, "secs": [],
                    "error": f"seam: {exc}" if isinstance(exc, SeamError) else f"{type(exc).__name__}: {exc}"}
            if leg == "atoms":
                return base | {"limits": [], "costs": [], "rows": [], "clause_faults": [], "count": 0,
                               "count_want": len(limit_rows(cases[name])), "count_ok": False, "cost_rows": [],
                               "split": [], "fused": [], "unmatched": [], "repaired": False, "first_faults": []}
            if leg == "topics":
                return base | {"fallback": True, "faults": [str(exc)], "repaired": 0, "topics": [], "moved": [],
                               "grouping": [], "grouping_want": [], "grouping_ok": False, "headings": [],
                               "excerpts": []}
            s = cases[name]["strangers"][index]
            return base | {"index": index, "says": s["says"], "expect": s["expect"], "kind": s.get("kind")}

    for leg in legs:
        with cf.ThreadPoolExecutor(THREADS) as pool:
            for row in pool.map(one, [j for j in _jobs(cases, legs, runs) if j[0] == leg]):
                if row is None:
                    continue
                rows.append(row)
                _progress(row)
        if stop.is_set():
            break
    return rows


def _progress(row: dict) -> None:
    if row["leg"] == "atoms":
        said = f"{row['count']}/{row['count_want']} rows, cost rows {len(row['cost_rows'])}, faults {len(row['clause_faults'])}"
    elif row["leg"] == "topics":
        said = f"{row['grouping']} vs {row['grouping_want']}{' FALLBACK' if row['fallback'] else ''}"
    else:
        said = f"s{row['index']} expect {row['expect']} coded {row.get('coded_set')} {'ok' if row.get('right') else 'MISS'}"
    print(f"{row['leg']:<6} {row['case']:<14} r{row['run']} {said}{' ERROR ' + str(row['error'])[:100] if row.get('error') else ''}",
          flush=True)


def _dry(seam, cases, legs, bundle, meta, started) -> int:
    (bundle / "requests").mkdir(exist_ok=True)
    built = 0
    for leg in legs:
        for name, case in cases.items():
            asks = []
            if leg == "atoms":
                asks.append(("TURN", seam("turn_context", case=case_spec(case), words=case["founder"]["short_answer"]),
                             name))
            elif leg == "topics":
                asks.append(("STORY_TOPICS", seam("topics_context", case=case_spec(case)), name))
            else:
                spec = case_spec(case, topics=case["founder"]["topics_expected"])
                for i, s in enumerate(case["strangers"]):
                    asks.append(("EXPERIENCE_READ", seam("read_context", case=spec, text=story_text(case, s)),
                                 f"{name}-s{i}"))
                    # the coding's shape: its real atoms come from the read; here the phrasing stands in as one atom
                    asks.append(("EXPERIENCE_CODE", seam("code_context", case=spec,
                                                         atoms=[{"n": 0, "words": s["says"], "first": -1}]),
                                 f"{name}-s{i}-code-shape"))
            for kind, context, tag in asks:
                request = seam("request", kind=kind, context=context, repair=None)
                body = sr.body_of(request)
                (bundle / "requests" / f"{leg}-{tag}-{kind.lower()}.json").write_text(
                    json.dumps(body, indent=1, ensure_ascii=False), encoding="utf-8")
                print(f"\n=== {leg} {tag} {kind}: DRY, nothing called -- the request as the cloud sends it")
                print(json.dumps(body, indent=1, ensure_ascii=False))
                built += 1
    meta["seconds"] = round(time.monotonic() - started)
    (bundle / SHEET_NAME).write_text(sheet_markdown(meta, [], {"legs": {}, "pass": False, "reasons": []}),
                                     encoding="utf-8")
    print(f"\nDRY: {built} requests built and printed, nothing called; sheet {bundle / SHEET_NAME}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
