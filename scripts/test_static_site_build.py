#!/usr/bin/env python3
"""Static site build: publication base marker, service worker build id and CSP contract."""
from __future__ import annotations

from pathlib import Path
import re
import shutil
import sys
import tempfile
import unittest

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.build_static_site import BUILD_TOKEN, build_id, build_static_site

REPO = Path(__file__).resolve().parent.parent


class StaticSiteBuildTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = Path(tempfile.mkdtemp(prefix="static-site-"))

    def tearDown(self) -> None:
        shutil.rmtree(self.temp, ignore_errors=True)

    def test_source_index_targets_dist_and_built_index_targets_root(self) -> None:
        source = (REPO / "index.html").read_text(encoding="utf-8")
        self.assertEqual(source.count('<meta name="rex-publication-base" content="dist/" />'), 1)
        build_static_site(REPO, self.temp)
        built = (self.temp / "index.html").read_text(encoding="utf-8")
        self.assertIn('<meta name="rex-publication-base" content="" />', built)
        self.assertNotIn('content="dist/"', built)
        # Everything else in index.html is copied verbatim.
        self.assertEqual(built.replace('content="" />', 'content="dist/" />', 1), source)

    def test_service_worker_is_copied_with_build_id(self) -> None:
        build_static_site(REPO, self.temp)
        worker = (self.temp / "sw.js").read_text(encoding="utf-8")
        self.assertNotIn(BUILD_TOKEN, worker)
        match = re.search(r"const BUILD_ID = '([0-9a-f]{12})';", worker)
        self.assertIsNotNone(match)
        self.assertEqual(match.group(1), build_id(REPO))
        self.assertTrue((self.temp / "js" / "sw-strategy.js").is_file())
        self.assertTrue((self.temp / "js" / "offline.js").is_file())

    def test_build_id_is_stable_and_tracks_shell_sources(self) -> None:
        self.assertEqual(build_id(REPO), build_id(REPO))
        copy = self.temp / "repo"
        for name in ("index.html", "sw.js"):
            (copy / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(REPO / name, copy / name)
        for name in ("css", "js"):
            shutil.copytree(REPO / name, copy / name)
        original = build_id(copy)
        self.assertEqual(original, build_id(REPO))
        with (copy / "js" / "offline.js").open("a", encoding="utf-8") as handle:
            handle.write("\n// changed\n")
        self.assertNotEqual(original, build_id(copy))

    def test_csp_limits_connect_and_allows_root_worker(self) -> None:
        html = (REPO / "index.html").read_text(encoding="utf-8")
        csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', html).group(1)
        directives = {part.split()[0]: part.split()[1:] for part in (item.strip() for item in csp.split(";")) if part}
        self.assertEqual(directives["connect-src"], ["'self'", "https://rex-api.jieyu166.workers.dev", "http://127.0.0.1:8787", "http://localhost:8787"])
        self.assertNotIn("*", " ".join(directives["connect-src"]))
        self.assertEqual(directives["worker-src"], ["'self'"])
        self.assertEqual(directives["script-src"], ["'self'", "https://cdn.jsdelivr.net"])
        self.assertIn('integrity="sha384-', html)

    def test_scripts_are_deferred_in_order(self) -> None:
        html = (REPO / "index.html").read_text(encoding="utf-8")
        scripts = re.findall(r"<script\b[^>]*>", html)
        self.assertTrue(scripts)
        for tag in scripts:
            self.assertIn(" defer", tag, tag)
        sources = [re.search(r'src="([^"?]+)', tag).group(1) for tag in scripts]
        self.assertLess(sources.index("js/content-store.js"), sources.index("js/vault-app.js"))
        self.assertEqual(sources[-1], "js/offline.js")


if __name__ == "__main__":
    unittest.main()
