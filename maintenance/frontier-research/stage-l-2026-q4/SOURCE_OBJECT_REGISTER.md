# Source/Object Register — Stage L / 2026-Q4

- Repository: `lostlight530/sci-render-kit`; register/access date: 2026-10-19; source cutoff: 2026-10-19
- Unit of analysis: **upstream release/version**, distinct from an independently reproduced experiment or downstream implementation.
- Object ID `O*` != source ID `S*`; a publisher's release description and tag are **one originating source family**.
- Status: `PARTIAL / QUARTER_OPEN`.

| Object | Canonical release | Release event date | Source | Source family | Decision | Provenance / authority limit |
|---|---|---|---|---|---|---|
| O13 | `plotly/plotly.js@v4.1.2` | 2026-10-05 | [S13](https://github.com/plotly/plotly.js/releases/tag/v4.1.2) | `plotly/plotly.js` | `INCLUDE` | Official project release notice only; not local runtime or external replication |
| O14 | `vega/vega-lite@v6.5.0` | 2026-10-08 | [S14](https://github.com/vega/vega-lite/releases/tag/v6.5.0) | `vega/vega-lite` | `INCLUDE` | Official project release notice only; not local runtime or external replication |

## Same-origin duplication, correction, unresolved identity
Different tags are different versioned events, not independent corroborations of the same proposition. Upstream documentation rephrasing or mirrors are not additional object counts. No source-object identity conflict was found **within the selected records**; identities outside these records were not investigated. Versioned statements may later need correction without rewriting this register's time-bound observation.

## Not selected / source-selection boundary
- Every included month contains at least one source-backed selected event; completeness beyond these sources is not claimed.

## December 10 source and object addendum / 12 月 10 日来源与对象登记

The October register above retains its 2026-10-19 cutoff. This additive selection is effective only for [December supplement](STAGE_BRIEF.md), read 2026-12-10 Shanghai with cutoff `2026-12-10T05:49:20Z`

| Object and event (UTC) | Source ID and canonical revision | Source family / role | Limit |
|---|---|---|---|
| O-LD01 · `vega/altair@v6.4.0` · `2026-12-07T13:55:40Z` | [S-LD01](https://github.com/vega/altair/releases/tag/v6.4.0) · tagged release; [S-LD01a](https://github.com/vega/altair/pull/4205/files) · merged PR #4205, `c6e5999c2ff5453ce89ae3a7d0eea790bfddf32f`, 2026-11-04 UTC | Vega/Altair; direct release description and implementation diff, same origin | Include stable release; related PR is context, not another release or an independent reproduction |
| O-LD02 · `antvis/G2@v5.4.9` · `2026-12-01T13:29:46Z` | [S-LD02](https://github.com/antvis/G2/releases/tag/v5.4.9) · tagged release; [S-LD02a](https://github.com/antvis/G2/pull/7269/files) · merged PR #7269, `e58f72b19aa47834423d55cb16c8d9df634424ba`, 2026-01-30 UTC | AntV/G2; direct release description and implementation diff/fixture, same origin | Include stable release; earlier PR/checked-in SVG is source context, not a fresh execution |

Publication dates determine December inclusion, while patch dates retain their historical identity. The two families are independent as source origins, not independent evidence of either implementation's downstream effectiveness. No event-wide completeness, absence of other work, or identity equivalence with a downstream wrapper is established

## December 27 successor source register

Continuation after the Dec10 original cutoff `2026-12-10T05:49:20Z` UTC; release-list readback `2026-12-27T03:01:23.994Z`–`2026-12-27T03:01:25.529Z` UTC. 2 newly selected version objects, preserving 2 original December objects and the October/November history. No independent runtime or acceptance receipt.

| Object | Release / fixed tag commit | Publication UTC / Shanghai | Evidence lens |
| --- | --- | --- | --- |
| O-D27-01 | [plotly/plotly.js v4.4.0](https://github.com/plotly/plotly.js/releases/tag/v4.4.0) · Release 493326379 · [169195fcbad3f3fe6ba0e7907a5c48ad23cb600c](https://github.com/plotly/plotly.js/commit/169195fcbad3f3fe6ba0e7907a5c48ad23cb600c) | 2026-12-22T18:25:33Z / 2026-12-23T02:25:33.000+08:00 | S-D27-01; Date-axis duration, link label semantics and automatic positioning |
| O-D27-02 | [plotly/plotly.py v7.3.0](https://github.com/plotly/plotly.py/releases/tag/v7.3.0) · Release 495192397 · [386d31158f8da930ae60d49a07f59ec51f75a840](https://github.com/plotly/plotly.py/commit/386d31158f8da930ae60d49a07f59ec51f75a840) | 2026-12-23T20:31:01Z / 2026-12-24T04:31:01.000+08:00 | S-D27-02; Versioned wrapper-to-renderer dependency |

### Constituent source checks (not additional release objects)

- S-D27-01: [official release detail](https://github.com/plotly/plotly.js/releases/tag/v4.4.0) and resolved tag, Date-axis duration, link label semantics and automatic positioning. Percent/sqrt excluded for date axes; fallback is not silent suppression; viewport/rank changes representation.
  - S-D27-01-7570: [change 7570 files](https://github.com/plotly/plotly.js/pull/7570/files), [merge object](https://github.com/plotly/plotly.js/commit/42734324bffa33582652e4371e44a361414f07e6), merged 2026-12-10T00:21:07Z; merge-to-tag compare ahead with behind=0 (ancestor).
  - S-D27-01-7888: [change 7888 files](https://github.com/plotly/plotly.js/pull/7888/files), [merge object](https://github.com/plotly/plotly.js/commit/038ab25e20502b753e7611c47c987574f5fb7b74), merged 2026-12-15T15:18:40Z; merge-to-tag compare ahead with behind=0 (ancestor).
  - S-D27-01-8065: [change 8065 files](https://github.com/plotly/plotly.js/pull/8065/files), [merge object](https://github.com/plotly/plotly.js/commit/3e00ab777bb93e56d1e084a64e13b83e07c57695), merged 2026-12-17T20:52:34Z; merge-to-tag compare ahead with behind=0 (ancestor).
- S-D27-02: [official release detail](https://github.com/plotly/plotly.py/releases/tag/v7.3.0) and resolved tag, Versioned wrapper-to-renderer dependency. Fixed package configuration binds 4.4.0; does not establish actual loaded bundle or independent evidence.
  - S-D27-02-5994: [change 5994 files](https://github.com/plotly/plotly.py/pull/5994/files), [merge object](https://github.com/plotly/plotly.py/commit/5b2797b4279535f0c5a78f1840cfdba2fe85f05b), merged 2026-12-23T20:08:50Z; merge-to-tag compare ahead with behind=0 (ancestor).
  - S-D27-02-fixed: [js/package.json](https://github.com/plotly/plotly.py/blob/386d31158f8da930ae60d49a07f59ec51f75a840/js/package.json) blob `6b8cc666c29b9391190b00bbed1ecdfad0ce36f9`; dependency value 4.4.0. Earlier merge's first 100/179 changed files retrieved; not full file-level coverage.

[December month-to-date analysis](MONTH_2026_12_RECONSTRUCTION.md) separates the predecessor and successor periods, directly observed source identity, source statement, counterexample interpretation and unperformed runtime checks. No source is made independent merely by multiple related URLs.

## 2027-01-01 end-window source reconciliation

The historical selected-source acquisition ended at `2026-12-27T03:01:25.529Z`. On 2027-01-01 Asia/Shanghai, after the calendar window closed, the connected GitHub read interface queried each named project's `GET /repos/{owner}/{repo}/releases?per_page=30&page=1` and each selected `/releases/tags/{tag}` record. The successor interval is strictly after that acquisition cutoff and before `2026-12-31T16:00:00Z` (2027-01-01 00:00 Asia/Shanghai, end exclusive). Each page returned 30 records and reached earlier than the cutoff; the selected stable, non-draft tag bodies were returned. No later stable release in a checked stream is not evidence of no commits, private/unlisted work or ecosystem activity. This is a bounded known-source publication check, not a comprehensive survey. The original source cutoffs are not overwritten.

| Known stream | Returned | Oldest publication UTC | Newest publication UTC | New eligible stable records |
| --- | ---: | --- | --- | ---: |
| [plotly/plotly.js releases](https://github.com/plotly/plotly.js/releases) | 30 | 2024-09-10T20:58:34Z | 2026-12-22T18:25:33Z | 0 |
| [plotly/plotly.py releases](https://github.com/plotly/plotly.py/releases) | 30 | 2024-04-17T15:27:19Z | 2026-12-23T20:31:01Z | 0 |
| [vega/altair releases](https://github.com/vega/altair/releases) | 30 | 2024-03-23T15:24:36Z | 2026-12-07T13:55:40Z | 0 |
| [vega/vega-lite releases](https://github.com/vega/vega-lite/releases) | 30 | 2023-06-29T23:24:01Z | 2026-12-31T15:20:39Z | 1 |
| [antvis/G2 releases](https://github.com/antvis/G2/releases) | 30 | 2024-06-24T09:35:13Z | 2026-12-01T13:29:46Z | 0 |

Exact release-by-tag metadata and nonempty release bodies were reread for 7/7 admitted version records, with stable/non-draft status. The 2 original October records and 5 December records remain identifiable; November monthly objects remain contextual, not newly admitted. One new eligible release is admitted:

| Object | Exact publication / tag | Source and evidence |
| --- | --- | --- |
| O-D31-01 | [Vega-Lite v6.6.0](https://github.com/vega/vega-lite/releases/tag/v6.6.0), Release 505517128, 2026-12-31T15:20:39Z (23:20:39 Shanghai), annotated tag object `5439a19556b61cc092dc8f7d80da73b59513d963` resolves to [`8a446fafda32d975532f3e0710e3c9064c8a0755`](https://github.com/vega/vega-lite/commit/8a446fafda32d975532f3e0710e3c9064c8a0755) | S-D31-01 release; S-D31-01a [schema change `4ef2b30`](https://github.com/vega/vega-lite/commit/4ef2b301858d2a94ba31dda175fe3545bb356086) and S-D31-01b [projection change `08fec4d`](https://github.com/vega/vega-lite/commit/08fec4d4b13db26228fa345581a83e345baa680a), both same origin. Compare constituent→tag ahead 5 / 12, behind 0; not new release objects. |

The actual returned diffs include `src/channeldef.ts`, `examples/examples.test.ts`, `src/compile/projection/parse.ts` and `test/compile/projection/parse.test.ts`. The generated schema and image binary diffs were not read byte-for-byte. The schema test allows shared datum/scale/legend/condition and rejects a two-field channel; the projection test checks implicit default on single/multiple/nested layers. No tests from the upstream project were run.
