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
