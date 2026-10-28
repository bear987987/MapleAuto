"""檢查模組搬移後的資源定位，不啟動 GUI 或操作遊戲。"""

import os
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from utils.paths import PROJECT_ROOT, get_resource_path


class ResourcePathTests(unittest.TestCase):
    def test_project_root_contains_entry_point(self):
        self.assertTrue((PROJECT_ROOT / "gui_main.py").is_file())

    def test_resources_resolve_from_another_working_directory(self):
        original_cwd = Path.cwd()
        with TemporaryDirectory() as temporary_directory:
            try:
                os.chdir(temporary_directory)
                for relative_path in (
                    "gui.ui",
                    "auto_gift.ui",
                    "assets/gui_main/MapleIcon.png",
                    "assets/shared/Zero.png",
                    "assets/shared/Confirm.png",
                    "assets/gui_main/Buy.png",
                    "assets/magic_cart/MagicCart.png",
                    "assets/redemption_code/Coupon.png",
                ):
                    with self.subTest(path=relative_path):
                        result = Path(get_resource_path(relative_path))
                        self.assertEqual(result, PROJECT_ROOT / relative_path)
                        self.assertTrue(result.is_file())
            finally:
                os.chdir(original_cwd)

    def test_frozen_resources_use_extraction_directory(self):
        with TemporaryDirectory() as extraction_directory:
            with patch.object(sys, "_MEIPASS", extraction_directory, create=True):
                result = get_resource_path("assets/redemption_code/Coupon.png")
                self.assertEqual(
                    Path(result),
                    Path(extraction_directory) / "assets/redemption_code/Coupon.png",
                )

    def test_absolute_path_is_preserved(self):
        resource = PROJECT_ROOT / "gui.ui"
        self.assertEqual(Path(get_resource_path(resource)), resource)


class PackagingPathTests(unittest.TestCase):
    def test_spec_sources_and_destinations_from_another_working_directory(self):
        analysis_calls = []

        def capture_analysis(entry_points, **kwargs):
            analysis_calls.append((entry_points, kwargs))
            return SimpleNamespace(pure=[], scripts=[], binaries=[], datas=[])

        original_cwd = Path.cwd()
        with TemporaryDirectory() as temporary_directory:
            try:
                os.chdir(temporary_directory)
                runpy.run_path(
                    str(PROJECT_ROOT / "RedemptionCode.spec"),
                    init_globals={
                        "SPECPATH": str(PROJECT_ROOT),
                        "Analysis": capture_analysis,
                        "PYZ": lambda *args, **kwargs: None,
                        "EXE": lambda *args, **kwargs: None,
                    },
                )
            finally:
                os.chdir(original_cwd)

        self.assertEqual(len(analysis_calls), 1)
        entry_points, options = analysis_calls[0]
        self.assertEqual(entry_points, [str(PROJECT_ROOT / "RedemptionCode.py")])
        self.assertEqual(options["pathex"], [str(PROJECT_ROOT)])
        self.assertEqual(len(options["datas"]), 5)
        for source, destination in options["datas"]:
            with self.subTest(source=source):
                self.assertTrue(Path(source).is_file())
                packaged_relative_path = Path(destination) / Path(source).name
                self.assertEqual(PROJECT_ROOT / packaged_relative_path, Path(source))


if __name__ == "__main__":
    unittest.main()
