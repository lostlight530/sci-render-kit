#!/usr/bin/env python3
"""Optional local contracts for the current sci-render-kit architecture.

This file is intentionally lightweight: it describes current machine-readable
interfaces without treating a local test run as GitHub merge policy, publisher
acceptance, scientific validation, or independent reproduction.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from backends import matplotlib_adapter
from core.accessibility import PROFILE as ACCESSIBILITY_PROFILE
from core.figure_evidence import PROFILE as FIGURE_EVIDENCE_PROFILE, build_figure_evidence, file_sha256
from core.observer_dashboard import InteractionEvent, ObserverEffectDashboard
from core.projection import PCAProjection, ProjectionMetrics, TSNEProjection
from core.uncertainty_legend import UncertaintyBound
from sci_render import _rule_index, has_errors, main as render_main


ROOT = Path(__file__).resolve().parents[1]


class TestRenderManifestIdentity(unittest.TestCase):
    def test_matplotlib_accessibility_manifest_uses_stable_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            figure = Path(tmp) / "figure.png"
            manifest_path = figure.with_suffix(".manifest.json")
            recipe = {
                "output": {"dir": tmp, "filename": figure.name},
                "accessibility": {"alt_text": "A line chart."},
            }

            def emit_backend_manifest(*args, **kwargs):
                manifest_path.write_text(
                    json.dumps({"profile": "sci-render-kit/render-manifest", "provenance": {}}),
                    encoding="utf-8",
                )

            with (
                patch.object(matplotlib_adapter.base, "load_recipe", return_value=recipe),
                patch.object(matplotlib_adapter.base, "render", side_effect=emit_backend_manifest),
            ):
                matplotlib_adapter.render("unused-recipe.yaml")

            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(manifest["accessibility"]["profile"], ACCESSIBILITY_PROFILE)

    def test_figure_evidence_hashes_final_render_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            recipe = yaml.safe_load(
                (ROOT / "recipes/line-chart.yaml").read_text(encoding="utf-8")
            )
            recipe["output"] = {"dir": tmp, "filename": "regression.png", "format": "png"}
            recipe_path = root / "recipe.yaml"
            recipe_path.write_text(
                yaml.safe_dump(recipe, allow_unicode=True), encoding="utf-8"
            )
            figure_path = root / "regression.png"
            manifest_path = figure_path.with_suffix(".manifest.json")
            evidence_path = figure_path.with_suffix(".evidence.json")

            def emit_backend_artifacts(*args, **kwargs):
                figure_path.write_bytes(b"regression figure bytes")
                manifest_path.write_text(
                    json.dumps({"profile": "sci-render-kit/render-manifest"}),
                    encoding="utf-8",
                )

            with (
                patch(
                    "sys.argv",
                    ["sci_render.py", str(recipe_path), "--backend", "matplotlib"],
                ),
                patch("sci_render.subprocess.run", side_effect=emit_backend_artifacts),
                patch("sci_render.evaluate_pre_render_rules", return_value=[]),
                patch("sci_render.audit_claim_communication", return_value=[]),
                patch("sci_render.evaluate_post_render_rules", return_value=[]),
            ):
                render_main()

            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
            manifest_artifacts = [
                item for item in evidence["artifacts"]
                if item["kind"] == "render-manifest"
            ]
            self.assertEqual(len(manifest_artifacts), 1)
            self.assertEqual(
                manifest_artifacts[0]["file_sha256"], file_sha256(manifest_path)
            )
            self.assertEqual(manifest["figure_evidence"]["sidecar"], evidence_path.name)


class TestRepositoryContracts(unittest.TestCase):
    def test_active_machine_contracts_exist(self):
        for relative in (
            "metadata/recipe.schema.yaml",
            "metadata/reproducibility.schema.yaml",
            "quality/rules.yaml",
            "docs/02-examples-and-contracts/RESEARCH_CONTRACT.md",
            "MANIFEST.yaml",
        ):
            self.assertTrue((ROOT / relative).is_file(), relative)
        self.assertFalse((ROOT / "quality/gates.yaml").exists())

    def test_runtime_rule_catalog_is_severity_aware(self):
        catalog = yaml.safe_load((ROOT / "quality/rules.yaml").read_text(encoding="utf-8"))
        self.assertEqual(catalog["profile"], "sci-render-kit/runtime-quality")
        index = _rule_index(catalog)
        self.assertIn("text-alternative", index)
        self.assertEqual(index["text-alternative"]["severity"], "error")
        self.assertEqual(index["cvd-contrast"]["severity"], "warning")
        self.assertEqual(index["preferred-format"]["severity"], "warning")
        self.assertTrue(has_errors([{"severity": "warning"}, {"severity": "error"}]))
        self.assertFalse(has_errors([{"severity": "warning"}, {"severity": "info"}]))

    def test_observable_recipe_redundant_encoding_preserves_string_contract(self):
        from jsonschema import Draft7Validator

        schema = yaml.safe_load((ROOT / "metadata/recipe.schema.yaml").read_text(encoding="utf-8"))
        recipe = yaml.safe_load((ROOT / "examples/line_chart_observable.yaml").read_text(encoding="utf-8"))
        rule = schema["properties"]["accessibility"]["properties"]["redundant_encoding"]
        self.assertEqual(rule["default"], "off")
        self.assertEqual(recipe["accessibility"]["redundant_encoding"], "off")
        validator = Draft7Validator(schema)
        self.assertTrue(validator.is_valid(recipe))
        for value in ("off", "auto", "required", False, True):
            with self.subTest(value=value):
                recipe["accessibility"]["redundant_encoding"] = value
                self.assertEqual(validator.is_valid(recipe), isinstance(value, str))

    def test_recipe_schema_carries_research_and_uncertainty_semantics(self):
        schema = yaml.safe_load((ROOT / "metadata/recipe.schema.yaml").read_text(encoding="utf-8"))
        props = schema["properties"]
        self.assertIn("research_context", props)
        self.assertIn("uncertainty", props)
        uncertainty = props["uncertainty"]
        self.assertEqual(set(uncertainty["required"]), {"kind", "semantics"})
        kinds = set(uncertainty["properties"]["kind"]["enum"])
        self.assertIn("confidence-interval", kinds)
        self.assertIn("credible-interval", kinds)
        self.assertIn("heuristic-bound", kinds)

    def test_render_manifest_schema_is_r1_not_r3_claim(self):
        schema = yaml.safe_load((ROOT / "metadata/reproducibility.schema.yaml").read_text(encoding="utf-8"))
        self.assertEqual(schema["example"]["profile"], "sci-render-kit/render-manifest")
        rendered = json.dumps(schema, ensure_ascii=False)
        self.assertIn("R1", rendered)
        self.assertNotIn('"level": "R3"', rendered)

    def test_machine_schema_profile_identifiers_are_stable(self):
        render_schema = yaml.safe_load(
            (ROOT / "metadata/reproducibility.schema.yaml").read_text(encoding="utf-8")
        )
        self.assertEqual(render_schema["profile"], "sci-render-kit/render-manifest-schema")

        recipe_schema = yaml.safe_load(
            (ROOT / "metadata/recipe.schema.yaml").read_text(encoding="utf-8")
        )
        research_refs = recipe_schema["properties"]["research_context"]["properties"]
        for field, upstream_profile in (
            ("evidence_envelope_ref", "epistemic-pipeline/evidence-envelope"),
            ("claim_audit_ref", "epistemic-pipeline/claim-verification"),
        ):
            description = research_refs[field]["description"]
            self.assertIn(upstream_profile, description)
            self.assertNotRegex(
                description, r"epistemic-pipeline/[A-Za-z0-9._/-]+(?:@\d+|/v\d+)\b"
            )

    def test_profiles_expose_evidence_state(self):
        expected = {
            "nature": "publisher_guidance_reverified",
            "science": "snapshot_not_reverified_2026_08_24",
            "cell": "snapshot_not_reverified_2026_08_24",
            "ieee": "snapshot_not_reverified_2026_08_24",
            "presentation": "internal_project_preset",
        }
        for name, status in expected.items():
            profile = yaml.safe_load((ROOT / f"profiles/{name}.yaml").read_text(encoding="utf-8"))
            self.assertEqual(profile["source_status"], status)
            self.assertFalse(profile["publication"]["acceptance_claim"])


class TestFigureEvidence(unittest.TestCase):
    def test_figure_evidence_keeps_handoff_and_scientific_boundaries(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            recipe = root / "recipe.yaml"
            profile = root / "profile.yaml"
            output = root / "figure.png"
            manifest = root / "figure.manifest.json"
            recipe.write_text("id: r\n", encoding="utf-8")
            profile.write_text("name: p\n", encoding="utf-8")
            output.write_bytes(b"figure")
            manifest.write_text('{"profile":"sci-render-kit/render-manifest"}\n', encoding="utf-8")

            evidence = build_figure_evidence(
                recipe={
                    "id": "r",
                    "research_context": {"evidence_envelope_ref": "upstream.evidence.json"},
                    "uncertainty": {
                        "kind": "heuristic-bound",
                        "semantics": "project score range, not a confidence interval",
                    },
                },
                recipe_path=str(recipe),
                profile={"name": "p", "source_status": "internal_project_preset"},
                profile_path=str(profile),
                backend="matplotlib",
                output_path=str(output),
                findings=[{"severity": "warning", "check_id": "example"}],
                sidecars={"render-manifest": str(manifest)},
            )

            self.assertEqual(evidence["profile"], FIGURE_EVIDENCE_PROFILE)
            self.assertEqual(FIGURE_EVIDENCE_PROFILE, "sci-render-kit/figure-evidence")
            self.assertFalse(evidence["scientific_validity_claim"])
            self.assertEqual(evidence["reproducibility"]["level"], "R1")
            self.assertEqual(
                evidence["upstream_research"]["evidence_envelope"]["ref"],
                "upstream.evidence.json",
            )
            self.assertEqual(evidence["uncertainty"]["kind"], "heuristic-bound")


class TestExperimentalHonesty(unittest.TestCase):
    def test_experimental_telemetry_counts_only_retained_interactions(self):
        dashboard = ObserverEffectDashboard(window_size=2)
        dashboard.record_interaction(InteractionEvent("hover", target_element="old"))
        dashboard.record_interaction(InteractionEvent("click", target_element="current"))
        dashboard.record_interaction(InteractionEvent("click", target_element="current"))

        result = dashboard.dashboard_data()
        self.assertEqual(result["profile"], "sci-render-kit/interaction-telemetry")
        self.assertEqual(result["total_interactions"], 2)
        self.assertEqual(result["unique_elements"], 1)
        self.assertEqual(result["focus_distribution"], {"current": 1.0})
        self.assertEqual(result["event_type_counts"], {"click": 2})

        dashboard.reset()
        result = dashboard.dashboard_data()
        self.assertEqual(result["total_interactions"], 0)
        self.assertEqual(result["unique_elements"], 0)
        self.assertEqual(result["focus_distribution"], {})
        self.assertEqual(result["event_type_counts"], {})

    def test_uncertainty_bound_does_not_default_to_confidence_interval(self):
        bound = UncertaintyBound(
            value=10.0,
            lower=8.0,
            upper=12.0,
            semantics="engineering tolerance supplied by caller",
        )
        self.assertEqual(bound.kind, "heuristic-bound")
        self.assertEqual(bound.interval_width(), 4.0)
        self.assertEqual(bound.confidence_interval_width(), 4.0)

    def test_tsne_is_explicitly_not_implemented(self):
        import numpy as np

        with self.assertRaises(NotImplementedError):
            TSNEProjection().fit_transform(np.array([[0.0, 0.0], [1.0, 1.0]]))

    def test_pca_and_projection_metrics_are_computed_not_constants(self):
        import numpy as np

        data = np.array([[0.0, 0.0, 0.0], [1.0, 1.0, 0.0], [2.0, 2.0, 0.1], [3.0, 3.0, 0.0]])
        projected = PCAProjection(n_components=2).fit_transform(data)
        self.assertEqual(projected.shape, (4, 2))
        stress = ProjectionMetrics.normalized_stress(data, projected)
        self.assertGreaterEqual(stress, 0.0)
        self.assertLessEqual(stress, 1.0)
        trust = ProjectionMetrics.trustworthiness(data, projected, k=1)
        cont = ProjectionMetrics.continuity(data, projected, k=1)
        self.assertGreaterEqual(trust, 0.0)
        self.assertLessEqual(trust, 1.0)
        self.assertGreaterEqual(cont, 0.0)
        self.assertLessEqual(cont, 1.0)

class TestHomepageRecipeIllustration(unittest.TestCase):
    def test_static_recipe_chart_matches_source_values(self):
        import xml.etree.ElementTree as ET

        source_path = "recipes/accessible-line-chart.yaml"
        recipe = yaml.safe_load((ROOT / source_path).read_text(encoding="utf-8"))
        relative = "docs/01-source-and-explanation/recipe-and-evidence-map.svg"
        image = ROOT / relative
        svg = ET.parse(image).getroot()
        ns = {"s": "http://www.w3.org/2000/svg"}
        self.assertEqual(svg.get("role"), "img")
        self.assertTrue(svg.findtext("s:title", namespaces=ns))
        self.assertTrue(svg.findtext("s:desc", namespaces=ns))
        texts = [text.text for text in svg.findall("s:text", ns)]
        polylines = svg.findall("s:polyline", ns)
        self.assertEqual(len(polylines), len(recipe["data"]))
        # The current documentation plate has a linear 116–498 x-axis and a
        # 194–423 y-axis for values 0–5. Check rendered coordinate data, not
        # only labels or a copied metadata table; allow SVG rounding only.
        for index, ((name, values), line) in enumerate(zip(recipe["data"].items(), polylines)):
            with self.subTest(series=name):
                self.assertIn(name, texts)
                self.assertEqual(line.get("stroke"), recipe["aesthetics"]["palette"][index])
                self.assertEqual(bool(line.get("stroke-dasharray")), index != 0)
                coords = [tuple(map(float, item.split(","))) for item in line.get("points").split()]
                self.assertEqual(len(coords), len(values))
                for i, ((x, y), value) in enumerate(zip(coords, values)):
                    self.assertAlmostEqual(x, 116 + 382 * i / (len(values) - 1), delta=0.001)
                    self.assertAlmostEqual(5 * (423 - y) / 229, value, delta=0.00003)
                    if index == 0:
                        self.assertTrue(any(
                            abs(float(circle.get("cx")) - x) <= 0.001
                            and abs(float(circle.get("cy")) - y) <= 0.001
                            and circle.get("fill") == line.get("stroke")
                            for circle in svg.findall("s:circle", ns)
                        ))
                    else:
                        self.assertTrue(any(
                            path.get("d") == f"M{x:.3f} {y - 6:.3f}l6 11h-12Z"
                            and path.get("fill") == line.get("stroke")
                            for path in svg.findall("s:path", ns)
                        ))
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for path in (relative, source_path, "ui/tri_repo_console.html"):
            self.assertIn(f"]({path})", readme)
            self.assertTrue((ROOT / path).is_file())
        self.assertIn(f"]({image.name})", (image.parent / "README.md").read_text(encoding="utf-8"))



if __name__ == "__main__":
    unittest.main()

