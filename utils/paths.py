"""圖片與 UI 資源的路徑解析。"""

from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def get_resource_path(relative_path):
    """從專案根目錄或 PyInstaller 資源目錄取得絕對路徑。"""
    base_path = Path(getattr(sys, "_MEIPASS", PROJECT_ROOT))
    return str(base_path / relative_path)
