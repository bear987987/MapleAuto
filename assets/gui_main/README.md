# gui_main.py 專用圖片

此資料夾存放 `gui_main.py` 呼叫的 `scripts/BuyMode.py`、`scripts/SellMode.py` 使用的
17 張 PNG。其中 `BackToHomePage.png`、`List.png`、`Logout.png`、
`LogoutYes.png` 也供 `MagicCart.py` 共用。
`MagicCart.py` 專用的 11 張 PNG 存放於 `assets/magic_cart/`。
其中 `TakeBackMoney.png`、`ConfirmAfterTakingBack.png` 對應目前註解停用的步驟。

買賣與送禮流程共用的 `Zero.png`、`Confirm.png` 存放於 `assets/shared/`。

新增 GUI 專用圖片時，請放在此資料夾，並使用
`assets/gui_main/檔名.png` 呼叫 `find_and_click`。
圖片路徑由 `utils.paths.get_resource_path()` 以專案根目錄為基準解析。
若日後使用 PyInstaller 打包 GUI，請將此資料夾加入打包資源，並保留
`assets/gui_main/` 的目錄結構。
