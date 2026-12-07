# 2026-12-01 document/code maintenance reconciliation

- Repository: sci-render-kit
- Producer: Codex, maintainer-requested maintenance
- Base main: 9d6053a67d98eed4e50ec5c50c571a1a8bc8a974
- Logical date: 2026-12-01 Asia/Shanghai
- Scope: existing maintenance scanner and experimental telemetry profile identity only
- Result: REPAIR / configured structural maintenance checks have zero errors
- Scientific result: NOT_ASSESSED_BY_THIS_MAINTENANCE

## Confirmed issue and correction
The decorative-project-version expression matched the repository segment of a genuine GitHub release URL, such as a date-tagged archived software release
A URL path is not an internal project profile counter; the corrected expression requires a standalone profile-token boundary
Existing current profile counters still remain errors

Frozen files under docs/03-maintenance-and-audit/history/ retain original content and terminology
Their matched historical profile counters are still reported, explicitly marked historical_evidence_only and informational instead of requiring a historical rewrite
Path-containment and symlink checks are unchanged; no history is deleted or exempted from path safety

The experimental ObserverEffectDashboard now emits sci-render-kit/interaction-telemetry without a decorative @1 suffix, aligning the existing stable-identifier contract
This changes that experimental payload profile string, not its metric computation, integration status, scientific meaning or rendering behavior
No other repository consumer was found requiring the old literal; external callers relying on that literal need to accept the unversioned profile

## Actual configured verification
Executed locally in an isolated full-history copy at the base above:
- python -B core/maintenance_cadence.py daily --as-of 2026-12-01
- python -B core/maintenance_cadence.py weekly --as-of 2026-12-01
- python -B core/maintenance_cadence.py monthly --as-of 2026-12-01

Reports were directed outside the repository and not committed
Before correction: all three cadences exited 1 with decorative-version errors
After final correction: all three exited 0, error count 0, warning count 0, informational count 1
Manifest capability-calibration dates and their measured ages remain unchanged. The former stale-frontier warning used that capability date as though it were a maintenance deadline; it is corrected to manifest-capability-calibration-age informational context, consistent with existing temporal semantics
Missing or future dates remain warnings, current decorative profile counters remain errors, and historical matches remain visible under historical-profile-reference instead of active violations
The existing maintenance-cadence documentation now explains the distinction; no Manifest date or configured threshold was changed to suppress a genuine stale-source finding
No additional test framework or new test file is included; existing tests are unchanged
Full regression suite, external converters/backends/providers and independent scientific reproduction were not executed for this maintenance
GitHub execution status is checked at publication time separately, not inferred from local success

## Period and evidence boundaries
The scanner's as_of is a maintenance observation date, not new Stage research or proof that a natural-month research phase closed
Existing stage configuration and source dates are unchanged
A configured structural maintenance pass is not a scientific-quality verdict, truth adjudication, conformance certificate or independent reproduction
No Native Stage credit, A1/A2 audit credit, new research conclusion or experimental success is created by this record

## Preserved surfaces and rollback
No Actions, scheduling, dependencies, lockfiles, formal research data, historical documents or accepted experiment results changed
Real release links stay unchanged
Rollback is a normal revert of this bounded code/report commit, with historical evidence retained

## Dec05 follow-up — five-day maintenance evidence and targeted lexical control

