"""Spec 176 FR-3: `make e2e-176` -- the No-sayer walked, once, on the current profile (`evals/three_views.py`'s
`no_sayer_walked`): a problem study of the payroll entry told on the wire and locked, then (1) a person who says No at the
gate and *None of these* on Importance and (2) a person who says Yes, tells the story, *Now and then* on Frequency and
two other rows on Importance -- each walked on the orb, read on the wire (the window said, the detail's `followUps`,
the timeline, the kept list, the cloud's log) and on the founder's popup (the chips, the rows, the mark). Nothing paid:
the scripted runtime, keel-cloud's fakes; Keel's door stood in only around the lock.

Not a `test_*.py`: `make eval` never collects it; the make target names this file. The report is written in a
`finally`: `runs/176/<cloud sha>-<web sha>/report.md`, the bundle beside it; it names `MAX_FOLLOW_UPS`.
"""

from __future__ import annotations

import time

from evals import three_views as tv
from evals import three_views_report as report
from harness.evidence import RUNS_DIR, _git_info, write_versions
from harness.steps import Recorder
from stack import cloud_log
from stack.config import REPO_ROOT


def _sha(info: dict, n: int) -> str:
    return str((info or {}).get("commit") or "unknown")[:n]


def test_e2e_176_no_sayer(stack, browser):
    cloud = _git_info(stack.keel_cloud)
    web = _git_info(stack.keel_web)
    folder = RUNS_DIR / "176" / f"{_sha(cloud, 8)}-{_sha(web, 8)}"
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    bundle = folder / stamp
    bundle.mkdir(parents=True, exist_ok=False)
    write_versions(bundle, stack)
    recorder = Recorder(bundle)
    run = tv.Run(stack, browser, recorder, bundle, legs=tv.NO_SAYER_LEGS)
    log_from = cloud_log.offset(stack) if not run.remote else 0
    started = time.monotonic()
    try:
        run.open()
        tv.timed(run, "FR-3 176", lambda leg: tv.no_sayer_walked(run, leg))
    finally:
        try:
            run.close()
        finally:
            text = None
            path = cloud_log.path_of(stack)
            if not run.remote and path is not None and path.exists():
                with path.open("rb") as fh:
                    fh.seek(log_from)
                    text = fh.read().decode("utf-8", errors="replace")
            scan = report.log_scan(text)
            meta = {"cloud": _sha(cloud, 8), "web": _sha(web, 8), "eval": _sha(_git_info(REPO_ROOT), 7),
                    "profile": getattr(stack, "profile", "?"), "started": stamp,
                    "seconds": round(time.monotonic() - started), "bundle": str(bundle.relative_to(REPO_ROOT)),
                    "contract": run.__dict__.get("contract_read")}
            written = report.write_no_sayer_report(folder / "report.md", list(run.legs.values()), meta, scan,
                                                   run.__dict__.get("no_sayer_walks"), tv.MAX_FOLLOW_UPS)
            (bundle / "report.md").write_text(written.read_text(encoding="utf-8"), encoding="utf-8")
            print(f"\nreport: {written}\nbundle: {bundle}")
    assert scan.get("clean") is not False, report.scan_line(scan)
    missed = [f"{leg.id}: {leg.status} {leg.why}" for leg in run.legs.values() if leg.status != "green"]
    assert not missed, "\n".join(missed)
