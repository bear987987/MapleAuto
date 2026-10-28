# MagicCart.py 專用圖片

此資料夾存放 `scripts/MagicCart.py` 專用的 11 張 PNG：

- `Server.png`
- `Mall.png`
- `Special.png`
- `MagicCart.png`
- `Buy126.png`
- `Buy126Confirm.png`
- `BuyFinalConfirm.png`
- `BuyComplete.png`
- `Refresh.png`
- `RefreshConfirm.png`
- `ExitMall.png`

`BackToHomePage.png`、`List.png`、`Logout.png`、`LogoutYes.png`
與買賣腳本共用，保留於 `assets/gui_main/`。

新增魔法馬車專用圖片時，請放在此資料夾，並使用
`assets/magic_cart/檔名.png` 呼叫 `find_and_click`。
圖片路徑由 `utils.paths.get_resource_path()` 以專案根目錄為基準解析。
從專案根目錄執行 `python -m scripts.MagicCart` 可單獨啟動流程。
若使用 PyInstaller 打包，請將此資料夾及共用圖片加入打包資源，
並保留原有目錄結構。
