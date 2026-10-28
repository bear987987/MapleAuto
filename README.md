# MapleAuto

共用工具、自動化流程與啟動入口分開存放：

```text
MapleAuto/
├─ gui_main.py             # 買賣／魔法馬車 GUI 入口
├─ gift_gui.py             # 送禮 GUI 入口
├─ RedemptionCode.py       # 兌換碼入口
├─ scripts/                # 自動化流程
│  ├─ BuyMode.py
│  ├─ SellMode.py
│  ├─ MagicCart.py
│  ├─ auto_gift.py
│  └─ redemption_code.py
├─ utils/                  # 共用工具
│  ├─ click_util.py        # 圖片辨識與點擊
│  ├─ find_window_util.py  # 視窗焦點
│  └─ paths.py             # 圖片／UI 路徑
├─ assets/                 # 各功能專用與共用 PNG
│  ├─ gui_main/
│  ├─ magic_cart/
│  ├─ redemption_code/
│  └─ shared/              # 買賣與送禮 GUI 共用圖片
├─ tests/                  # 自動化檢查
├─ gui.ui
├─ auto_gift.ui
└─ RedemptionCode.spec     # 兌換碼打包設定
```

## 啟動

日常透過 GUI 啟動：

```powershell
python gui_main.py
python gift_gui.py
```

另保留獨立的兌換碼入口 `python RedemptionCode.py`。

`scripts/` 內的流程可從專案根目錄使用模組方式單獨執行，例如：

```powershell
python -m scripts.BuyMode
python -m scripts.SellMode
python -m scripts.MagicCart
python -m scripts.auto_gift
python -m scripts.redemption_code
```

請使用 `python -m scripts.模組名稱` 執行子目錄流程，讓 Python 能找到
同專案的 `utils` 套件。根目錄入口則可透過完整路徑從其他目錄啟動。

## 匯入與資源

```python
from scripts import BuyMode
from utils.click_util import find_and_click
from utils.find_window_util import focus_window
from utils.paths import get_resource_path
```

圖片與 `.ui` 檔案統一透過 `utils.paths.get_resource_path()`，以專案根目錄
為基準解析，不受目前工作目錄影響；PyInstaller 執行時改用 `_MEIPASS`。
`utils.click_util` 仍提供同一個 `get_resource_path` 函式供匯入。

所有 PNG 已移至 `assets/`。`MapleIcon.png`、`MapleMoneyMall.png`、
`Sell.png`、`ApplySell.png` 歸入 `assets/gui_main/`；買賣與送禮流程共用的
`Zero.png`、`Confirm.png` 歸入 `assets/shared/`。

`Coupon.txt` 與 `RedemptionLog.txt` 維持以目前工作目錄讀寫。
執行兌換碼入口時，請在工作目錄提供 `Coupon.txt`。

送禮流程目前引用的 `apple.png`、`hair.png`、`face.png`、`gift_button.png`
尚未存在於專案；執行相關步驟前需提供這些圖片。

## 打包與檢查

```powershell
pyinstaller RedemptionCode.spec
python -m unittest discover -s tests -v
```

打包設定會收集入口匯入的 `scripts`、`utils`，以及兌換碼專用圖片。
既有 `dist/` EXE 不會隨原始碼變更自動更新，需重新打包。
檢查涵蓋資源定位與打包路徑，不會啟動遊戲操作。
