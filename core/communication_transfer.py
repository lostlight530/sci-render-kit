#!/usr/bin/env python3
"""Portable scientific-communication handoff for sci-render-kit.

The transfer summarizes an existing ``sci-render-kit/figure-evidence`` sidecar
for downstream publication, review, archival or agent workflows. It preserves
declared claim bindings, upstream research references, uncertainty, process
disclosure, audit summaries, runtime validation and reproducibility context
without inheriting truth, entailment, statistical validity, peer review,
publisher acceptance, accessibility conformance or independent reproduction.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import tempfile
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from core.figure_evidence import nonfinite_number_path

PROFILE = "sci-render-kit/communication-transfer"
SOURCE_PROFILE = "sci-render-kit/figure-evidence"


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _load_json(path: str | Path) -> tuple[dict, str]:
    raw = Path(path).read_bytes()
    data = json.loads(raw.decode("utf-8"))
    if not isinstance(data, dict):
        raise ValueError("figure evidence must be a JSON object")
    invalid = nonfinite_number_path(data, "/figure_evidence")
    if invalid is not None:
        raise ValueError(f"figure evidence has non-finite numeric value at {invalid}")
    source_profile = data.get("profile")
    if source_profile != SOURCE_PROFILE:
        raise ValueError(
            f"communication transfer requires source profile {SOURCE_PROFILE!r}, got {source_profile!r}"
        )
    # The handoff copies optional structured context. Reject malformed
    # supplied sections before any .get()/dict() operations or coverage metrics.
    # Omitted/null sections preserve the existing not-declared semantics.
    for field in (
        "claim_communication",
        "upstream_research",
        "uncertainty",
        "process_disclosure",
        "communication_audit",
        "runtime_validation",
        "reproducibility",
    ):
        value = data.get(field)
        if value is not None and not isinstance(value, dict):
            raise ValueError(
                f"figure evidence field {field!r} must be a JSON object when supplied"
            )
    # A malformed declared binding collection must not be silently discarded.
    # The figure-evidence producer emits a list of objects; preserve that
    # declared context or fail before computing transfer coverage.
    communication = data.get("claim_communication")
    if isinstance(communication, dict):
        claim_refs = communication.get("claim_refs")
        if claim_refs is not None and (
            not isinstance(claim_refs, list)
            or any(not isinstance(item, str) or not item.strip() for item in claim_refs)
        ):
            raise ValueError(
                "figure evidence field 'claim_communication.claim_refs' "
                "must be an array of nonempty strings when supplied"
            )
        if "inferred_bindings" in communication and not isinstance(communication["inferred_bindings"], bool):
            raise ValueError(
                "figure evidence field 'claim_communication.inferred_bindings' "
                "must be a boolean when supplied"
            )
        bindings = communication.get("bindings")
        if bindings is not None and (
            not isinstance(bindings, list)
            or any(not isinstance(item, dict) for item in bindings)
        ):
            raise ValueError(
                "figure evidence field 'claim_communication.bindings' "
                "must be an array of JSON objects when supplied"
            )
    return data, "sha256:" + hashlib.sha256(raw).hexdigest()


def _string_list(value: Any) -> list[str]:
    if not isinstance(value, (list, tuple, set)):
        return []
    result: list[str] = []
    seen: set[str] = set()
    for item in value:
        text = str(item).strip()
        if text and text not in seen:
            result.append(text)
            seen.add(text)
    return result


def _coverage(evidence: dict) -> dict:
    communication = evidence.get("claim_communication") or {}
    bindings = communication.get("bindings") or []
    if not isinstance(bindings, list):
        bindings = []
    claim_refs = _string_list(communication.get("claim_refs"))
    upstream = evidence.get("upstream_research") or {}
    uncertainty = evidence.get("uncertainty") or {}
    disclosure = evidence.get("process_disclosure") or {}
    reproducibility = evidence.get("reproducibility") or {}

    upstream_fields = [
        key
        for key in ("evidence_envelope", "claim_audit", "provenance", "data_artifact")
        if upstream.get(key)
    ]
    process_fields = [
        key
        for key in ("ai_assistance", "ai_tools", "human_review", "disclosure_ref")
        if disclosure.get(key) not in (None, "", [], "not_declared")
    ]
    uncertainty_declared = uncertainty.get("kind") not in (None, "", "not_declared")
    reproducibility_present = isinstance(reproducibility, dict) and bool(reproducibility)

    return {
        "claim_ref_count": len(claim_refs),
        "binding_count": len([item for item in bindings if isinstance(item, dict)]),
        "upstream_context_fields": upstream_fields,
        "upstream_context_field_count": len(upstream_fields),
        "process_disclosure_fields": process_fields,
        "process_disclosure_field_count": len(process_fields),
        "uncertainty_semantics_declared": bool(uncertainty_declared),
        "communication_audit_present": isinstance(evidence.get("communication_audit"), dict),
        "runtime_validation_present": isinstance(evidence.get("runtime_validation"), dict),
        "reproducibility_context_present": reproducibility_present,
        "aggregate_score": None,
        "semantics": (
            "descriptive communication-handoff coverage only; reproducibility-context presence means the "
            "source sidecar carried replay/reproduction semantics, not that independent reproduction occurred. "
            "Coverage is not entailment, evidence sufficiency, statistical validity, scientific quality, "
            "accessibility conformance, or publisher acceptance"
        ),
    }


def build_communication_transfer(
    figure_evidence_path: str | Path,
    *,
    destination: Optional[str] = None,
    purpose: Optional[str] = None,
) -> dict:
    evidence_path = Path(figure_evidence_path)
    evidence, source_sha256 = _load_json(evidence_path)
    communication = evidence.get("claim_communication") or {}
    upstream = evidence.get("upstream_research") or {}

    return {
        "profile": PROFILE,
        "generated_at": _now(),
        "source_figure_evidence": {
            "path": str(evidence_path),
            "file_sha256": source_sha256,
            "source_profile": evidence.get("profile"),
            "figure_id": evidence.get("figure_id"),
            "basis": "runtime-observed-local-bytes",
        },
        "destination": destination,
        "destination_basis": "caller-declared" if destination else "not_declared",
        "purpose": purpose,
        "purpose_basis": "caller-declared" if purpose else "not_declared",
        "claim_communication": {
            "claim_refs": _string_list(communication.get("claim_refs")),
            "bindings": [dict(item) for item in (communication.get("bindings") or []) if isinstance(item, dict)],
            "inferred_bindings": bool(communication.get("inferred_bindings", False)),
            "semantics": communication.get("semantics"),
        },
        "upstream_research": dict(upstream) if isinstance(upstream, dict) else {},
        "uncertainty": dict(evidence.get("uncertainty") or {}),
        "process_disclosure": dict(evidence.get("process_disclosure") or {}),
        "communication_audit": dict(evidence.get("communication_audit") or {}),
        "runtime_validation": dict(evidence.get("runtime_validation") or {}),
        "reproducibility": dict(evidence.get("reproducibility") or {}),
        "transfer_coverage": _coverage(evidence),
        "transfer_constraints": {
            "scientific_validity_inherited": False,
            "entailment_inherited": False,
            "evidence_sufficiency_inherited": False,
            "statistical_validity_inherited": False,
            "peer_review_inherited": False,
            "publisher_acceptance_inherited": False,
            "accessibility_conformance_inherited": False,
            "independent_reproduction_inherited": False,
        },
        "assertion_basis": {
            "figure_evidence": "copied-from-local-figure-evidence-sidecar",
            "reproducibility": "copied-from-local-figure-evidence-sidecar",
            "destination": "caller-declared" if destination else "not_declared",
            "purpose": "caller-declared" if purpose else "not_declared",
            "basis_inferred": False,
        },
        "scientific_validity_claim": False,
        "publisher_acceptance_claim": False,
        "peer_review_claim": False,
        "independent_reproduction_claim": False,
    }


def write_communication_transfer(record: dict, output: str | Path) -> Path:
    path = Path(output)
    source_path = (record.get("source_figure_evidence") or {}).get("path")
    if source_path and path.resolve() == Path(source_path).resolve():
        raise ValueError("communication transfer output must not overwrite the source figure-evidence sidecar")

    path.parent.mkdir(parents=True, exist_ok=True)
    staged = None
    try:
        # Use an exclusive, same-directory temporary file: a fixed .tmp name
        # could itself be an existing source sidecar.
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as handle:
            staged = Path(handle.name)
            json.dump(record, handle, ensure_ascii=False, indent=2, allow_nan=False)
            handle.write("\n")
        os.replace(staged, path)
    finally:
        if staged is not None:
            staged.unlink(missing_ok=True)
    return path


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Create a bounded scientific-communication transfer record")
    parser.add_argument("figure_evidence", help="existing <figure>.evidence.json")
    parser.add_argument("--destination", help="caller-declared destination/context")
    parser.add_argument("--purpose", help="caller-declared downstream purpose")
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    record = build_communication_transfer(
        args.figure_evidence,
        destination=args.destination,
        purpose=args.purpose,
    )
    write_communication_transfer(record, args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
