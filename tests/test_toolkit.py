"""Behavioral checks for retrieval, palette math, and installed package paths."""

import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "ui-design-toolkit"


def load_script(name):
    spec = importlib.util.spec_from_file_location(name, SKILL / "scripts" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


retrieval = load_script("search")
palette = load_script("palette")
adapt = load_script("adapt")


class RetrievalTests(unittest.TestCase):
    def test_relevant_first_result(self):
        cases = (
            ("医疗预约 手机 表单", "workflow", "booking-flow"),
            ("patient appointment scheduling", "workflow", "booking-flow"),
            ("appointments", "workflow", "booking-flow"),
            ("库存管理后台", "workflow", "operations-workspace"),
            ("admin dashboard inventory dense", "workflow", "operations-workspace"),
            ("监控告警实时指标", "workflow", "monitoring-dashboard"),
            ("real time alerts", "workflow", "monitoring-dashboard"),
            ("官网服务落地页", "workflow", "service-landing"),
            ("product checkout cart", "workflow", "commerce-flow"),
            ("知识库阅读检索", "workflow", "reading-search"),
            ("中文输入法回车提交", "component", "ime-composition"),
            ("中文输入法在确认候选字时触发表单提交", "component", "ime-composition"),
            ("ime composition enter", "component", "ime-composition"),
            ("keyboard modal focus", "component", "modal-dialog"),
            ("弹窗关闭焦点", "component", "modal-dialog"),
            ("search combobox suggestion", "component", "search-combobox"),
            ("异步筛选竞态", "component", "async-results"),
            ("加载请求竞态", "component", "async-results"),
            ("stale request race", "component", "async-results"),
            ("failed request", "component", "async-results"),
            ("carousel pause", "component", "media-control"),
            ("轮播暂停", "component", "media-control"),
            ("轮播图暂停", "component", "media-control"),
            ("data table selection sort", "component", "data-table"),
            ("表格排序批量操作", "component", "data-table"),
            ("theme contrast dark", "visual", "semantic-color"),
            ("中文字体排版", "visual", "typography-hierarchy"),
            ("responsive breakpoint reflow", "visual", "responsive-composition"),
            ("阿拉伯语右到左", "visual", "direction-localization"),
            ("time-series trend", "chart", "chart-trend"),
            ("排名类别比较", "chart", "chart-comparison"),
            ("zero missing denominator", "chart", "metric-context"),
            ("react-native", "stack", "stack-react-native"),
            ("React Native keyboard", "stack", "stack-react-native"),
            ("next.js hydration", "stack", "stack-nextjs"),
            ("flutter semantics", "stack", "stack-flutter"),
            ("SwiftUI Dynamic-Type", "stack", "stack-swiftui"),
            ("wpf window shortcut", "stack", "stack-desktop"),
        )
        for query, domain, expected in cases:
            with self.subTest(query=query):
                found = retrieval.search(query, domain)
                self.assertTrue(found)
                self.assertEqual(expected, found[0]["id"])
                self.assertTrue(all(result["domain"] == domain for result in found))
                self.assertTrue(all(result["matched_terms"] for result in found))

    def test_chart_resize_guidance_is_retrievable_in_both_languages(self):
        for query in ("大屏 全屏 图表缩放", "退出全屏后图表尺寸不对", "图表容器变化",
                      "fullscreen chart resize", "ECharts ResizeObserver"):
            with self.subTest(query=query):
                hits = retrieval.search(query, "chart")
                self.assertTrue(hits)
                self.assertEqual("chart-resize", hits[0]["id"])
                self.assertIn("ResizeObserver", hits[0]["guidance"])
                self.assertIn("CSS pixels", hits[0]["guidance"])
        self.assertEqual("chart-trend", retrieval.search("大屏时间序列趋势", "chart")[0]["id"])
        self.assertEqual("metric-context", retrieval.search("全屏显示零值与缺失", "chart")[0]["id"])

    def test_gallery_preview_and_cover_order_in_both_languages(self):
        queries = (
            "图库 封面 图片预览", "图片加载失败", "轮播图查看大图", "相册调整顺序", "点击缩略图预览错位",
            "image gallery reorder", "failed thumbnail preview", "lightbox", "gallery cover selection",
            "image loading failed", "failed images",
        )
        for query in queries:
            with self.subTest(query=query):
                results = retrieval.search(query, "component")
                self.assertTrue(results)
                self.assertEqual("image-gallery", results[0]["id"])
                guidance = results[0]["guidance"]
                self.assertIn("stable ID", guidance)
                self.assertIn("filtered list", guidance)
                self.assertIn("unavailable", guidance)
                self.assertIn("return focus", guidance)

    def test_unrelated_failures_do_not_match_gallery(self):
        for query in ("failed request", "failed upload", "failed form validation"):
            with self.subTest(query=query):
                results = retrieval.search(query, "component")
                self.assertNotIn("image-gallery", [result["id"] for result in results])

    def test_unmatched_and_generic_queries_stay_empty(self):
        for query in ("quantum entanglement", "细胞有丝分裂", "UI design please", "未收录词条", ""):
            with self.subTest(query=query):
                self.assertEqual([], retrieval.search(query))
        self.assertEqual([], retrieval.search("typography font", "chart"))

    def test_keyword_boundaries_and_unicode(self):
        self.assertEqual([], retrieval.search("reaction", "stack"))
        expected = retrieval.search("React Native", "stack")
        self.assertEqual(expected, retrieval.search("Ｒｅａｃｔ Ｎａｔｉｖｅ", "stack"))
        self.assertEqual(expected, retrieval.search("react native native", "stack"))
        self.assertEqual(retrieval.search("font", "visual"), retrieval.search("fonts", "visual"))
        self.assertEqual(retrieval.search("color", "visual"), retrieval.search("colors", "visual"))

    def test_limit_is_stable(self):
        full = retrieval.search("keyboard focus", "component", 10)
        self.assertGreater(len(full), 1)
        self.assertEqual(full[:1], retrieval.search("keyboard focus", "component", 1))
        self.assertEqual(full, retrieval.search("keyboard focus", "component", 10))

    def test_sections_and_references_resolve(self):
        entries = retrieval.load_entries()
        self.assertEqual(len(entries), len({entry["id"] for entry in entries}))
        self.assertEqual(set(retrieval.DOMAINS), {entry["domain"] for entry in entries})
        for entry in entries:
            self.assertTrue((SKILL / entry["reference"]).is_file())
            self.assertTrue(entry["guidance"].strip())
            self.assertTrue(entry["tag_terms"])


class PaletteTests(unittest.TestCase):
    def test_known_contrast_values(self):
        self.assertAlmostEqual(21.0, palette.contrast("#000000", "#FFFFFF"))
        self.assertAlmostEqual(1.0, palette.contrast("#123456", "#123456"))
        self.assertAlmostEqual(4.478089, palette.contrast("#777777", "#FFFFFF"), places=5)
        self.assertEqual(
            palette.contrast("#123456", "#ABCDEF"),
            palette.contrast("#ABCDEF", "#123456"),
        )

    def test_each_starter_checks_all_pairs(self):
        palettes = json.loads(palette.PALETTE_PATH.read_text(encoding="utf-8"))
        for name, entry in palettes.items():
            with self.subTest(name=name):
                report = palette.inspect_palette(name, entry)
                self.assertEqual(len(palette.PAIRS), len(report["checks"]))
                for check in report["checks"]:
                    actual = palette.contrast(
                        entry["colors"][check["foreground"]],
                        entry["colors"][check["background"]],
                    )
                    self.assertGreaterEqual(actual, check["minimum"])

    def test_invalid_colors_are_rejected(self):
        for value in ("#FFF", "#00000000", "#GGGGGG", "white", None):
            with self.subTest(color=value):
                with self.assertRaises(ValueError):
                    palette.luminance(value)

    def test_low_contrast_export_is_rejected_before_rounding(self):
        entry = json.loads(palette.PALETTE_PATH.read_text(encoding="utf-8"))["neutral"]
        entry["colors"]["text"] = "#777777"
        entry["colors"]["canvas"] = "#FFFFFF"
        with self.assertRaises(ValueError):
            palette.inspect_palette("custom", entry)


class InstalledCommandTests(unittest.TestCase):
    def run_command(self, directory, script, *arguments):
        return subprocess.run(
            [sys.executable, str(SKILL / "scripts" / script), *arguments],
            cwd=directory, capture_output=True, encoding="utf-8", check=False,
        )

    def test_search_works_from_an_unrelated_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.run_command(
                directory, "search.py", "中文输入法回车", "--domain", "component", "--json",
            )
            self.assertEqual(0, result.returncode, result.stderr)
            data = json.loads(result.stdout)
            self.assertTrue(data["matched"])
            self.assertEqual("ime-composition", data["results"][0]["id"])
            self.assertEqual([], list(Path(directory).iterdir()))

    def test_empty_search_has_explicit_json_outcome(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.run_command(directory, "search.py", "quantum entanglement", "--json")
            self.assertEqual(0, result.returncode, result.stderr)
            data = json.loads(result.stdout)
            self.assertFalse(data["matched"])
            self.assertEqual([], data["results"])

    def test_chinese_output_survives_legacy_pipe_encoding(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(SKILL / "scripts" / "search.py"),
                 "中文输入法", "--domain", "component", "--json"],
                cwd=directory, capture_output=True,
                env=dict(os.environ, PYTHONIOENCODING="ascii"),
            )
            self.assertEqual(0, result.returncode, result.stderr)
            data = json.loads(result.stdout.decode("utf-8"))
            self.assertEqual("ime-composition", data["results"][0]["id"])

    def test_css_and_json_export_agree(self):
        with tempfile.TemporaryDirectory() as directory:
            report = self.run_command(directory, "palette.py", "dark", "--format", "json")
            css = self.run_command(directory, "palette.py", "dark")
            self.assertEqual(0, report.returncode, report.stderr)
            self.assertEqual(0, css.returncode, css.stderr)
            values = dict(re.findall(r"--ui-([a-z-]+): (#[0-9A-Fa-f]{6});", css.stdout))
            self.assertEqual(json.loads(report.stdout)["colors"], values)
            self.assertEqual([], list(Path(directory).iterdir()))

    def test_invalid_arguments_fail_without_artifacts(self):
        cases = (
            ("search.py", "", "--json"),
            ("search.py", "modal", "--limit", "0"),
            ("search.py", "modal", "--limit", "11"),
            ("search.py", "modal", "--domain", "missing"),
            ("palette.py", "missing"),
            ("palette.py", "dark", "--format", "missing"),
        )
        with tempfile.TemporaryDirectory() as directory:
            for script, *arguments in cases:
                with self.subTest(script=script, arguments=arguments):
                    result = self.run_command(directory, script, *arguments)
                    self.assertNotEqual(0, result.returncode)
                    self.assertFalse(result.stdout)
            self.assertEqual([], list(Path(directory).iterdir()))


class AdaptiveProfileTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)
        key = "AGENT_SKILL_STATE_DIR"
        if key in os.environ:
            self.addCleanup(os.environ.__setitem__, key, os.environ[key])
        else:
            self.addCleanup(os.environ.pop, key, None)
        os.environ[key] = str(self.project / "state")

    def record(self, result, focus="verification"):
        return adapt.record_feedback(self.project, [focus], result)["event"]

    def profile(self):
        return adapt.build_profile(self.project)

    def test_decay_recovery_and_new_incident(self):
        self.record("blocked")
        self.record("partial")
        first = self.profile()["priorities"][0]
        self.assertTrue(first["repeated"])
        self.assertIn("重复", adapt.format_profile(self.profile()))
        self.record("success")
        self.record("success", "visual")
        self.assertLess(self.profile()["priorities"][0]["priority"], first["priority"])
        self.record("success")
        self.assertTrue(self.profile()["priorities"])
        self.record("success")
        self.assertEqual([], self.profile()["priorities"])
        self.assertEqual(3, self.profile()["stable"][0]["success_streak"])
        for _ in range(7):
            self.record("success")
        self.assertEqual(10, self.profile()["stable"][0]["success_streak"])
        self.record("partial")
        row = self.profile()["priorities"][0]
        self.assertEqual(2, row["priority"])
        self.assertFalse(row["repeated"])
        self.assertEqual(2, row["partial"])

    def test_legacy_versions_and_invalid_rows(self):
        log = adapt.state_path(self.project)
        log.parent.mkdir(parents=True)
        old = {"version": 1, "skill": adapt.SKILL_NAME, "focus": ["verification"], "outcome": "partial"}
        log.write_text(json.dumps(old) + '\ninvalid\n{"focus":[{}],"outcome":"success"}\n', encoding="utf-8")
        new = self.record("success")
        self.assertRegex(new["skill_version"], r"^[0-9a-f]{12}$")
        profile = self.profile()
        self.assertEqual(2, profile["events"])
        self.assertEqual(2, profile["ignored_lines"])
        self.assertEqual(["legacy", new["skill_version"]], [r["skill_version"] for r in profile["versions"]])
        self.assertEqual(0, profile["versions"][0]["success"])
        self.assertEqual(1, profile["versions"][1]["success"])
        self.assertIn("版本", adapt.format_profile(profile))
        self.assertNotIn(str(self.project), log.read_text(encoding="utf-8"))

    def test_window_is_per_focus_and_preserves_all_time_counts(self):
        for outcome in ["blocked"] + ["partial", "success"] * 3:
            self.record(outcome)
        row = self.profile()["priorities"][0]
        self.assertEqual(1, row["blocked"])
        self.assertEqual(0, row["recent_blocked"])
        self.assertEqual(3, row["recent_partial"])
        self.assertEqual(7, row["events"])

    def test_version_compares_like_focuses_and_counts_each_task_once(self):
        adapt.record_feedback(self.project, ["visual", "verification"], "success")
        adapt.record_feedback(self.project, ["visual"], "blocked")
        version, = self.profile()["versions"]
        self.assertEqual(1, version["success"])
        self.assertEqual(1, version["by_focus"]["visual"]["blocked"])
        self.assertEqual(0, version["by_focus"]["verification"]["blocked"])
        self.assertEqual(1, version["by_focus"]["verification"]["success"])

    def test_cli_uses_utf8_for_chinese_feedback_under_legacy_encoding(self):
        with tempfile.TemporaryDirectory() as project, tempfile.TemporaryDirectory() as state:
            env = dict(os.environ, AGENT_SKILL_STATE_DIR=state, PYTHONIOENCODING="ascii")
            script = SKILL / "scripts" / "adapt.py"
            def run(*args):
                result = subprocess.run(
                    [sys.executable, str(script), *args, "--project", project],
                    capture_output=True, env=env, check=False,
                )
                self.assertEqual(0, result.returncode, result.stderr)
                return json.loads(result.stdout.decode("utf-8"))
            self.assertEqual("recorded", run("record", "--focus", "accessibility", "--outcome", "partial")["status"])
            profile = run("profile", "--json")
            self.assertEqual(1, profile["events"])
            self.assertIn("复核", profile["priorities"][0]["next_step"])
            self.assertEqual("cleared", run("clear")["status"])
            self.assertEqual([], list(Path(project).iterdir()))

    def test_profile_prioritizes_repeated_partial_and_blocked_focuses(self):
        with tempfile.TemporaryDirectory() as project, tempfile.TemporaryDirectory() as state:
            previous = os.environ.get("AGENT_SKILL_STATE_DIR")
            os.environ["AGENT_SKILL_STATE_DIR"] = state
            try:
                adapt.record_feedback(project, ["visual"], "success", recorded_at="2026-01-01T00:00:00Z")
                adapt.record_feedback(project, ["accessibility"], "partial", recorded_at="2026-01-02T00:00:00Z")
                adapt.record_feedback(project, ["accessibility"], "blocked", recorded_at="2026-01-03T00:00:00Z")
                profile = adapt.build_profile(project)
            finally:
                if previous is None:
                    os.environ.pop("AGENT_SKILL_STATE_DIR", None)
                else:
                    os.environ["AGENT_SKILL_STATE_DIR"] = previous
            self.assertEqual(3, profile["events"])
            self.assertEqual("accessibility", profile["priorities"][0]["focus"])
            self.assertEqual("references/audit.md", profile["priorities"][0]["reference"])
            self.assertIn("下一步优先关注", adapt.format_profile(profile))

    def test_profile_state_stays_outside_project_and_clear_is_explicit(self):
        with tempfile.TemporaryDirectory() as project, tempfile.TemporaryDirectory() as state:
            previous = os.environ.get("AGENT_SKILL_STATE_DIR")
            os.environ["AGENT_SKILL_STATE_DIR"] = state
            try:
                result = adapt.record_feedback(project, ["a11y", "responsive"], "success")
                self.assertTrue(Path(result["state_file"]).is_file())
                self.assertEqual([], list(Path(project).iterdir()))
                cleared = adapt.clear_feedback(project)
                self.assertEqual("cleared", cleared["status"])
                self.assertFalse(Path(cleared["state_file"]).exists())
            finally:
                if previous is None:
                    os.environ.pop("AGENT_SKILL_STATE_DIR", None)
                else:
                    os.environ["AGENT_SKILL_STATE_DIR"] = previous

    def test_worktrees_with_same_origin_share_profile(self):
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as state:
            first = Path(root) / "first"
            second = Path(root) / "second"
            first.mkdir()
            second.mkdir()
            for project in (first, second):
                subprocess.run(["git", "init", str(project)], check=True, capture_output=True)
                subprocess.run(
                    ["git", "-C", str(project), "remote", "add", "origin", "https://example.invalid/team/app.git"],
                    check=True, capture_output=True,
                )
            previous = os.environ.get("AGENT_SKILL_STATE_DIR")
            os.environ["AGENT_SKILL_STATE_DIR"] = state
            try:
                adapt.record_feedback(first, ["verification"], "partial")
                profile = adapt.build_profile(second)
            finally:
                if previous is None:
                    os.environ.pop("AGENT_SKILL_STATE_DIR", None)
                else:
                    os.environ["AGENT_SKILL_STATE_DIR"] = previous
            self.assertEqual(1, profile["events"])
            self.assertEqual(adapt.state_path(first), adapt.state_path(second))

if __name__ == "__main__":
    unittest.main()
