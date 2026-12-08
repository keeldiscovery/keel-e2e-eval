"""Spec 183 (FR-3, FR-5, FR-6): the story rules at instruction level -- `make story-rules`.

The founder, 2026-12-07 ~22:00 ET: *"can you write some test cases for this? You don't have to test through UI, but
through the instruction set to see that this is happening."* -- on his Transload board (`fixtures/story-rules/`).

Per case per run: round one -- the story read by keel-cloud's REAL `EXPERIENCE_READ` request (built by the cloud's own
classes through `evals/tools/story_rules/StoryRulesSeam.java`) on Sonnet 5.5 at medium, then the plan keel-cloud 349
would make (`harness/story_plan_349.py`, held to the cloud's own `StoryFollowUps.plan` through the seam); where the plan
is the way alone and the case scripts an answer, round two on the story with the answer on a new line and the way's
follow-up asked; then `INTERPRET` on the words told, on Haiku 5.5 at medium (the `reading` class, routing v17). Each
run is held to the case's expectation and the rules; the sheet gives every case's pass rate over the runs, and for a
failing run the fields that differed and the questions composed.

`DRY=1` builds and prints every request and calls nothing. The key is `KEEL_ANTHROPIC_API_KEY` or `ANTHROPIC_API_KEY`
in the shell -- read into the header alone, never echoed, never written. Money: one run (16 cases x 3) is 105 calls,
about $1.50-2.50 at list; nothing else here is paid.
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

from evals import story_reads as sr
from evals import topics as tp
from harness import story_plan_349 as sp
from harness.evidence import RUNS_DIR, _git_info
from stack.config import REPO_ROOT

FIXTURES = REPO_ROOT / "fixtures" / "story-rules"
BOARD = FIXTURES / "transload.json"
CASES = FIXTURES / "cases.json"
SEAM_SOURCE = REPO_ROOT / "evals" / "tools" / "story_rules" / "StoryRulesSeam.java"
SEAM_CLASS = "com.keeldiscovery.cloud.application.StoryRulesSeam"
INSTRUCTIONS = Path("src/main/resources/keel/inference-instructions")
INSTRUCTION_FILES = ("experience-read.md", "interpret.md")
PLAN_CLASS = Path("build/classes/java/main/com/keeldiscovery/cloud/application/StoryFollowUps.class")
#: keel-cloud 349's contract.
CONTRACT_MIN = 133
CLOUD_ENV = "KEEL_CLOUD_DIR"

#: The rungs (FR-3): EXPERIENCE_READ on `Rung.STANDARD_MEDIUM` (routing v17 claude standard), INTERPRET on the
#: `reading` class (light: Haiku 5.5, efforts.claude.light medium).
READ_MODEL, INTERPRET_MODEL, EFFORT = "claude-sonnet-5-5", "claude-haiku-5-5", "medium"
#: List prices per million tokens (input, output).
PRICES = {READ_MODEL: (2.0, 10.0), INTERPRET_MODEL: (0.10, 0.50)}
RUNS = 3
THREADS = 4
TIMEOUT_S = 120
SLUG = "story-rules"
SHEET_NAME = "story-rules.md"
KEY_NAMES = ("KEEL_ANTHROPIC_API_KEY", "ANTHROPIC_API_KEY")
ANCHORED, GUESSED = "ANCHORED", "GUESSED"

#: FR-5: the rules, by name.
R_NO_BOARD_ON_OTHER_WAY = "never a board limitation, nor the board's cost, on another way"
R_WAY_ALONE = "the way alone where way is null on round one"
R_NOTHING_AFTER = "nothing on round two where way is still null"
R_TOP_TWO = "never a topic below rank 2 asked"
R_LONGEST = "at most four follow-ups across both rounds"
R_NEVER_TWICE = "a thing asked never asked again"
R_GUARD = "every question served that the reading composed passes the guard"
R_ORACLE = "the mirror's plan is the cloud's own plan"
RULES = (R_NO_BOARD_ON_OTHER_WAY, R_WAY_ALONE, R_NOTHING_AFTER, R_TOP_TWO, R_LONGEST, R_NEVER_TWICE, R_GUARD)


class Refused(RuntimeError):
    """A reason to stop before the first call -- printed as one sentence, exit 2."""


# ----------------------------------------------------------------------------------------------- the fixtures

def load_board() -> dict:
    return json.loads(BOARD.read_text(encoding="utf-8"))


def load_cases(needle: str | None = None) -> list[dict]:
    cases = json.loads(CASES.read_text(encoding="utf-8"))["cases"]
    if needle:
        cases = [c for c in cases if c["id"] == needle] or [c for c in cases if needle.lower() in c["id"].lower()]
    return cases


def plan_board(board: dict) -> dict:
    """The board the mirror plans against: the context's view of the limitations (`{k, heading, ...}`), the cost, and
    each founder's topic with its `rank` (`ExperienceTold.Topic.rank`, never in the reading's context)."""
    return {"limits": [{"k": t["k"], "heading": t["heading"], "definition": t["definition"], "excerpt": t["excerpt"]}
                       for t in board["topics"]],
            "cost": board.get("cost"), "topics": [{"rank": t.get("rank")} for t in board["topics"]]}


def ranks(board: dict) -> dict[int, int]:
    return {t["k"]: t.get("rank") for t in board["topics"]}


# ------------------------------------------------------------------------------------------------- the seam

def cloud_path(arg: str | None, env) -> Path:
    return tp.cloud_path(arg, env)


class Seam:
    """keel-cloud's own code behind one JVM: `seam(op, **kw)` -> the value, or `topics.SeamError`. Thread-safe."""

    def __init__(self, keel_cloud: Path, work: Path):
        classes = keel_cloud / "build" / "classes" / "java" / "main"
        if not (keel_cloud / PLAN_CLASS).is_file():
            raise Refused(f"make story-rules refuses: no {keel_cloud / PLAN_CLASS} -- run `./gradlew --offline "
                          f"compileJava` in {keel_cloud} (a read-only build)")
        if sr.sources_newer(keel_cloud):
            raise Refused(f"make story-rules refuses: a source under {keel_cloud / 'src/main/java'} is newer than its "
                          f"classes -- run `./gradlew --offline compileJava` in {keel_cloud} first")
        javac, java = shutil.which("javac"), shutil.which("java")
        if not javac or not java:
            raise Refused("make story-rules refuses: no javac/java on PATH (JDK 21, the cloud's)")
        try:
            jars = [tp.newest_jar(g, a) for g, a in tp.JARS]
        except tp.Refused as exc:
            raise Refused(str(exc).replace("make topics", "make story-rules")) from exc
        cp = os.pathsep.join([str(classes), str(keel_cloud / "src" / "main" / "resources")] + [str(j) for j in jars])
        out = work / "classes"
        out.mkdir(parents=True, exist_ok=True)
        done = subprocess.run([javac, "-cp", cp, "-d", str(out), str(SEAM_SOURCE)], capture_output=True, text=True,
                              timeout=180)
        if done.returncode != 0:
            raise Refused(f"make story-rules refuses: the seam did not compile against {classes}: "
                          f"{done.stderr.strip()[-800:]}")
        self.err = open(work / "seam.stderr.log", "w", encoding="utf-8")
        self.proc = subprocess.Popen([java, "-cp", f"{cp}{os.pathsep}{out}", SEAM_CLASS,
                                      str(keel_cloud / INSTRUCTIONS)], stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=self.err, text=True, encoding="utf-8", bufsize=1)
        self.lock = threading.Lock()

    def __call__(self, op: str, **kw):
        line = json.dumps({"op": op, **kw}, ensure_ascii=False)
        with self.lock:
            self.proc.stdin.write(line + "\n")
            self.proc.stdin.flush()
            answer = self.proc.stdout.readline()
        if not answer:
            raise tp.SeamError(f"{op}: the seam closed (see seam.stderr.log)")
        data = json.loads(answer)
        if not data.get("ok"):
            raise tp.SeamError(f"{op}: {data.get('error')}")
        return data["value"]

    def close(self):
        try:
            self.proc.stdin.close()
            self.proc.wait(timeout=10)
        except Exception:                                                  # noqa: BLE001 - closing is best effort
            self.proc.kill()
        self.err.close()


