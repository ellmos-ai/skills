from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPOSITORY_ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = REPOSITORY_ROOT / "registry" / "components.json"
PUBLIC_FIELDS = {
    "id",
    "name",
    "type",
    "category",
    "path",
    "version",
    "status",
    "description",
    "languages",
    "localizations",
}
OPTIONAL_THIRD_PARTY_FIELDS = {
    "third_party",
    "upstream",
    "license",
}
PRIVATE_FIELDS = {
    "ownership",
    "privacy",
    "fork",
    "branch",
    "warnings",
    "content_hash",
    "provenance",
    "git_commit",
}


import build_public_registry as registry_builder
from build_public_registry import (
    DEFAULT_SOURCE_MANIFEST,
    LANGUAGE_CODES,
    SourceManifestError,
    available_languages,
    build_registry,
    canonical_core_language_errors,
    git_skill_artifacts,
    list_public_skill_files,
    read_frontmatter,
    resolve_source_files,
    serialized_registry,
    serialized_source_manifest,
    unknown_language_variant_errors,
    unquote,
    validate_source_manifest,
)

MODULE_PATH = REPOSITORY_ROOT / "testing" / "skill_frontmatter_gate.py"
_SPEC = importlib.util.spec_from_file_location("skill_frontmatter_gate", MODULE_PATH)
assert _SPEC is not None and _SPEC.loader is not None
frontmatter_gate = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(frontmatter_gate)


class PublicRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))

    def test_registry_description_matches_independent_reparse(self) -> None:
        """Cross-checks every registry description against
        skill_frontmatter_gate.extract_scalar() -- a decoder with its own,
        separately-written implementation (not imported from or sharing code
        with build_public_registry.py's read_frontmatter()), so a bug shared
        by both readers can't silently agree with itself. Named by the
        skills#46 reviewer: catches multi-line double-quoted values and the
        `>+`/`|+` chomping indicators specifically."""
        mismatches = []
        for component in self.registry["components"]:
            path = REPOSITORY_ROOT / component["path"]
            text = path.read_text(encoding="utf-8")
            split = frontmatter_gate.split_frontmatter(text)
            self.assertIsNotNone(split, component["path"])
            fm, _ = split
            # A marker/stub file with no description key at all (e.g. an
            # unmigrated lang-only primary) reads as None here vs. "" in the
            # registry -- both mean "no description", not a mismatch.
            independent = frontmatter_gate.extract_scalar(fm, "description") or ""
            if independent != component["description"]:
                mismatches.append((component["path"], independent, component["description"]))
        self.assertEqual(mismatches, [])

    def test_registry_descriptions_have_no_corrupted_escapes(self) -> None:
        """Review fix (skills#46 review, blocker 2): a naive quote
        strip left YAML double-quoted escapes (`\\"`) untouched, and the next
        json.dumps() doubled them into `\\\\"` -- corrupting 7 descriptions
        (game-design, rbx-dev, rbx-studio, rojo, skill-explorer, law-checker,
        lebende-verfassung). No component description may contain a literal
        backslash-quote or start/end with a stray quote character."""
        for component in self.registry["components"]:
            description = component["description"]
            self.assertNotIn('\\"', description, component["name"])
            self.assertFalse(description.startswith('"'), component["name"])
            self.assertFalse(description.endswith('"'), component["name"])

    def test_unquote_resolves_double_quoted_escapes(self) -> None:
        self.assertEqual(
            unquote('"Routes to tools: A and B"'),
            "Routes to tools: A and B",
        )
        self.assertEqual(
            unquote('"He said \\"hi\\" to me"'),
            'He said "hi" to me',
        )
        self.assertEqual(unquote("'It''s fine'"), "It's fine")
        self.assertEqual(unquote("no quotes here"), "no quotes here")

    def test_public_schema_language_enum_matches_generator_contract(self) -> None:
        schema = json.loads(
            (REPOSITORY_ROOT / "schemas" / "public-component-v1.schema.json").read_text(
                encoding="utf-8"
            )
        )
        allowed = schema["properties"]["components"]["items"]["properties"]["languages"][
            "items"
        ]["enum"]
        self.assertEqual(list(LANGUAGE_CODES), allowed)

    def test_registry_matches_public_skill_tree(self) -> None:
        public_paths = set()
        for path in list_public_skill_files():
            if path.parent.parent.name.startswith("_"):
                continue
            metadata = read_frontmatter(path)
            visibility = str(metadata.get("visibility") or "public").strip().lower()
            if visibility in {"private", "private-only", "private profile", "no-push"}:
                continue
            public_paths.add(path.relative_to(REPOSITORY_ROOT).as_posix())

        registry_paths = {item["path"] for item in self.registry["components"]}
        self.assertEqual(public_paths, registry_paths)
        self.assertEqual(len(public_paths), self.registry["summary"]["component_count"])

    def test_components_expose_only_public_discovery_fields(self) -> None:
        for component in self.registry["components"]:
            if component.get("third_party") is True:
                self.assertTrue(PUBLIC_FIELDS.issubset(component))
                self.assertTrue(
                    set(component).issubset(PUBLIC_FIELDS | OPTIONAL_THIRD_PARTY_FIELDS)
                )
            else:
                self.assertEqual(PUBLIC_FIELDS, set(component))
            self.assertTrue(PRIVATE_FIELDS.isdisjoint(component))

    def test_versioned_source_manifest_matches_active_authority(self) -> None:
        resolved, authority = resolve_source_files()
        self.assertEqual(
            serialized_source_manifest(resolved),
            DEFAULT_SOURCE_MANIFEST.read_text(encoding="utf-8"),
        )
        if authority == "git":
            self.assertEqual(git_skill_artifacts(), resolved)
        else:
            self.assertEqual(
                validate_source_manifest(DEFAULT_SOURCE_MANIFEST),
                resolved,
            )

    def test_gitless_public_archive_uses_versioned_source_manifest(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            root = Path(temporary)
            canonical = self._write_example_skill(root, "example")
            english = canonical.parent / "SKILL.en.md"
            english.write_text("---\nname: example\nlanguage: en\n---\n", encoding="utf-8")
            files = [
                "skills/dev/example/SKILL.en.md",
                "skills/dev/example/SKILL.md",
            ]
            manifest = root / "registry" / "public-skill-files.json"
            manifest.parent.mkdir()
            manifest.write_text(serialized_source_manifest(files), encoding="utf-8")

            with self._gitless_root(root):
                resolved, authority = resolve_source_files()
                registry = build_registry(resolved)

            self.assertEqual("manifest", authority)
            self.assertEqual(files, resolved)
            self.assertEqual(1, registry["summary"]["component_count"])
            self.assertEqual(["de", "en"], registry["components"][0]["languages"])

    def test_gitless_enriched_projection_ignores_unmanifested_extras(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            root = Path(temporary)
            self._write_example_skill(root, "public-example")
            self._write_example_skill(root, "projection-only")
            files = ["skills/dev/public-example/SKILL.md"]
            manifest = root / "registry" / "public-skill-files.json"
            manifest.parent.mkdir()
            manifest.write_text(serialized_source_manifest(files), encoding="utf-8")

            with self._gitless_root(root):
                resolved, authority = resolve_source_files()
                registry = build_registry(resolved)

            self.assertEqual("manifest", authority)
            self.assertEqual(["public-example"], [item["name"] for item in registry["components"]])

    def test_gitless_write_is_refused(self) -> None:
        """Ohne Git-Autorität darf kein Katalog geschrieben werden.

        Sonst regeneriert ein Lauf in einer veralteten Arbeitskopie still einen
        falschen Katalog -- ein dort zurückgebliebenes SKILL.md ohne
        ``visibility`` wirft einen öffentlichen Skill fail-closed heraus.
        """
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            root = Path(temporary)
            self._write_example_skill(root, "example")
            files = ["skills/dev/example/SKILL.md"]
            manifest = root / "registry" / "public-skill-files.json"
            manifest.parent.mkdir()
            manifest.write_text(serialized_source_manifest(files), encoding="utf-8")
            output = root / "registry" / "components.json"

            with self._gitless_root(root), mock.patch.object(
                sys,
                "argv",
                [
                    "build_public_registry.py",
                    "--output",
                    str(output),
                    "--source-manifest",
                    str(manifest),
                ],
            ):
                self.assertEqual(1, registry_builder.main())

            self.assertFalse(output.exists())

    def test_source_manifest_rejects_missing_manifested_file(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            root = Path(temporary)
            files = ["skills/dev/missing/SKILL.md"]
            manifest = root / "registry" / "public-skill-files.json"
            manifest.parent.mkdir(parents=True)
            manifest.write_text(serialized_source_manifest(files), encoding="utf-8")

            with self.assertRaisesRegex(SourceManifestError, "missing manifested file"):
                validate_source_manifest(manifest, repository_root=root)

    def test_source_manifest_rejects_unsafe_path(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            root = Path(temporary)
            manifest = root / "registry" / "public-skill-files.json"
            manifest.parent.mkdir(parents=True)
            manifest.write_text(
                json.dumps(
                    {
                        "schema_version": "public-skill-files-v1",
                        "generated_by": "build_public_registry.py",
                        "file_count": 1,
                        "files": ["skills/dev/../../private/SKILL.md"],
                    }
                ),
                encoding="utf-8",
            )

            with self.assertRaisesRegex(SourceManifestError, "unsafe or irrelevant"):
                validate_source_manifest(manifest, repository_root=root)

    def test_source_manifest_detects_git_authority_drift(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            root = Path(temporary)
            canonical = self._write_example_skill(root, "example")
            files = ["skills/dev/example/SKILL.md"]
            manifest = root / "registry" / "public-skill-files.json"
            manifest.parent.mkdir()
            manifest.write_text(serialized_source_manifest(files), encoding="utf-8")
            self.assertTrue(canonical.is_file())

            with self.assertRaisesRegex(SourceManifestError, "does not match git authority"):
                validate_source_manifest(
                    manifest,
                    repository_root=root,
                    expected_files=files + ["skills/dev/new-public/SKILL.md"],
                )

    def test_core_language_audit_requires_flat_de_en_pair(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            root = Path(temporary)
            skill_dir = root / "skills" / "dev" / "example"
            skill_dir.mkdir(parents=True)
            canonical = skill_dir / "SKILL.md"
            canonical.write_text(
                "---\nname: example\nlanguage: en\nvisibility: public\n---\n",
                encoding="utf-8",
            )
            legacy = skill_dir / "EN"
            legacy.mkdir()
            (legacy / "SKILL.md").write_text(
                "---\nname: example\nlanguage: en\n---\n",
                encoding="utf-8",
            )

            errors = canonical_core_language_errors([canonical])

            self.assertEqual(2, len(errors))
            self.assertTrue(any("language: de" in error for error in errors))
            self.assertTrue(any("missing canonical sibling SKILL.en.md" in error for error in errors))

    def test_core_language_audit_accepts_flat_de_en_pair(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            root = Path(temporary)
            skill_dir = root / "skills" / "dev" / "example"
            skill_dir.mkdir(parents=True)
            canonical = skill_dir / "SKILL.md"
            canonical.write_text(
                "---\nname: example\nlanguage: de\nvisibility: public\n---\n",
                encoding="utf-8",
            )
            (skill_dir / "SKILL.en.md").write_text(
                "---\nname: example\nlanguage: en\n---\n",
                encoding="utf-8",
            )

            self.assertEqual([], canonical_core_language_errors([canonical]))

    def test_world_language_files_are_discovered_in_catalog_order(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            skill_dir = Path(temporary) / "example"
            skill_dir.mkdir()
            for code in LANGUAGE_CODES[1:]:
                (skill_dir / f"SKILL.{code}.md").write_text("", encoding="utf-8")

            self.assertEqual(
                list(LANGUAGE_CODES),
                available_languages(skill_dir, {"language": "de"}),
            )

    def test_legacy_language_directories_remain_discoverable(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            skill_dir = Path(temporary) / "example"
            (skill_dir / "FR").mkdir(parents=True)
            (skill_dir / "FR" / "SKILL.md").write_text("", encoding="utf-8")
            (skill_dir / "hi").mkdir()
            (skill_dir / "hi" / "SKILL.md").write_text("", encoding="utf-8")

            self.assertEqual(
                ["de", "fr", "hi"],
                available_languages(skill_dir, {"language": "de"}),
            )

    def test_unknown_language_suffixes_and_legacy_directories_are_reported(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            skill_dir = Path(temporary) / "example"
            skill_dir.mkdir()
            (skill_dir / "SKILL.it.md").write_text("", encoding="utf-8")
            (skill_dir / "IT").mkdir()
            (skill_dir / "IT" / "SKILL.md").write_text("", encoding="utf-8")

            errors = unknown_language_variant_errors(skill_dir)

            self.assertEqual(2, len(errors))
            self.assertTrue(any("SKILL.it.md" in error for error in errors))
            self.assertTrue(any("IT/SKILL.md" in error for error in errors))

    def test_check_fails_when_git_authority_adds_public_language_file(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            root = Path(temporary)
            skill_dir = root / "skills" / "dev" / "example"
            skill_dir.mkdir(parents=True)
            canonical = skill_dir / "SKILL.md"
            canonical.write_text(
                "---\nname: example\ntype: skill\nlanguage: de\nvisibility: public\n---\n",
                encoding="utf-8",
            )
            manifest = root / "registry" / "public-skill-files.json"
            manifest.parent.mkdir()
            initial_files = ["skills/dev/example/SKILL.md"]
            manifest.write_text(
                serialized_source_manifest(initial_files),
                encoding="utf-8",
            )
            output = root / "components.json"
            output.write_text(
                serialized_registry(initial_files, repository_root=root),
                encoding="utf-8",
            )
            french = skill_dir / "SKILL.fr.md"
            french.write_text("---\nname: example\nlanguage: fr\n---\n", encoding="utf-8")
            changed_files = initial_files + ["skills/dev/example/SKILL.fr.md"]

            with (
                mock.patch.object(
                    registry_builder,
                    "REPOSITORY_ROOT",
                    root,
                ),
                mock.patch.object(
                    registry_builder,
                    "SKILLS_ROOT",
                    root / "skills",
                ),
                mock.patch.object(
                    registry_builder,
                    "git_skill_artifacts",
                    return_value=changed_files,
                ),
                mock.patch.object(
                    sys,
                    "argv",
                    [
                        "build_public_registry.py",
                        "--check",
                        "--output",
                        str(output),
                        "--source-manifest",
                        str(manifest),
                    ],
                ),
            ):
                self.assertEqual(1, registry_builder.main())

    def test_read_frontmatter_reads_metadata_with_priority_and_top_level_fallback(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPOSITORY_ROOT) as temporary:
            root = Path(temporary)
            new_skill = root / "skills" / "dev" / "new-fmt" / "SKILL.md"
            new_skill.parent.mkdir(parents=True)
            new_skill.write_text(
                "---\n"
                "name: new-fmt\n"
                'description: "Use when testing metadata registry."\n'
                "license: MIT\n"
                "metadata:\n"
                "  type: protocol\n"
                "  version: 2.3.4\n"
                "  status: stable\n"
                "  language: de\n"
                "  visibility: public\n"
                "  author: Lukas Geiger\n"
                "---\n",
                encoding="utf-8",
            )
            mixed_skill = root / "skills" / "dev" / "mixed-fmt" / "SKILL.md"
            mixed_skill.parent.mkdir(parents=True)
            mixed_skill.write_text(
                "---\n"
                "name: mixed-fmt\n"
                'description: "Use when both formats exist."\n'
                "version: 1.0.0\n"
                "status: active\n"
                "language: de\n"
                "visibility: private-only\n"
                "metadata:\n"
                "  version: 3.0.0\n"
                "  status: stable\n"
                "  visibility: public\n"
                "---\n",
                encoding="utf-8",
            )

            parsed_new = read_frontmatter(new_skill)
            self.assertEqual("protocol", parsed_new.get("type"))
            self.assertEqual("2.3.4", parsed_new.get("version"))
            self.assertEqual("stable", parsed_new.get("status"))
            self.assertEqual("de", parsed_new.get("language"))
            self.assertEqual("public", parsed_new.get("visibility"))

            parsed_mixed = read_frontmatter(mixed_skill)
            self.assertEqual("3.0.0", parsed_mixed.get("version"))
            self.assertEqual("stable", parsed_mixed.get("status"))
            self.assertEqual("public", parsed_mixed.get("visibility"))
            self.assertEqual("de", parsed_mixed.get("language"))

            registry = build_registry(
                ["skills/dev/new-fmt/SKILL.md", "skills/dev/mixed-fmt/SKILL.md"],
                repository_root=root,
            )
            by_name = {c["name"]: c for c in registry["components"]}
            self.assertEqual("2.3.4", by_name["new-fmt"]["version"])
            self.assertEqual("protocol", by_name["new-fmt"]["type"])
            self.assertEqual("3.0.0", by_name["mixed-fmt"]["version"])

    @staticmethod
    def _write_example_skill(root: Path, name: str) -> Path:
        canonical = root / "skills" / "dev" / name / "SKILL.md"
        canonical.parent.mkdir(parents=True)
        canonical.write_text(
            "---\n"
            f"name: {name}\n"
            "type: skill\n"
            "version: 1.0.0\n"
            "language: de\n"
            "visibility: public\n"
            "description: Example\n"
            "---\n",
            encoding="utf-8",
        )
        return canonical

    @staticmethod
    def _gitless_root(root: Path):
        return _GitlessRoot(root)


class _GitlessRoot:
    def __init__(self, root: Path) -> None:
        self._patches = [
            mock.patch.object(registry_builder, "REPOSITORY_ROOT", root),
            mock.patch.object(registry_builder, "SKILLS_ROOT", root / "skills"),
            mock.patch.object(registry_builder, "git_skill_artifacts", return_value=None),
        ]

    def __enter__(self):
        for patcher in self._patches:
            patcher.start()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        for patcher in reversed(self._patches):
            patcher.stop()


if __name__ == "__main__":
    unittest.main()
