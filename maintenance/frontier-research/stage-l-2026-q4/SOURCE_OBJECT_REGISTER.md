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