# ------------------------------------------------------------------------------------------------- the calls

def body_of(request: dict, model: str) -> dict:
    """The Messages body in the executor's shape (`AnthropicMessagesExecutor`) -- spec 180's `body_of` on `model`."""
    body = sr.body_of(request)
    body["model"] = model
    return body


class Caller:
    """Every call of one run: the body, `story_reads.read_once`, the row (seconds, tokens, dollars, prose, error)."""

    def __init__(self, key: str, *, post=None, folder: Path | None = None):
        self.key, self.post, self.folder = key, post, folder
        self.lock = threading.Lock()
        self.calls: list[dict] = []

    def __call__(self, request: dict, model: str, tag: str) -> dict:
        read = sr.read_once(body_of(request, model), self.key, post=self.post, timeout_s=TIMEOUT_S)
        tin, tout = int(read.get("input_tokens") or 0), int(read.get("output_tokens") or 0)
        pin, pout = PRICES[model]
        row = {"tag": tag, "model": model, "secs": read.get("secs"), "input_tokens": tin, "output_tokens": tout,
               "usd": tin * pin / 1e6 + tout * pout / 1e6, "prose": bool(read.get("prose")),
               "error": read.get("error"), "stop": read.get("stop")}
        with self.lock:
            self.calls.append(row)
            n = len(self.calls)
        if self.folder is not None:
            (self.folder / f"{n:04d}-{re.sub(r'[^a-z0-9.-]+', '-', tag.lower())}.json").write_text(
                json.dumps({"call": row, "read": read}, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
        return read

    def usd(self) -> float:
        with self.lock:
            return round(sum(c["usd"] for c in self.calls), 4)


def result_of(read: dict) -> dict | None:
    env = read.get("envelope")
    if isinstance(env, dict) and isinstance(env.get("result"), dict):
        return env["result"]
    return None


# ------------------------------------------------------------------------------------------------ one case

def run_case(case: dict, board: dict, run: int, seam, call) -> dict:
    """One run of one case: round one, round two where the way alone was planned and the case answers it, INTERPRET,
    the guess, the checks. `call(request, model, tag)` -> a read (`story_reads.read_once`'s shape)."""
    pboard = plan_board(board)
    text = case["story"]
    asked: list[dict] = []
    rounds: list[dict] = []
    for r, want in enumerate(case["rounds"], start=1):
        if r == 2:
            way = next((p for p in rounds[0]["planned"] if p["kind"] == sp.WAY), None)
            if way is None or not case.get("way_answer"):
                rounds.append({"round": 2, "skipped": "round one did not plan the way alone", "want": want})
                break
            answer = case["way_answer"]
            text = text + "\n" + answer
            asked = [{"kind": sp.WAY, "k": None, "question": way["text"], "answer": answer}]
        request = seam("read_request", board=board, text=text, follow_ups=asked)
        read = call(request, READ_MODEL, f"{case['id']}-r{run}-read{r}")
        result = result_of(read)
        refused: list = []
        planned = sp.plan(result, pboard, None, text, asked, refused) if result is not None else []
        oracle = None
        if result is not None:
            try:
                oracle = seam("plan", board=board, result=result, story=text, asked=asked)
            except tp.SeamError as exc:
                oracle = {"error": str(exc)}
        rounds.append({"round": r, "text": text, "asked": list(asked), "want": want, "read": read_cells(read, result),
                       "result": result, "planned": [p.as_dict() for p in planned],
                       "tokens": [sp.token(p, (result or {}).get("way_match")) for p in planned],
                       "refused": [{"kind": x.kind, "k": x.k, "reason": x.reason, "question": x.question}
                                   for x in refused], "oracle": oracle})
    request = seam("interpret_request", text=text)
    read = call(request, INTERPRET_MODEL, f"{case['id']}-r{run}-interpret")
    interp = result_of(read)
    word = (interp or {}).get("anchoring")
    last = next((x for x in reversed(rounds) if "result" in x), None)
    last_way = ((last or {}).get("result") or {}).get("way")
    way_null = not (isinstance(last_way, str) and last_way.strip())
    guess = GUESSED if (word == GUESSED or way_null) else (ANCHORED if word == ANCHORED else None)
    row = {"case": case["id"], "run": run, "rounds": rounds, "interpret": word,
           "interpret_error": read.get("error"), "guess": guess}
    row.update(check(case, board, row))
    return row


def read_cells(read: dict, result: dict | None) -> dict:
    return {"secs": read.get("secs"), "error": read.get("error"), "prose": bool(read.get("prose")),
            "empty": result is None}


# --------------------------------------------------------------------------------------------- the checks

def check(case: dict, board: dict, row: dict) -> dict:
    """FR-5: the scored fields against the case's expectation and the rules on every read. `diffs` the fields that
    differed (`{round, field, want, got}`), `broken` the rules broken (`{round, rule, why}`), `pass` iff neither."""
    diffs: list[dict] = []
    broken: list[dict] = []
    rank = ranks(board)
    served: list[str] = []
    for x in row["rounds"]:
        r, want = x["round"], x["want"]
        if x.get("skipped"):
            diffs.append({"round": r, "field": "round", "want": "a second round", "got": x["skipped"]})
            continue
        if x["read"]["empty"]:
            diffs.append({"round": r, "field": "read", "want": "a result",
                          "got": x["read"].get("error") or "no result (prose or empty)"})
            continue
        res = x["result"]
        got_way = res.get("way") if isinstance(res.get("way"), str) and res.get("way").strip() else None
        got_match = res.get("way_match") if got_way is not None else None
        if "way" in want and want["way"] != got_match:
            diffs.append({"round": r, "field": "way_match", "want": want["way"], "got": got_match,
                          "words": got_way})
        if "hit" in want:
            got_hit = sorted(set(sp.sp._indexes(res.get("limits_hit"))))
            if got_hit != sorted(want["hit"]):
                diffs.append({"round": r, "field": "limits_hit", "want": want["hit"], "got": got_hit,
                              "words": res.get("hits")})
        own = res.get("own_limits")
        if "own" in want and bool(isinstance(own, list) and own) != want["own"]:
            diffs.append({"round": r, "field": "own_limits", "want": "named" if want["own"] else "[]", "got": own})
        pain = res.get("pain") if isinstance(res.get("pain"), str) and res.get("pain").strip() else None
        if "pain" in want and (pain is not None) != want["pain"]:
            diffs.append({"round": r, "field": "pain", "want": "said" if want["pain"] else None, "got": pain})
        if "pain_match" in want and res.get("pain_match") != want["pain_match"]:
            diffs.append({"round": r, "field": "pain_match", "want": want["pain_match"],
                          "got": res.get("pain_match"), "words": pain})
        if "plan" in want and not sp.plan_right(x["tokens"], want["plan"]):
            diffs.append({"round": r, "field": "plan", "want": want["plan"], "got": x["tokens"]})
        # the rules
        planned = x["planned"]
        if got_match == sp.DIFFERS and any(p["limitK"] is not None or p["costK"] is not None for p in planned):
            broken.append({"round": r, "rule": R_NO_BOARD_ON_OTHER_WAY, "why": str(x["tokens"])})
        if got_way is None and r == 1 and x["tokens"] != ["way"]:
            broken.append({"round": r, "rule": R_WAY_ALONE, "why": str(x["tokens"])})
        if got_way is None and r == 2 and x["tokens"]:
            broken.append({"round": r, "rule": R_NOTHING_AFTER, "why": str(x["tokens"])})
        low = [p["limitK"] for p in planned if p["limitK"] is not None and (rank.get(p["limitK"]) or 99) > 2]
        if low:
            broken.append({"round": r, "rule": R_TOP_TWO, "why": f"asked k {low}"})
        before = [_said(a) for a in x["asked"]]
        again = [t for t in x["tokens"] if t in before]
        if again:
            broken.append({"round": r, "rule": R_NEVER_TWICE, "why": f"asked again: {again}"})
        if x["refused"]:
            broken.append({"round": r, "rule": R_GUARD, "why": "; ".join(
                f"{f['kind']}{'' if f['k'] is None else ' k=' + str(f['k'])}: {f['reason']} -- {f['question']!r}"
                for f in x["refused"])})
        oracle = x.get("oracle")
        if isinstance(oracle, dict):
            broken.append({"round": r, "rule": R_ORACLE, "why": oracle.get("error")})
        elif isinstance(oracle, list) and [_slim(p) for p in oracle] != [_slim(p) for p in planned]:
            broken.append({"round": r, "rule": R_ORACLE, "why": f"cloud {[_slim(p) for p in oracle]} vs mirror "
                                                                f"{[_slim(p) for p in planned]}"})
        served = before + x["tokens"]
    if len(served) > sp.LONGEST:
        broken.append({"round": len(row["rounds"]), "rule": R_LONGEST, "why": f"{len(served)}: {served}"})
    if case.get("interpret") and row["interpret"] != case["interpret"]:
        diffs.append({"round": "-", "field": "INTERPRET", "want": case["interpret"],
                      "got": row["interpret"] or row.get("interpret_error")})
    if case.get("guess") and row["guess"] != case["guess"]:
        diffs.append({"round": "-", "field": "guess", "want": case["guess"], "got": row["guess"]})
    return {"diffs": diffs, "broken": broken, "pass": not diffs and not broken}


def _said(asked: dict) -> str:
    if asked.get("kind") == sp.WAY:
        return "way"
    if asked.get("kind") == sp.LIMIT:
        return f"limit:{asked['k']}" if asked.get("k") is not None else "wayq"
    return "cost" if asked.get("k") is not None else "waycostq"


def _slim(p: dict) -> tuple:
    return (p.get("kind"), p.get("limitK"), p.get("costK"), p.get("text"), bool(p.get("composed")))


# --------------------------------------------------------------------------------------------- the report

def summary(rows: list[dict], cases: list[dict]) -> list[dict]:
    out = []
    for case in cases:
        mine = sorted((r for r in rows if r["case"] == case["id"]), key=lambda r: r["run"])
        out.append({"case": case["id"], "what": case["what"], "passed": sum(1 for r in mine if r["pass"]),
                    "runs": len(mine)})
    return out


def _cell(text, n: int = 160) -> str:
    s = " ".join(str("" if text is None else text).split()).replace("|", "\\|")
    return s if len(s) <= n else s[: n - 1] + "…"


def sheet_markdown(meta: dict, rows: list[dict], cases: list[dict]) -> str:
    lines = [f"# The story rules at instruction level -- spec 183 (keel-cloud 349), {meta.get('started')}", "",
             f"keel-cloud `{meta.get('cloud')}`{' (dirty)' if meta.get('cloud_dirty') else ''} at "
             f"`{meta.get('cloud_path')}` (contract {meta.get('contract')}; "
             + ", ".join(f"`{k}` sha256 `{v}`" for k, v in (meta.get("instructions") or {}).items())
             + f"), keel-e2e-eval `{meta.get('eval')}`; the Transload board; {meta.get('cases')} cases x "
             f"{meta.get('runs')} runs. EXPERIENCE_READ on `{READ_MODEL}` at `{EFFORT}`, INTERPRET on "
             f"`{INTERPRET_MODEL}` at `{EFFORT}`, both in the executor's shape (StructuredOutput offered, tool_choice "
             f"unset, adaptive thinking, {TIMEOUT_S} s); bundle `{meta.get('bundle')}`.", ""]
    if meta.get("dry"):
        lines += ["**DRY: every request built and printed, nothing called, nothing paid.**", ""]
        return "\n".join(lines) + "\n"
    s = summary(rows, cases)
    all_pass = all(x["passed"] == x["runs"] and x["runs"] for x in s)
    lines += ["## Verdict", "",
              f"- **{'PASS' if all_pass else 'FAIL'}**: {sum(1 for x in s if x['passed'] == x['runs'])} of {len(s)} "
              f"cases passed every run",
              f"- calls {meta.get('calls')} ({meta.get('seconds')} s), {meta.get('input_tokens')} in / "
              f"{meta.get('output_tokens')} out, about ${meta.get('usd')} at list",
              f"- prose {meta.get('prose')}, errors {meta.get('errors')}", "",
              "## Per case", "", "| case | pass rate | expected |", "|---|---|---|"]
    for x in s:
        lines.append(f"| {x['case']} | {x['passed']}/{x['runs']} | {_cell(x['what'], 200)} |")
    lines.append("")
    failing = [r for r in sorted(rows, key=lambda r: (_order(cases, r["case"]), r["run"])) if not r["pass"]]
    if failing:
        lines += ["## The failing runs", ""]
    for r in failing:
        lines += [f"### {r['case']} run {r['run']}", ""]
        for d in r["diffs"]:
            words = f" (their words: {_cell(d['words'], 120)})" if d.get("words") else ""
            lines.append(f"- differed, round {d['round']}, `{d['field']}`: want `{d['want']}`, got "
                         f"`{_cell(d['got'], 160)}`{words}")
        for b in r["broken"]:
            lines.append(f"- RULE BROKEN, round {b['round']}: {b['rule']} -- {_cell(b['why'], 300)}")
        for x in r["rounds"]:
            if x.get("skipped"):
                continue
            res = x.get("result") or {}
            lines.append(f"- round {x['round']} read: way {_cell(res.get('way'), 80)!r} ({res.get('way_match')}), "
                         f"hit {res.get('limits_hit')}, own {_cell(res.get('own_limits'), 80)}, pain "
                         f"{_cell(res.get('pain'), 60)!r} ({res.get('pain_match')})")
            for p, t in zip(x["planned"], x["tokens"]):
                lines.append(f"  - planned `{t}`: {p['text']}{'' if p['composed'] else ' (fixed line)'}")
            if not x["planned"]:
                lines.append("  - planned: nothing")
            for f in x["refused"]:
                lines.append(f"  - refused {f['kind']}{'' if f['k'] is None else ' k=' + str(f['k'])}: "
                             f"{f['reason']} -- {f['question']!r}")
        lines += [f"- INTERPRET: {r['interpret']}; the guess: {r['guess']}", ""]
    return "\n".join(lines) + "\n"


def _order(cases: list[dict], cid: str) -> int:
    return next((i for i, c in enumerate(cases) if c["id"] == cid), 99)


# ------------------------------------------------------------------------------------------------------ the run

def main(argv=None, *, post=None, env=None, seam_factory=None) -> int:
    parser = argparse.ArgumentParser(description="spec 183: the story rules at instruction level")
    parser.add_argument("--k", default=None, help="a case id (or a needle)")
    parser.add_argument("--n", type=int, default=RUNS, help="runs per case")
    parser.add_argument("--dry-run", action="store_true", help="build and print every request, call nothing")
    parser.add_argument("--cloud", default=None, help=f"the keel-cloud checkout (else ${CLOUD_ENV}, else stack.toml)")
    parser.add_argument("--out", default=None, help="the run folder (default runs/<stamp>-story-rules)")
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
        raise Refused(f"make story-rules refuses: no case in {CASES} matches {args.k!r}")
    board = load_board()
    key = next(((env.get(name) or "").strip() for name in KEY_NAMES if (env.get(name) or "").strip()), "")
    if not args.dry_run and not key:
        raise Refused(f"make story-rules refuses: none of {', '.join(KEY_NAMES)} is set in this shell -- "
                      "`KEEL_ANTHROPIC_API_KEY=$(security find-generic-password -s keel-anthropic-api-key -w) make "
                      "story-rules CLOUD=<keel-cloud with 349>` (inline, never echoed); DRY=1 calls nothing")
    contract, _ = tp.contract_of(keel_cloud)
    if seam_factory is None and (contract is None or contract < CONTRACT_MIN):
        raise Refused(f"make story-rules refuses: {keel_cloud} carries contract {contract}, not {CONTRACT_MIN} or "
                      f"later -- the cloud master with 349 (`CLOUD=` or ${CLOUD_ENV} names it)")
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    bundle = Path(args.out) if args.out else RUNS_DIR / f"{stamp}-{SLUG}"
    bundle.mkdir(parents=True, exist_ok=bool(args.out))
    started = time.monotonic()
    cloud = _git_info(keel_cloud)
    instructions = {}
    for name in INSTRUCTION_FILES:
        path = keel_cloud / INSTRUCTIONS / name
        instructions[name] = hashlib.sha256(path.read_bytes()).hexdigest()[:16] if path.is_file() else "missing"
    meta = {"started": stamp, "cloud": str(cloud.get("commit") or "unknown")[:8], "cloud_dirty": cloud.get("dirty"),
            "cloud_path": str(keel_cloud), "eval": str((_git_info(REPO_ROOT).get("commit") or "unknown"))[:7],
            "contract": contract, "instructions": instructions, "cases": len(cases), "runs": args.n,
            "bundle": str(bundle), "dry": args.dry_run}
    seam = seam_factory() if seam_factory else Seam(keel_cloud, bundle / "work")
    try:
        pinned = seam("constants")
        held = {"story_prompt": sp.STORY_PROMPT, "story_way": sp.STORY_WAY, "story_limit": sp.STORY_LIMIT,
                "story_cost": sp.STORY_COST, "longest": sp.LONGEST, "top_limits": sp.TOP_LIMITS}
        drift = {k: (held[k], pinned.get(k)) for k in held if pinned.get(k) != held[k]}
        if drift:
            raise Refused(f"make story-rules refuses: the mirror's constants are not the cloud's: {drift}")
        if args.dry_run:
            return _dry(seam, cases, board, bundle, meta, started)
        (bundle / "calls").mkdir(exist_ok=True)
        caller = Caller(key, post=post, folder=bundle / "calls")
        rows: list[dict] = []
        with cf.ThreadPoolExecutor(THREADS) as pool:
            futures = [pool.submit(run_case, case, board, i, seam, caller)
                       for case in cases for i in range(1, args.n + 1)]
            for future in cf.as_completed(futures):
                row = future.result()
                rows.append(row)
                print(f"{row['case']:<4} r{row['run']} {'pass' if row['pass'] else 'FAIL'} "
                      f"{' / '.join(str(x.get('tokens', x.get('skipped'))) for x in row['rounds'])} "
                      f"INTERPRET={row['interpret']}"
                      + ("" if row["pass"] else " -- " + "; ".join(
                          [f"{d['field']}" for d in row["diffs"]] + [b["rule"] for b in row["broken"]])),
                      flush=True)
    finally:
        if not seam_factory:
            seam.close()
    meta["seconds"] = round(time.monotonic() - started)
    meta["calls"] = len(caller.calls)
    meta["input_tokens"] = sum(c["input_tokens"] for c in caller.calls)
    meta["output_tokens"] = sum(c["output_tokens"] for c in caller.calls)
    meta["usd"] = round(caller.usd(), 2)
    meta["prose"] = sum(1 for c in caller.calls if c["prose"])
    meta["errors"] = sum(1 for c in caller.calls if c["error"])
    s = summary(rows, cases)
    ok = all(x["passed"] == x["runs"] for x in s)
    (bundle / SHEET_NAME).write_text(sheet_markdown(meta, rows, cases), encoding="utf-8")
    (bundle / "verdict.json").write_text(json.dumps({"meta": meta, "summary": s, "rows": rows}, indent=1,
                                                    ensure_ascii=False, default=str), encoding="utf-8")
    print(f"\n=== {'PASS' if ok else 'FAIL'} -- ${meta['usd']} over {meta['calls']} calls in {meta['seconds']} s")
    for x in s:
        print(f"  {x['case']:<4} {x['passed']}/{x['runs']}  {x['what']}")
    print(f"sheet: {bundle / SHEET_NAME}")
    return 0 if ok else 1


def _dry(seam, cases: list[dict], board: dict, bundle: Path, meta: dict, started: float) -> int:
    """DRY: every first request built and printed (round one's read and INTERPRET on the story; round two's read on the
    story and the scripted answer, as it would be sent), nothing called."""
    (bundle / "requests").mkdir(exist_ok=True)
    n = 0
    for case in cases:
        texts = [(1, case["story"], [])]
        if case.get("way_answer"):
            texts.append((2, case["story"] + "\n" + case["way_answer"],
                          [{"kind": sp.WAY, "k": None, "question": sp.STORY_WAY, "answer": case["way_answer"]}]))
        for r, text, asked in texts:
            request = seam("read_request", board=board, text=text, follow_ups=asked)
            body = body_of(request, READ_MODEL)
            (bundle / "requests" / f"{case['id']}-read{r}.json").write_text(
                json.dumps(body, indent=1, ensure_ascii=False), encoding="utf-8")
            print(f"=== {case['id']} read{r}: {len(body['system']) + len(body['messages'][0]['content'])} chars, "
                  f"max_tokens {body['max_tokens']}")
            n += 1
        request = seam("interpret_request", text=texts[-1][1])
        body = body_of(request, INTERPRET_MODEL)
        (bundle / "requests" / f"{case['id']}-interpret.json").write_text(
            json.dumps(body, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"=== {case['id']} interpret: {len(body['system']) + len(body['messages'][0]['content'])} chars, "
              f"max_tokens {body['max_tokens']}")
        n += 1
    meta["seconds"] = round(time.monotonic() - started)
    (bundle / SHEET_NAME).write_text(sheet_markdown(meta, [], cases), encoding="utf-8")
    print(f"\nDRY: {n} requests built (in {bundle / 'requests'}), nothing called; sheet {bundle / SHEET_NAME}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
