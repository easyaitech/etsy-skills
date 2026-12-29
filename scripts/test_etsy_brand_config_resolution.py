import tempfile
from pathlib import Path
import unittest

from resolve_etsy_brand_config import candidate_configs, parse_brand_config, resolve_brand_config, shared_dir_from_skill_entry


class BrandConfigResolutionTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.shared = Path(temp.name)
        (self.shared / "etsy-brand-config.md").write_text("# generic\n", encoding="utf-8")
        (self.shared / "fublessings-etsy-brand-config.md").write_text(
            "\n".join([
                "# FuBlessings",
                "- `store_key`: `fublessings`",
                "- `store_names`: `FuBlessings`, `Fublessings`",
                "- `store_aliases`: `fublessings etsy`",
            ]),
            encoding="utf-8",
        )
        (self.shared / "othershop-etsy-brand-config.md").write_text(
            "\n".join([
                "# Other Shop",
                "- `store_key`: `othershop`",
                "- `store_names`: `Other Shop`",
            ]),
            encoding="utf-8",
        )

    def test_candidate_configs_skip_generic_contract(self):
        names = [path.name for path in candidate_configs(self.shared)]
        self.assertEqual(names, ["fublessings-etsy-brand-config.md", "othershop-etsy-brand-config.md"])

    def test_explicit_matching_config_wins(self):
        config, reason = resolve_brand_config(
            self.shared,
            ["FuBlessings"],
            explicit_path=self.shared / "fublessings-etsy-brand-config.md",
        )
        self.assertEqual(reason, "explicit-match")
        self.assertEqual(config.path.name, "fublessings-etsy-brand-config.md")

    def test_explicit_mismatch_is_rejected(self):
        config, reason = resolve_brand_config(
            self.shared,
            ["Other Shop"],
            explicit_path=self.shared / "fublessings-etsy-brand-config.md",
        )
        self.assertIsNone(config)
        self.assertEqual(reason, "explicit-mismatch")

    def test_auto_match_uses_known_store_identity(self):
        config, reason = resolve_brand_config(self.shared, ["FuBlessings"])
        self.assertEqual(reason, "auto-match")
        self.assertEqual(config.path.name, "fublessings-etsy-brand-config.md")

    def test_unknown_store_does_not_guess(self):
        config, reason = resolve_brand_config(self.shared, [])
        self.assertIsNone(config)
        self.assertEqual(reason, "unknown-store")

    def test_other_store_isolated_from_fublessings(self):
        config, reason = resolve_brand_config(self.shared, ["Different Brand"])
        self.assertIsNone(config)
        self.assertEqual(reason, "no-match")

    def test_ambiguous_match_stops_auto_apply(self):
        (self.shared / "fublessings-alt-etsy-brand-config.md").write_text(
            "\n".join([
                "# FuBlessings alt",
                "- `store_key`: `fublessings-alt`",
                "- `store_aliases`: `FuBlessings`",
            ]),
            encoding="utf-8",
        )
        config, reason = resolve_brand_config(self.shared, ["FuBlessings"])
        self.assertIsNone(config)
        self.assertEqual(reason, "ambiguous")

    def test_parser_falls_back_to_filename_token(self):
        bare = self.shared / "minimalstore-etsy-brand-config.md"
        bare.write_text("# bare\n", encoding="utf-8")
        parsed = parse_brand_config(bare)
        self.assertIn("minimalstore", parsed.tokens)


class SkillEntrySharedLookupTest(unittest.TestCase):
    def test_plain_directory_uses_its_sibling_shared(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name) / "bundle"
        skill = root / "etsy-product-definition"
        shared = root / "shared"
        skill.mkdir(parents=True)
        shared.mkdir()
        self.assertEqual(shared_dir_from_skill_entry(skill), shared.resolve())

    def test_symlink_entry_uses_real_skill_roots_shared(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        real_root = base / "real-bundle"
        real_skill = real_root / "etsy-product-definition"
        real_shared = real_root / "shared"
        entry_root = base / "entry-skills"
        entry_skill = entry_root / "etsy-product-definition"
        real_skill.mkdir(parents=True)
        real_shared.mkdir()
        entry_root.mkdir()
        entry_skill.symlink_to(real_skill, target_is_directory=True)
        self.assertFalse((entry_root / "shared").exists())
        self.assertEqual(shared_dir_from_skill_entry(entry_skill), real_shared.resolve())


if __name__ == "__main__":
    unittest.main()
