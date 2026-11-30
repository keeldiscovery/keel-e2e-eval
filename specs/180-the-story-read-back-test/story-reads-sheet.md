# The story read back-test -- spec 180 (keel-cloud 298), 20261130T233306Z

keel-cloud `93be24e7` (the instruction `src/main/resources/keel/inference-instructions/experience-read.md` sha256 `bdaa99ec74fa3ef1`; contract 109), keel-e2e-eval `bd99bf9`; 27 cases x 3 reads on `claude-sonnet-5-5` at `medium` through the Messages API in the executor's shape (StructuredOutput offered, tool_choice unset, adaptive thinking, 120 s); 64 s; bundle `/Users/athulrajeev/Documents/projects/wt/keel-eval-180/runs/20261130T233306Z-story-reads`.

The baseline of 2026-11-30 (the reference): 81 reads, p50 2.1 s, p90 3.1 s, max 4.9 s, prose 0, way 81/81, pain 81/81, hit 72/81, own 72/81, plan 69/81 (the 12 are read judgement: a late return read as the person's own limitation, a limitation matched by meaning the expectation did not), rule checks 81/81, refused 1 (a limitation question the read did not write -> the fixed line).

## Verdict

- **PASS**
- rung: n=81 p50=2.2s p90=2.9s max=4.3s over_8s=0 prose=0 errors=0
- accuracy: way 81/81 hit 73/81 own 72/81 pain 81/81 (pain null on 27: not scored, counted held)
- plan: right 73/81 against the expected kinds
- rule checks: 324/324 (never a board limitation question where way_match is differs, the way alone where way is null on round one, nothing on round two where way is still null, the way question only where differs and own_limits is empty, and then well-formed by the guard)
- refused by the guard: 6 (the fixed line stood)
- cost: 626580 in / 25248 out, about $1.51 at list

## Every read

Marks: `w` way, `h` hit, `o` own, `p` pain, `q` plan -- a capital is a miss. The plan is the one keel-cloud 298 WOULD make from the read (`harness/story_plan.py`); a `fixed` is the guard's fallback line.

| case | run | s | out tok | marks | way_match | hit | own | pain | plan | refused |
|---|---|---|---|---|---|---|---|---|---|---|
| `auth-angela-same-all` | 1 | 1.59 | 212 | whopq | same | [0, 1, 2] | [] | patient's appointment pushed a week, se… | — |  |
| `auth-angela-same-all` | 2 | 1.66 | 212 | whopq | same | [0, 1, 2] | [] | patient's appointment pushed a week, se… | — |  |
| `auth-angela-same-all` | 3 | 1.65 | 209 | whopq | same | [0, 1, 2] | [] | appointment pushed a week, second time … | — |  |
| `auth-jess-differs-none` | 1 | 2.87 | 292 | whOpQ | differs | [] | ['prior auth came back late'] | patient had to move her appointment | — |  |
| `auth-jess-differs-none` | 2 | 2.75 | 293 | whOpQ | differs | [] | ['prior auth came back late'] | patient had to move her appointment | — |  |
| `auth-jess-differs-none` | 3 | 2.97 | 295 | whOpQ | differs | [] | ['prior auth came back late'] | patient had to move her appointment | — |  |
| `auth-maria-differs-own` | 1 | 2.11 | 311 | whopq | differs | [] | ['imaging auth still done by hand on vendor site, sat three… | moved one CT by a day | — |  |
| `auth-maria-differs-own` | 2 | 2.2 | 315 | whopq | differs | [] | ['imaging auth still done by hand on vendor site, sat three… | moved one CT by a day | — |  |
| `auth-maria-differs-own` | 3 | 2.17 | 323 | whopq | differs | [] | ['imaging vendor auth still done by hand on their site'] | CT moved by a day, auth sat three days | — |  |
| `auth-rob-r2-differs` | 1 | 2.82 | 340 | whopq | differs | [] | [] | took a few days | wayq: When you send it through the EHR and watch the queue, what gets in yo…; cost: And patient appointments getting rescheduled, how much does that cost… |  |
| `auth-rob-r2-differs` | 2 | 3.51 | 345 | whopq | differs | [] | [] | a mess, took a few days | wayq: When you send it through the EHR and watch the queue, what gets in yo…; cost: And patient appointments getting rescheduled, how much does that cost… |  |
| `auth-rob-r2-differs` | 3 | 2.79 | 344 | whopq | differs | [] | [] | a mess, took a few days | wayq: When you send it through the EHR and watch the queue, what gets in yo…; cost: And patient appointments getting rescheduled, how much does that cost… |  |
| `auth-rob-thin` | 1 | 1.92 | 301 | whopq | None | [] | [] | took a few days | way: How did you do it that time? (fixed) |  |
| `auth-rob-thin` | 2 | 3.83 | 570 | whopq | None | [] | [] | took a few days | way: How did you do it that time? (fixed) |  |
| `auth-rob-thin` | 3 | 2.07 | 303 | whopq | None | [] | [] | took a few days | way: How did you do it that time? (fixed) |  |
| `auth-tom-missing` | 1 | 1.95 | 270 | whopq | same | [1] | ['portal logs you out every ten minutes'] | moved the injection out a week | limit: How do you handle long waits on hold with the payer?; limit: How do you handle not knowing the status until a denial comes? |  |
| `auth-tom-missing` | 2 | 1.96 | 270 | whopq | same | [1] | ['portal logs you out every ten minutes'] | moved the injection out a week | limit: How do you handle long waits on hold with the payer?; limit: How do you handle not knowing the status until a denial comes? |  |
| `auth-tom-missing` | 3 | 1.81 | 265 | whopq | same | [1] | ['portal logs you out every ten minutes'] | moved the injection out a week | limit: How do you handle long waits on hold with the payer?; limit: How do you handle not knowing the status until a denial comes? |  |
| `dock-dwayne-two-of-four` | 1 | 2.15 | 297 | wHOpq | same | [0, 1] | ['oversized freight messes up my load plans'] | unmeasured freight that is over is gone… | limit: How do you handle shipments coming back bigger than declared?; limit: How do you handle forklift travel and dock congestion at the dimensio… |  |
| `dock-dwayne-two-of-four` | 2 | 2.04 | 295 | wHOpq | same | [0, 1] | ['oversized freight messes up my load plans'] | unmeasured shipments over size are gone… | limit: How do you handle shipments coming back bigger than declared?; limit: How do you handle forklift travel and congestion at the dimensioning … |  |
| `dock-dwayne-two-of-four` | 3 | 2.1 | 294 | wHOpq | same | [0, 1] | ['oversize cubes mess up my load plans'] | unmeasured shipments over and gone, loa… | limit: How do you handle shipments coming back bigger than declared?; limit: How do you handle forklift travel and congestion at the dock? |  |
| `dock-hamid-guess` | 1 | 2.18 | 341 | whOpq | None | [] | ['too much freight and not enough time to run it'] |  | way: How did you do it that time? (fixed) |  |
| `dock-hamid-guess` | 2 | 2.2 | 342 | whOpq | None | [] | ['too much freight and not enough time to run it'] |  | way: How did you do it that time? (fixed) |  |
| `dock-hamid-guess` | 3 | 2.32 | 343 | whOpq | None | [] | ['too much freight and not enough time to run it'] |  | way: How did you do it that time? (fixed) |  |
| `dock-marcus-same-all` | 1 | 1.89 | 228 | whopq | same | [0, 1, 2, 3] | [] | unmeasured shipments go out at BOL dims… | — |  |
| `dock-marcus-same-all` | 2 | 1.87 | 227 | whopq | same | [0, 1, 2, 3] | [] | unmeasured pros went out at BOL dims, c… | — |  |
| `dock-marcus-same-all` | 3 | 2.06 | 263 | wHopQ | same | [0, 1, 3] | [] | unmeasured ones went out at BOL dims, c… | limit: How do you handle shipments turning out bigger than the shipper decla… |  |
| `dock-rosa-new-limit` | 1 | 2.14 | 292 | wHopQ | same | [0, 1, 3] | ['corrections disputed and sit with billing for weeks', 'co… | correction disputed, on hold, pro bills… | limit: How do you handle shipments turning out bigger than declared? |  |
| `dock-rosa-new-limit` | 2 | 1.88 | 268 | whopq | same | [0, 1, 2, 3] | ['shipper disputes the correction, it sits with billing for… | corrections disputed for weeks, pro sti… | — |  |
| `dock-rosa-new-limit` | 3 | 2.06 | 264 | whopq | same | [0, 1, 2, 3] | ['shipper disputes correction, sits with billing for weeks'… | corrections disputed for weeks, pro sti… | — |  |
| `dock-teresa-differs` | 1 | 3.04 | 356 | whopq | differs | [] | ['drivers waiting on a door'] |  | cost: And oversized shipments being billed short, how much does that cost y… |  |
| `dock-teresa-differs` | 2 | 2.88 | 356 | whopq | differs | [] | ['drivers waiting on a door'] |  | cost: And oversized shipments getting billed short, how much does that cost… |  |
| `dock-teresa-differs` | 3 | 2.8 | 356 | whopq | differs | [] | ['drivers waiting on a door'] |  | cost: And oversized shipments being billed short, how much does that cost y… |  |
| `lien-carl-missing` | 1 | 2.0 | 280 | whopq | same | [0] | ['unconditional waiver must be notarised, notary on vacatio… | run went out about four days late | limit: How do you handle a sub's signer being out on site and not checking e…; limit: How do you handle different contractors wanting different waiver form… |  |
| `lien-carl-missing` | 2 | 1.89 | 279 | whopq | same | [0] | ['unconditional waiver must be notarised, notary on vacatio… | run went out about four days late | limit: How do you handle a sub's signer being out on site and not checking e…; limit: How do you handle different contractors wanting different waiver form… |  |
| `lien-carl-missing` | 3 | 1.99 | 279 | whopq | same | [0] | ['unconditional waiver must be notarised, notary on vacatio… | payment run about four days late | limit: How do you handle a sub's signer being out on site and not checking e…; limit: How do you handle different contractors wanting different waiver form… |  |
| `lien-denise-same-all` | 1 | 1.43 | 213 | whopq | same | [0, 1, 2] | [] | paid a week late, two subs calling me | — |  |
| `lien-denise-same-all` | 2 | 1.44 | 213 | whopq | same | [0, 1, 2] | [] | paid a week late, two subs calling me | — |  |
| `lien-denise-same-all` | 3 | 1.64 | 213 | whopq | same | [0, 1, 2] | [] | paid a week late, two subs calling me | — |  |
| `lien-pete-differs-none` | 1 | 2.35 | 345 | whopq | differs | [] | ["one sub couldn't come in for a week"] | one check sat for a week | cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-pete-differs-none` | 2 | 2.36 | 344 | whopq | differs | [] | ["one sub couldn't come in for a week"] | one check sat a week | cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-pete-differs-none` | 3 | 2.34 | 346 | whopq | differs | [] | ["one sub couldn't come in for a week"] | one check sat for a week | cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-ray-r2-null` | 1 | 2.75 | 307 | whopq | None | [] | [] |  | — |  |
| `lien-ray-r2-null` | 2 | 2.6 | 307 | whopq | None | [] | [] |  | — |  |
| `lien-ray-r2-null` | 3 | 2.61 | 305 | whopq | None | [] | [] |  | — |  |
| `lien-ray-thin` | 1 | 1.93 | 307 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `lien-ray-thin` | 2 | 2.02 | 306 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `lien-ray-thin` | 3 | 2.02 | 308 | whopq | None | [] | [] | it was late | way: How did you do it that time? (fixed) |  |
| `lien-sandra-differs-own` | 1 | 2.55 | 363 | whopq | differs | [] | ["portal wouldn't take waiver, sub's insurance cert lapsed … | one waiver held two days | cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-sandra-differs-own` | 2 | 2.29 | 359 | whopq | differs | [] | ["portal wouldn't take waiver, sub's insurance cert lapsed"] | payment held two days | cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-sandra-differs-own` | 3 | 2.31 | 360 | whopq | differs | [] | ["portal wouldn't take waiver because sub's insurance cert … | one payment held two days | cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `pay-p1-same-all` | 1 | 1.93 | 250 | wHopQ | same | [1, 2] | [] | Tuesday afternoon ringing managers, run… | limit: How do you handle errors being very hard to find? |  |
| `pay-p1-same-all` | 2 | 1.91 | 251 | wHopQ | same | [1, 2] | [] | Tuesday afternoon ringing managers, run… | limit: How do you handle errors that are very hard to find? |  |
| `pay-p1-same-all` | 3 | 1.87 | 243 | wHopQ | same | [1, 2] | [] | most of Tuesday afternoon chasing manag… | limit: How do you handle errors being hard to find? |  |
| `pay-p2-differs` | 1 | 2.36 | 360 | whopq | differs | [] | ["a manager hadn't approved his team's timesheets"] | about forty minutes checking, waited on… | cost: And the payroll run waiting while big differences get worked out, how… |  |
| `pay-p2-differs` | 2 | 2.34 | 361 | whopq | differs | [] | ["waiting on a manager who hadn't approved timesheets"] | forty minutes checking, waiting on a ma… | cost: And the payroll run waiting while differences get worked out, how muc… |  |
| `pay-p2-differs` | 3 | 2.33 | 360 | whopq | differs | [] | ["a manager hadn't approved his team's timesheets"] | forty minutes checking, waiting on a ma… | cost: And the payroll run waiting while differences are worked out, how muc… |  |
| `pay-p3-same-new-missing` | 1 | 2.11 | 322 | whopq | same | [0] | ['export comes out as a PDF, retyping half of it'] | best part of two days | limit: How do you handle telling whether a difference is seasonal or an erro…; limit: How do you handle spotting what actually changed since the last run?; cost: And the payroll run waiting while big differences are worked out by h… |  |
| `pay-p3-same-new-missing` | 2 | 2.22 | 321 | whopq | same | [0] | ['export comes out as a PDF, retyping half of it'] | best part of two days | limit: How do you handle telling whether a difference is seasonal or an erro…; limit: How do you handle spotting what actually changed since the last run?; cost: And the payroll run waiting while big differences are checked by hand… |  |
| `pay-p3-same-new-missing` | 3 | 2.36 | 322 | whopq | same | [0] | ['export comes out as a PDF, retyping half of it'] | best part of two days | limit: How do you handle telling seasonal changes from real errors in the di…; limit: How do you handle spotting what actually changed since the last run?; cost: And the payroll run waiting while big differences are checked by hand… |  |
| `pay-p4-thin` | 1 | 2.22 | 296 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `pay-p4-thin` | 2 | 2.01 | 299 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `pay-p4-thin` | 3 | 2.12 | 297 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `rest-dana-missing` | 1 | 1.94 | 290 | whopq | same | [1] | ['produce delivery arrived midway, had to restart the walk-… | number only ready Wednesday, order alre… | limit: How do you handle the count taking so long?; limit: How do you handle waste and staff meals not being written down? |  |
| `rest-dana-missing` | 2 | 2.07 | 293 | whopq | same | [1] | ['produce delivery arrived halfway, had to restart the walk… | number only by Wednesday, order already… | limit: How do you handle the count taking up your whole evening?; limit: How do you handle waste and staff meals not being written down? |  |
| `rest-dana-missing` | 3 | 2.04 | 292 | whopq | same | [1] | ['produce delivery arrived midway, had to restart the walk-… | number came Wednesday, after I'd placed… | limit: How do you handle the count taking so long?; limit: How do you handle waste and staff meals not being written down? |  |
| `rest-ken-r2-same` | 1 | 2.08 | 318 | whopq | same | [] | [] |  | limit: How do you handle the count taking so long?; limit: How do you handle invoice prices changing? |  |
| `rest-ken-r2-same` | 2 | 2.1 | 318 | whopq | same | [] | [] |  | limit: How do you handle the count taking so long after close?; limit: How do you handle invoice prices changing? |  |
| `rest-ken-r2-same` | 3 | 2.3 | 318 | whopq | same | [] | [] |  | limit: How do you handle the count taking so long?; limit: How do you handle invoice prices changing? |  |
| `rest-ken-thin` | 1 | 3.44 | 514 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `rest-ken-thin` | 2 | 3.53 | 485 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `rest-ken-thin` | 3 | 4.35 | 595 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `rest-luis-same-all` | 1 | 2.35 | 217 | whopq | same | [0, 1, 2] | [] | food cost unknown until bookkeeper does… | — |  |
| `rest-luis-same-all` | 2 | 2.44 | 218 | whopq | same | [0, 1, 2] | [] | food cost unknown until bookkeeper does… | — |  |
| `rest-luis-same-all` | 3 | 2.63 | 218 | whopq | same | [0, 1, 2] | [] | food cost a guess until bookkeeper does… | — |  |
| `rest-marco-differs-none` | 1 | 2.46 | 336 | whopq | differs | [] | [] |  | wayq: When you let the supplier rep count and build the order, what gets in…; cost: And food cost being a guess until the accountant closes the month, ho… |  |
| `rest-marco-differs-none` | 2 | 2.48 | 341 | whopq | differs | [] | [] |  | wayq: When you leave the stock count to your supplier's rep, what gets in y…; cost: And not knowing your food cost until the accountant closes the month,… |  |
| `rest-marco-differs-none` | 3 | 2.37 | 339 | whopq | differs | [] | [] |  | wayq: When you leave the stock count to your Sysco rep, what gets in your w…; cost: And not knowing your food cost until the accountant closes the month,… |  |
| `rest-priya-differs-own` | 1 | 2.1 | 340 | whopq | differs | [] | ['app rejected invoice photos because the copy was smudged'] | an hour keying invoices in by hand | cost: And food cost being a guess until the accountant closes, how much doe… |  |
| `rest-priya-differs-own` | 2 | 2.49 | 359 | whopq | differs | [] | ['app rejected invoice photos because the copy was smudged'] | keyed four invoices in by hand, an hour… | cost: And food cost being a guess until the accountant closes the month, ho… |  |
| `rest-priya-differs-own` | 3 | 2.3 | 349 | whopq | differs | [] | ['app rejected invoice photos because the copy was smudged'] | an hour keying invoices in by hand | cost: And not knowing your food cost until the accountant closes the month,… |  |

