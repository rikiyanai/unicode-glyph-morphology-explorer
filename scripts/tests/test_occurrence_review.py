from __future__ import annotations

import contextlib
import copy
import io
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

from PIL import Image, ImageChops

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import occurrence_review as review
import glyph_families_viewer as viewer


class OccurrenceReviews(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc, cls.manifest = review.load()
        cls.records = review.addressed_reviews(cls.doc, cls.manifest)

    def test_bindings_and_explicit_scope(self):
        self.assertEqual(len(self.doc["sources"]), 8)
        self.assertEqual(len(self.records), 33)
        self.assertIn("not a corpus-wide classifier", self.doc["scope"].lower())
        self.assertIn("unreviewed", self.doc["unreviewed_policy"])
        self.assertEqual(self.manifest["font_sha256"],
                         json.loads((review.BASE / "role_lookup.v1.json").read_text())["font_sha256"])
        for source in self.manifest["sources"].values():
            self.assertEqual(source["partition"], "train")
            snapshot = json.loads((review.ROOT / f"assets/glyphs/corpus/aahub_{source['corpus']}_train.sjis_combos.v1.json").read_text())
            self.assertEqual(source["archive_commit"], snapshot["archive_commit"])
            self.assertEqual(source["split_sha256"], snapshot["split_sha256"])
            self.assertIn("not original screenshot", source["image_kind"])
            self.assertTrue(source["source_index_text_verified"])
            self.assertEqual(source["missing_font_codepoints"], [])

    def test_every_selection_is_exact_and_addressed(self):
        for record in self.records:
            source = self.manifest["sources"][record["source"]]
            rows = (review.BASE / source["text_path"]).read_text().rstrip("\n").split("\n")
            for span in record["spans"]:
                self.assertEqual(rows[span["row"] - 1][span["start_cp"]:span["end_cp"]], span["text"])
                self.assertGreater(span["pen_end_x"], span["pen_x"])

    def test_crops_preserve_registered_source_pixels(self):
        for record in self.records:
            region = self.manifest["regions"][record["id"]]
            source = self.manifest["sources"][record["source"]]
            with Image.open(review.BASE / source["image_path"]) as whole, \
                    Image.open(review.BASE / region["image_path"]) as crop:
                reference = whole.crop(tuple(region["source_pixel_rect"])).convert("L")
                self.assertIsNone(ImageChops.difference(reference, crop.convert("L")).getbbox())
                self.assertEqual(crop.size, (region["width"], region["height"]))

    def test_same_i_has_lettering_hatching_and_fold_uses(self):
        found = {}
        for record in self.records:
            for span in record["spans"]:
                if "i" in span["text"]:
                    cp = span["start_cp"] + span["text"].index("i")
                    found[record["id"]] = review.lookup(self.doc, self.manifest, record["source"], span["row"], cp)
        self.assertEqual(found["caption-basement"]["use"], "lettering")
        self.assertIn("surface_hatching", found["city-vertical-hatching"]["passage_roles"])
        self.assertIn("fold_crease", found["madonna-narrow-stems"]["passage_roles"])
        self.assertIn("not individual ink strokes", found["madonna-narrow-stems"]["role_scope"])

    def test_known_drawing_kana_and_kanji_are_positive_occurrences(self):
        wanted = {"し", "川", "ﾊ", "人", "て", "寸", "心", "ハ"}
        found = set()
        for record in self.records:
            for span in record["spans"]:
                for offset, ch in enumerate(span["text"]):
                    if ch in wanted:
                        value = review.lookup(self.doc, self.manifest, record["source"], span["row"], span["start_cp"] + offset)
                        self.assertEqual(value["use"], "drawing")
                        found.add(ch)
        self.assertEqual(found, wanted)

    def test_another_identical_i_stays_unreviewed(self):
        record = next(r for r in self.records if r["id"] == "city-vertical-hatching")
        span = record["spans"][0]
        source = self.manifest["sources"][record["source"]]
        rows = (review.BASE / source["text_path"]).read_text().splitlines()
        self.assertEqual(rows[span["row"] - 1][span["end_cp"]], "i")
        value = review.lookup(self.doc, self.manifest, record["source"], span["row"], span["end_cp"])
        self.assertEqual(value["use"], "unreviewed")
        self.assertEqual(value["passage_roles"], [])

    def test_protected_paper_is_explicit_not_automatic(self):
        record = next(r for r in self.records if r["id"] == "smoke-enclosed-paper")
        span = record["spans"][0]
        value = review.lookup(self.doc, self.manifest, record["source"], span["row"], span["start_cp"])
        self.assertEqual(value["use"], "spacing")
        self.assertEqual(value["passage_roles"], ["opening_paper_gap"])
        self.assertEqual(review.lookup(self.doc, self.manifest, "smoke153", 2, 0)["use"], "unreviewed")

    def test_shared_ink_and_contextual_uncertainty_survive(self):
        shared = next(r for r in self.records if r["id"] == "round72-shared-ha")
        self.assertEqual(set(shared["roles"]), {"return_base", "flank"})
        self.assertEqual(shared["confidence"], "medium")
        self.assertIn("intact glyph", shared["reading"])
        self.assertTrue(any(r["confidence"] == "medium" for r in self.records))

    def test_ambiguous_missing_and_conflicting_selections_fail(self):
        with self.assertRaisesRegex(ValueError, "not unique"):
            review.resolve(["iiii"], {"row": 1, "text": "ii"})
        with self.assertRaisesRegex(ValueError, "not unique"):
            review.resolve(["iiii"], {"row": 1, "text": "missing"})
        doc = copy.deepcopy(self.doc)
        bad = copy.deepcopy(doc["reviews"][0]); bad["id"] = "wrong-use"; bad["use"] = "drawing"
        doc["reviews"].append(bad)
        with self.assertRaisesRegex(ValueError, "conflicting occurrence"):
            review.addressed_reviews(doc, self.manifest)

    def test_coverage_is_bounded_not_a_complete_corpus_claim(self):
        result = review.coverage(self.doc, self.manifest)
        self.assertGreater(result["reviewed_codepoint_addresses"], 300)
        self.assertGreater(result["unreviewed_codepoint_addresses"], result["reviewed_codepoint_addresses"])
        self.assertEqual(sum(result["reviewed_use_counts"].values()), result["reviewed_codepoint_addresses"])

    def test_live_viewer_query_needs_no_discovery_cache(self):
        out = io.StringIO()
        with mock.patch.object(viewer.ga, "Corpus", side_effect=AssertionError("discovery cache used")), \
                mock.patch.object(sys, "argv", ["viewer", "--mode", "reviewed", "--glyph", "i", "--dump"]), \
                contextlib.redirect_stdout(out):
            self.assertEqual(viewer.main(), 0)
        text = out.getvalue()
        for phrase in ("caption-basement", "city-vertical-hatching", "madonna-narrow-stems",
                       "OCCURRENCE USE: lettering", "surface_hatching", "fold_crease", "UNREVIEWED", "SELECTED row"):
            self.assertIn(phrase, text)


    def test_transfer_is_whole_passage_not_vertical_glyph_prior(self):
        result = review.construction_evidence(self.doc, self.manifest,
                                             role="flank", organization="path_led")
        records = {r["id"]: r for r in result["passages"]}
        self.assertIn("round72-changing-construction", records)
        self.assertNotIn("city-vertical-hatching", records)
        self.assertNotIn("caption-basement", records)
        original = next(r for r in self.records if r["id"] == "round72-changing-construction")
        self.assertEqual(records[original["id"]]["spans"], original["spans"])
        self.assertEqual(records[original["id"]]["paper"], original["paper"])
        text = "".join(s["text"] for s in records[original["id"]]["spans"])
        for needed in ("-―-", "／", "|", "＼", "‐--‐"):
            self.assertIn(needed, text)
        self.assertIn("not renderer admission", result["transfer_limit"])
        for record in result["passages"]:
            self.assertIn("source_binding", record)
            self.assertIn("native_crop", record)
            self.assertTrue({"score", "weight", "frequency", "glyph_prior"}.isdisjoint(record))

    def test_hatch_and_fold_stems_remain_valid_only_in_their_contexts(self):
        hatch = review.construction_evidence(self.doc, self.manifest,
                                            role="surface_hatching", organization="region_led")
        ids = [r["id"] for r in hatch["passages"]]
        self.assertEqual(ids.count("city-vertical-hatching"), 1)
        stem = next(r for r in hatch["passages"] if r["id"] == "city-vertical-hatching")
        self.assertEqual(stem["spans"][0]["text"], "i" * 16)
        self.assertNotIn("madonna-narrow-stems", ids)
        fold = review.construction_evidence(self.doc, self.manifest,
                                           role="fold_crease", organization="coupled")
        self.assertIn("madonna-narrow-stems", [r["id"] for r in fold["passages"]])
        self.assertNotIn("city-vertical-hatching", [r["id"] for r in fold["passages"]])
        self.assertNotIn("caption-basement", [r["id"] for r in fold["passages"]])

    def test_glyph_filter_cannot_be_exported_as_construction_permission(self):
        for ch in ("i", "l", "|", "川"):
            with self.assertRaisesRegex(ValueError, "discovery only"):
                review.construction_evidence(self.doc, self.manifest,
                                             role="flank", organization="path_led", glyph=ch)
        with self.assertRaisesRegex(ValueError, "unknown"):
            review.construction_evidence(self.doc, self.manifest,
                                         role="everything", organization="path_led")
        with self.assertRaisesRegex(ValueError, "requires"):
            review.construction_evidence(self.doc, self.manifest, role="flank", organization="label")
        for argv in (["--evidence", "--glyph", "i", "--role", "flank", "--organization", "path_led"],
                     ["--evidence"], ["--glyph", "il"]):
            with mock.patch.object(sys, "argv", ["review", *argv]), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as failure:
                    review.main()
                self.assertEqual(failure.exception.code, 2)

    def test_comparison_sheet_preserves_each_native_crop_pixel(self):
        comparison = self.manifest["upright_comparison"]
        self.assertEqual(len(comparison["panels"]), 6)
        with Image.open(review.BASE / comparison["image_path"]) as sheet:
            for panel in comparison["panels"]:
                region = self.manifest["regions"][panel["review_id"]]
                with Image.open(review.BASE / region["image_path"]) as crop:
                    actual = sheet.crop(tuple(panel["source_crop_rect"])).convert("RGB")
                    self.assertEqual(actual.size, crop.size)
                    self.assertIsNone(ImageChops.difference(actual, crop.convert("RGB")).getbbox())


if __name__ == "__main__":
    unittest.main()
