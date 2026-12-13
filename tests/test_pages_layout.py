"""Contract tests for folder-based GitHub Pages Wiki-style layout (_config.yml, _layouts, _includes, docs/download.md)."""
from __future__ import annotations

import html
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestGitHubPagesWikiLayout(unittest.TestCase):
    def test_config_yml_enables_default_layout_and_excludes_code_dirs(self):
        cfg = (ROOT / "_config.yml").read_text(encoding="utf-8")
        self.assertIn("title: BambuForge", cfg)
        self.assertIn("baseurl: /BambuForge", cfg)
        self.assertIn("url: https://mlgitdev.github.io", cfg)
        self.assertIn("markdown: kramdown", cfg)
        self.assertIn("input: GFM", cfg)
        self.assertIn("hard_wrap: false", cfg)
        self.assertIn("layout: default", cfg)
        # Rely only on GitHub Pages built-in default plugins (no custom plugins key)
        self.assertNotRegex(cfg, r"(?m)^plugins\s*:")
        for excluded in (
            ".agents",
            ".github",
            ".venv",
            ".worktrees",
            "scripts",
            "tests",
            "AGENTS.md",
            "CONTRIBUTING.md",
            "VERSION",
            "build.ps1",
            "requirements.txt",
        ):
            self.assertIn(excluded, cfg)
        # assets/ and profiles/ (contains profiles/guides/*.png) must NOT be excluded so images load on Pages
        self.assertNotIn("\n  - assets\n", cfg)
        self.assertNotIn("\n  - profiles\n", cfg)

    def test_default_layout_wires_styles_sidebar_content_and_footer(self):
        layout = (ROOT / "_layouts" / "default.html").read_text(encoding="utf-8")
        self.assertIn("{% include styles.html %}", layout)
        self.assertIn("{% include sidebar.html %}", layout)
        self.assertIn("{{ content }}", layout)
        self.assertIn("{% include footer.html %}", layout)
        self.assertIn("<details", layout)
        self.assertIn("'/download/' | relative_url", layout)
        self.assertIn("https://github.com/mlgitdev/BambuForge", layout)

    def test_styles_preserves_desktop_tables_and_responsive_images(self):
        styles = (ROOT / "_includes" / "styles.html").read_text(encoding="utf-8")
        self.assertIn("272px", styles)
        self.assertIn("max-width: 100%", styles)
        self.assertIn("height: auto", styles)
        self.assertIn("width: 100%", styles)
        media_idx = styles.find("@media (max-width: 980px)")
        self.assertGreater(media_idx, 0)
        # display: block; overflow-x: auto; for tables must only appear under the mobile media query
        self.assertNotIn("display: block; overflow-x: auto;", styles[:media_idx])
        self.assertIn("display: block; overflow-x: auto;", styles[media_idx:])

    def test_sidebar_internal_links_resolve_to_existing_repo_pages(self):
        sidebar = (ROOT / "_includes" / "sidebar.html").read_text(encoding="utf-8")
        paths = re.findall(r"\{\{\s*'([^']+)'\s*\|\s*relative_url\s*\}\}", sidebar)
        self.assertGreaterEqual(len(paths), 7)
        for raw_p in paths:
            p = html.unescape(raw_p)
            if p == "/":
                self.assertTrue((ROOT / "README.md").is_file())
            elif p == "/download/":
                self.assertTrue((ROOT / "docs" / "download.md").is_file())
            else:
                rel = p.lstrip("/")
                target = ROOT / f"{rel}.md"
                self.assertTrue(target.is_file(), f"Sidebar link '{p}' does not resolve to {target}")

    def test_footer_contains_wiki_parity_links(self):
        footer = (ROOT / "_includes" / "footer.html").read_text(encoding="utf-8")
        self.assertIn("BambuForge", footer)
        self.assertIn("@mlgitdev", footer)
        self.assertIn("/download/", footer)
        self.assertIn("https://github.com/mlgitdev/BambuForge", footer)
        self.assertIn("https://github.com/mlgitdev/BambuForge/releases", footer)

    def test_download_hub_has_clone_onboarding_and_release_api(self):
        dl = (ROOT / "docs" / "download.md").read_text(encoding="utf-8")
        self.assertIn("layout: default", dl)
        self.assertIn("permalink: /download/", dl)
        self.assertIn("git clone https://github.com/mlgitdev/BambuForge.git", dl)
        self.assertIn("How do I use this repository?", dl)
        self.assertIn("Help me get started", dl)
        self.assertIn("Help me set up BambuForge for my printer", dl)
        self.assertIn("https://api.github.com/repos/mlgitdev/BambuForge/releases/latest", dl)
        self.assertIn("https://github.com/mlgitdev/BambuForge/releases/latest", dl)

    def test_sdd_documents_pages_wiki_layout(self):
        sdd = (ROOT / "SDD.md").read_text(encoding="utf-8")
        self.assertIn("_config.yml", sdd)
        self.assertIn("_layouts/default.html", sdd)
        self.assertIn("sidebar.html", sdd)
        self.assertIn("footer.html", sdd)
        self.assertIn("docs/download.md", sdd)

    def test_all_published_markdown_tables_are_kramdown_valid(self):
        md_files = [
            ROOT / "README.md",
            ROOT / "SDD.md",
            ROOT / "FILAMENTS.md",
            ROOT / "SPEED_TUNING_GUIDE.md",
            ROOT / "TPU_P2S_VISUAL_GUIDE.md",
        ]
        for subdir in ("docs", "examples"):
            sub = ROOT / subdir
            if sub.is_dir():
                md_files.extend(sorted(sub.rglob("*.md")))

        violations = []
        for path in md_files:
            if not path.is_file() or path.name == "AGENTS.md":
                continue
            lines = path.read_text(encoding="utf-8").splitlines()
            for idx, line in enumerate(lines, 1):
                stripped = line.strip()
                if stripped.startswith("|") and ("\u2014" in stripped or "\u2013" in stripped) and re.fullmatch(r"[\s|:\-\u2014\u2013]+", stripped):
                    violations.append(f"{path.relative_to(ROOT)}:{idx} non-ASCII table delimiter")
                if idx > 1 and stripped.startswith("|") and stripped.endswith("|") and stripped.count("|") >= 3:
                    prev = lines[idx - 2].strip()
                    if prev and not prev.startswith("|") and not prev.startswith("<!--"):
                        if idx < len(lines) and re.fullmatch(r"[\s|:\-\u2014\u2013]+", lines[idx].strip()):
                            violations.append(f"{path.relative_to(ROOT)}:{idx} missing blank line before pipe table")
                if re.match(r'^<div\s+align=["\']center["\']\s*>$', stripped, re.IGNORECASE):
                    violations.append(f'{path.relative_to(ROOT)}:{idx} <div align="center"> missing markdown="1" for Kramdown')
        self.assertEqual(violations, [], f"Kramdown Markdown formatting errors found: {violations}")

    def test_repo_sync_skill_supports_github_pages(self):
        sync_py = (ROOT / ".agents" / "skills" / "bambuforge-repo-sync" / "scripts" / "sync_to_bambuforge.py").read_text(encoding="utf-8")
        sync_md = (ROOT / ".agents" / "skills" / "bambuforge-repo-sync" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("PAGES_PRESERVED_PATHS", sync_py)
        self.assertIn("validate_github_pages", sync_py)
        self.assertIn("docs/download.md", sync_md)
        self.assertIn("_includes/sidebar.html", sync_md)


if __name__ == "__main__":
    unittest.main()
