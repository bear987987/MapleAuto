# RedemptionCode.py 專用圖片

`RedemptionCode.py` 是獨立的腳本入口，可從專案根目錄執行：

```powershell
python RedemptionCode.py
```

實際流程位於 `scripts/redemption_code.py`，共用 `utils/click_util.py` 與
`utils/find_window_util.py`。圖片由 `utils/paths.py` 定位，不受工作目錄影響。
按下 F1 開始批次兌換，按下 F12 結束程式。

此資料夾存放 5 張專用 PNG：

- `Coupon.png`
- `CouponConfirm.png`
- `RedemptionSuccessful.png`
- `RedemptionFailed.png`
- `RedemptionConfirm.png`

圖片引用統一使用 `assets/redemption_code/檔名.png`。
`find_image_only()` 回傳傳入的圖片路徑，因此成功／失敗判斷也使用完整相對路徑。

`Coupon.txt` 是可編輯的序號輸入檔，`RedemptionLog.txt` 是執行時追加的紀錄檔，
兩者保留在專案根目錄，以目前工作目錄為基準讀寫。

PyInstaller 設定 `RedemptionCode.spec` 已同步更新，可從專案根目錄執行：

```powershell
pyinstaller RedemptionCode.spec
```

打包時會保留 `assets/redemption_code/` 圖片目錄結構。
執行 EXE 時，請在目前工作目錄提供 `Coupon.txt`，紀錄也會寫入該目錄。
現有 `dist/` 內的 EXE 需重新打包才會反映本次整理。
