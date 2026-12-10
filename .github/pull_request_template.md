## Summary

What problem does this change address, and what changed?

## Change type

- [ ] renderer / backend bug fix
- [ ] tests / quality / accessibility checks
- [ ] schema / profile / recipe / Manifest
- [ ] claim / uncertainty / communication contract
- [ ] documentation / examples
- [ ] repository infrastructure / metadata
- [ ] maintenance / governance

## Affected surfaces

List the renderer, backend, schema/profile, quality rule, communication contract, example, documentation, or public metadata affected. Note related surfaces intentionally left unchanged.

## Scientific communication impact

Describe changes to claim binding, uncertainty semantics, assertion basis, coverage, accessibility, publisher targeting, figure evidence, or communication transfer.

Keep rendering success, entailment, statistical validity, accessibility conformance, and publisher acceptance separate.

## Verification performed

List exact tests, render commands, schema/profile checks, accessibility checks, or external tools actually run and their observed results.

For a research verification claim, identify the reviewed commit and evidence receipt, the verification role, and the exact scope. Separate verifying figure identity or metadata from independently checking rendered meaning, accessibility or publisher acceptance. Record independent acceptance only if it was actually performed; merge is a separate decision.

## Known limits / verification not performed

List relevant backends, environments, publisher validators, accessibility audits, or scientific checks not exercised.

## Synchronization and historical impact

State which machine contracts, profiles, examples, explanatory docs, or metadata must remain synchronized. Preserve historical point-in-time evidence when a current-document correction is sufficient.

## Security and privacy

Describe rendering-input, output, external-tool, permission, or sensitive-data impact. Follow `SECURITY.md` for sensitive reports.

## Publication / metadata impact

State whether `CITATION.cff`, `codemeta.json`, `RELEASE_POLICY.md`, README, or other discovery surfaces must remain synchronized.

## Rollback

Describe the smallest safe rollback.

## Review checklist

- [ ] The diff is limited to the stated purpose.
- [ ] Tests/checks described as passing were actually executed.
- [ ] Claim binding is not presented as entailment or evidence sufficiency.
- [ ] Accessibility support is not presented as WCAG certification unless independently established.
- [ ] Historical evidence was not silently rewritten to match later state.
- [ ] No credentials, private data, caches, or unrelated generated/local state is included.
