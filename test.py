import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtUiTools import QUiLoader

# 1. 準備你要讓按鈕執行的功能
def on_button_click():
    print("按鈕被點擊了！在這裡放入你要執行的自動化腳本功能。")

def main():
    app = QApplication(sys.argv)

    # 2. 建立載入器並讀取 .ui 檔案
    loader = QUiLoader()
    # ⚠️ 請將 "main_window.ui" 換成你實際的 .ui 檔案名稱
    window = loader.load("gui.ui") 

    if not window:
        print("無法載入 UI 檔案，請檢查檔名或路徑是否正確！")
        sys.exit(-1)

    # 3. 將畫面中的按鈕與 Python 函式綁定
    # ⚠️ 這裡的 .pushButton 必須與你在 Qt Designer 裡的 objectName 完全一致
    window.buy_button.clicked.connect(on_button_click)

    # 4. 顯示視窗並進入主迴圈
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()