ChatGPT cloud reviewer, 2026-12-05; continuation of original maintenance [#302](https://github.com/lostlight530/sci-render-kit/pull/302), not a rewrite of its Dec01 execution. Prior cloud #309/#312 documented month relations and bounded acceptance; no new audit is created here.

| Logical date | Retained evidence and interpretation |
| --- | --- |
| Dec01 | Original report above: configured daily/weekly/monthly exit1 before correction, exit0 after; error0/warning0/info1. The experimental telemetry profile literal changed, not the metric implementation. |
| Dec02 | [#306](https://github.com/lostlight530/sci-render-kit/pull/306) preview reports three scans exit0; independent raw receipt UNKNOWN. |
| Dec03 | [#308](https://github.com/lostlight530/sci-render-kit/pull/308) records configured daily/weekly/monthly scans exit0, error0/warning0/info1. |
| Dec04 | [#311](https://github.com/lostlight530/sci-render-kit/pull/311) retains Dec01 repair and Stage L sources, no new Stage output; no additional scanner execution inferred from file custody. |
| Dec05 | [#314](https://github.com/lostlight530/sci-render-kit/pull/314) reports daily --as-of 2026-12-05 exit0, stderr empty, error0/warning0/info1. |

Current pinned [scanner](https://github.com/lostlight530/sci-render-kit/blob/1e0be7b143e67056ee2b314af597299dbd4c0baf/core/maintenance_cadence.py) blob 4b250eff202322d8adb66a4eefbac8a0a0e50e7f, [cadence configuration](https://github.com/lostlight530/sci-render-kit/blob/1e0be7b143e67056ee2b314af597299dbd4c0baf/maintenance/cadence.yaml) blob 11e552bee11c6b2df2692e88afc17691f39a3e03. The CLI exits 1 for error findings, not for every warning/info. Historical classification depends on the preserved history path; a caller-supplied as-of is not an independent clock. Manifest calibration age is informational, not a daily heartbeat or fresh renderer capability measurement. The configured August stage calendar is not Q4 Stage L closure.

Actual separate lexical control at 2026-12-05T06:29:53.433810Z, Python 3.13.5: transcribed the current shared expression `r"(?<![\w./:-])" + re.escape(prefix) + r"[A-Za-z0-9._/-]+(?:@\d+|/v\d+)\b"`, using prefix sci-render-kit/. This executes only Python regex search, not the repository scanner or path classification.

| Constructed input | Observed match |
| --- | --- |
| sci-render-kit/fixture@1 | true |
| sci-render-kit/fixture/v2 | true |
| https://github.com/lostlight530/sci-render-kit/releases/tag/2026-08-31 | false |
| x-sci-render-kit/fixture@1 | false |
| sci-render-kit/fixture | false |
| backtick-quoted sci-render-kit/fixture@1 | true |

Six assertions passed, process exit0. These are authored lexical examples, not exhaustive parser/path-containment verification. Shared expression across three repositories is one family of controls, not three independent scientific reproductions.

Renderer evidence boundary: a stable telemetry profile identifier does not establish metric validity. A chart can render successfully with the same declared supports binding while changed source units or removed uncertainty invalidate its scientific interpretation. Proposed negative control: retain exact input series/data digest, recipe/profile, renderer/backend version and output manifest; vary units or uncertainty and independently examine claim-data mapping and accessibility output. Owning [assertion-basis contract](https://github.com/lostlight530/sci-render-kit/blob/1e0be7b143e67056ee2b314af597299dbd4c0baf/docs/02-examples-and-contracts/ASSERTION_BASIS_AND_COMMUNICATION_COVERAGE.md) blob 3be93fee641b8c7059ec7558c44a745b30657f6c distinguishes claim binding, communication metadata, render success, accessibility and scientific verification.

Current disposition: original repair retained; no new confirmed code defect from targeted control. Full scanner, render/backend, WCAG assessment, Stage experiments and publication acceptance NOT_EXECUTED/NOT_ESTABLISHED in the cloud follow-up. No Manifest bump, new Stage, periodic acceptance or new A1/A2 credit. Preserve original failures, dates and original PR statistics.

## Dec07 follow-up — experimental telemetry window consistency

- Reviewed exact `main` 4714e5352b0e12881d41389df464440ac6b88e98 against the 19 merged PRs in the December 01–07 documentary and maintenance scope, including retained [Dec06 A2](https://github.com/lostlight530/sci-render-kit/pull/317), [Dec07 D7](https://github.com/lostlight530/sci-render-kit/pull/319) and [Dec07 A2](https://github.com/lostlight530/sci-render-kit/pull/320)
- The linked records report configured maintenance exits at their own cutoffs. This follow-up does not amend those observations or award a new A1, A2, D7 or Stage credit
- Controlled repair: the experimental dashboard now derives target count, target proportions and event-type counts from the same retained interaction window as `total_interactions`. Previously a removed event could remain in those counters after deque rollover. The existing profile string, event schema, activity heuristic, and canonical renderer are unchanged
- Validation: the added regression ran in memory with Python 3.12.16. Baseline failed after three events in a two-event buffer because it still counted the evicted target; the repaired version passed the rollover, stable-profile and reset checks
- Evidence limit: this is synthetic descriptive telemetry, not actual interaction observation, comprehension inference, rendering validation or causal measurement
- Full repository suite, end-to-end cadence runs, GitHub Actions, external providers and independent scientific reproduction were not executed for this follow-up
