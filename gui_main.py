import sys
import os
import keyboard
from PySide6.QtWidgets import QApplication
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QThread, Signal, QObject

# 引入你的自動化腳本
from scripts import BuyMode, SellMode, MagicCart
from utils.paths import get_resource_path

# ==========================================
# 1. 建立背景執行緒 (Worker Thread)
# ==========================================
class BotWorker(QThread):
    # 建立一個訊號，當任務完成時可以用來通知主程式
    finished_signal = Signal()

    def __init__(self, mode):
        super().__init__()
        self.mode = mode

    def run(self):
        """這段程式碼會在背景執行緒中運作，絕對不會卡住介面"""
        try:
            if self.mode == 'buy':
                print("啟動【購買模式】點換幣")
                BuyMode.main()
            elif self.mode == 'sell':
                print("啟動【販賣模式】幣換點")
                SellMode.main()
            elif self.mode == 'magic_cart':  
                print("啟動【魔法馬車模式】...")
                MagicCart.main()
        except Exception as e:
            print(f"執行緒發生錯誤: {e}")
        finally:
            # 任務結束後，發送訊號通知介面恢復按鈕
            self.finished_signal.emit()

# ==========================================
# 2. 建立應用程式控制器 (負責管理介面與邏輯)
# ==========================================
class AppController(QObject):
    # 【新增】定義三個訊號，用來安全地將鍵盤指令傳回主執行緒
    sig_f1 = Signal()
    sig_f2 = Signal()
    sig_f3 = Signal()
    sig_f12 = Signal()

    def __init__(self):
        super().__init__()
        
        # 載入你用 Qt Designer 做好的 UI 檔案
        loader = QUiLoader()
        self.window = loader.load(get_resource_path("gui.ui"))
        
        if not self.window:
            print("無法載入 UI 檔案，請檢查檔名或路徑！")
            sys.exit(-1)

        # 綁定按鈕點擊事件
        self.window.buy_button.clicked.connect(self.start_buy_mode)
        self.window.sell_button.clicked.connect(self.start_sell_mode)
        self.window.pushButton.clicked.connect(self.start_magic_cart_mode)

        # 【新增】將自訂訊號連接到對應的動作
        # 當收到 sig_f1 訊號時，直接觸發 buy_button 的 click (點擊)
        self.sig_f1.connect(self.window.buy_button.click)
        self.sig_f2.connect(self.window.sell_button.click)
        self.sig_f3.connect(self.window.pushButton.click)
        self.sig_f12.connect(self.emergency_stop)

        # 【修改】綁定全域快捷鍵：當按下按鍵時，只負責發送訊號 (emit)，這樣就不會發生執行緒衝突
        keyboard.add_hotkey('f1', lambda: self.sig_f1.emit())
        keyboard.add_hotkey('f2', lambda: self.sig_f2.emit())
        keyboard.add_hotkey('f3', lambda: self.sig_f3.emit())
        keyboard.add_hotkey('f12', lambda: self.sig_f12.emit())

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

    def start_buy_mode(self):
        self.lock_buttons()
        print("狀態：執行【購買模式】中...")
        self.worker_thread = BotWorker(mode='buy')
        self.worker_thread.finished_signal.connect(self.on_task_finished)
        self.worker_thread.start()

    def start_sell_mode(self):
        self.lock_buttons()
        print("狀態：執行【販賣模式】中...")
        self.worker_thread = BotWorker(mode='sell')
        self.worker_thread.finished_signal.connect(self.on_task_finished)
        self.worker_thread.start()

    def start_magic_cart_mode(self):
        self.lock_buttons()
        print("狀態：執行【魔法馬車模式】中...")
        self.worker_thread = BotWorker(mode='magic_cart')
        self.worker_thread.finished_signal.connect(self.on_task_finished)
        self.worker_thread.start()

    def lock_buttons(self):
        """執行時鎖定所有按鈕，防止重複點擊啟動多個腳本"""
        self.window.buy_button.setEnabled(False)
        self.window.sell_button.setEnabled(False)
        self.window.pushButton.setEnabled(False)  

    def on_task_finished(self):
        """當執行緒完成任務後，恢復所有按鈕狀態"""
        print("狀態：執行完畢，待命中")
        self.window.buy_button.setEnabled(True)
        self.window.sell_button.setEnabled(True)
        self.window.pushButton.setEnabled(True)   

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
