import sys
import os
import keyboard
from PySide6.QtWidgets import QApplication
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QThread, Signal, QObject

# 引入你的自動化腳本
from scripts import auto_gift
from utils.paths import get_resource_path

# ==========================================
# 1. 建立背景執行緒 (Worker Thread)
# ==========================================
class BotWorker(QThread):
    # 建立一個訊號，當任務完成時可以用來通知主程式
    finished_signal = Signal()

    # 新增 customer 和 number 參數來接收介面傳來的資料
    def __init__(self, mode, customer="", number="", item_name=""):
        super().__init__()
        self.mode = mode
        self.customer = customer
        self.number = number
        self.item_name = item_name  # 接收商品名稱

    def run(self):
        """這段程式碼會在背景執行緒中運作，絕對不會卡住介面"""
        try:
            if self.mode == 'auto_gift':
                print(f"啟動【自動送禮】... (對象: {self.customer}, 數量: {self.number}, 商品: {self.item_name})")
                auto_gift.main(self.customer, self.number, self.item_name)

        except Exception as e:
            print(f"執行緒發生錯誤: {e}")
        finally:
            # 任務結束後，發送訊號通知介面恢復按鈕
            self.finished_signal.emit()

# ==========================================
# 2. 建立應用程式控制器 (負責管理介面與邏輯)
# ==========================================
class AppController(QObject):
    def __init__(self):
        super().__init__()
        
        # 載入你用 Qt Designer 做好的 UI 檔案
        loader = QUiLoader()
        self.window = loader.load(get_resource_path("auto_gift.ui"))
        
        if not self.window:
            print("無法載入 UI 檔案，請檢查檔名或路徑！")
            sys.exit(-1)

        # 綁定全域快捷鍵：強制終止 (F12)
        keyboard.add_hotkey('f12', self.emergency_stop)

        # 綁定按鈕點擊事件 (確認 UI 中的按鈕名稱為 start_gift)
        self.window.start_gift.clicked.connect(self.start_auto_gift)

        self.worker_thread = None

    def emergency_stop(self):
        # 1. 檢查執行緒是否已經建立，並且正在「執行中」
        if self.worker_thread is not None and self.worker_thread.isRunning():
            print("\n[Log] 偵測到 F12 按鍵，正在強制終止當前腳本...")
            
            # 2. 強制結束這個背景執行緒 (不會影響主介面)
            self.worker_thread.terminate() 
            self.worker_thread.wait() # 等待系統將執行緒資源徹底清理乾淨
            
            print("[Log] 腳本已成功中斷！")
            
            # 3. 手動恢復按鈕狀態，讓使用者可以再次點擊
            self.on_task_finished()
        else:
            print("\n[Log] 偵測到 F12 按鍵，但目前沒有正在執行的腳本。")

    def start_auto_gift(self):
        # 讀取使用者輸入的文字
        customer_val = self.window.customer_name.text()
        number_val = self.window.number.text()

        # 【新增】讀取下拉式選單目前選擇的文字
        item_val = self.window.item_combo.currentText()
        self.lock_buttons()
        print("狀態：執行【送禮模式】中...")
        
        # 將讀取到的文字當作參數傳遞給執行緒
        self.worker_thread = BotWorker(mode='auto_gift', customer=customer_val, number=number_val, 
            item_name=item_val)
        self.worker_thread.finished_signal.connect(self.on_task_finished)
        self.worker_thread.start()

    def lock_buttons(self):
        """執行時鎖定所有按鈕，防止重複點擊啟動多個腳本"""
        # 統一將名稱修改為 start_gift
        self.window.start_gift.setEnabled(False)

    def on_task_finished(self):
        """當執行緒完成任務後，恢復所有按鈕狀態"""
        print("狀態：執行完畢，待命中")
        # 統一將名稱修改為 start_gift
        self.window.start_gift.setEnabled(True)

# ==========================================
# 3. 程式進入點
# ==========================================
def main():
    app = QApplication(sys.argv)
    
    # 初始化控制器並顯示視窗
    controller = AppController()
    controller.window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
