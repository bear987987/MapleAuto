# 共用圖片

此資料夾存放買賣與送禮 GUI 共用的 PNG：

| 圖片 | 使用模組 |
| --- | --- |
| `Zero.png` | `scripts/BuyMode.py`、`scripts/SellMode.py`、`scripts/auto_gift.py` |
| `Confirm.png` | `scripts/BuyMode.py`、`scripts/SellMode.py`、`scripts/auto_gift.py` |

呼叫 `find_and_click` 時使用 `assets/shared/檔名.png`。
圖片由 `utils.paths.get_resource_path()` 定位；PyInstaller 打包時，
請納入需要的共用圖片，並保留 `assets/shared/` 目錄結構。
