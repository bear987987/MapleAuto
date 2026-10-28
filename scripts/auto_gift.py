import pyautogui
import time
import keyboard
import os
import pyperclip
from utils.click_util import find_and_click
from utils.find_window_util import focus_window
ITEM_IMAGES = {
    "黃金蘋果": "apple.png",
    "皇家美髮": "hair.png",
    "皇家整形": "face.png"
}
def main(customer_name="", number="", item_name=""):
    print(f"程式開始執行，準備處理對象：{customer_name}")

    try:
        if not focus_window("MapleStory"):
            print("無法切換到遊戲視窗，任務中斷。")
            return # 若找不到就中斷並回傳
        
        # 切換視窗後，給予系統一點緩衝時間讓畫面穩定
        time.sleep(1)

        # ==========================================
        # 輸入對象名稱的邏輯
        # ==========================================
        target_image = ITEM_IMAGES.get(item_name)
        if not target_image:
            print(f"錯誤：找不到商品 '{item_name}' 對應的圖片設定！請檢查字典。")
            return

        print(f"正在商城尋找商品圖片：{target_image} ...")
        if not find_and_click(target_image, f"商城商品-{item_name}", confidence=0.9, timeout=5):
            print("找不到商品，請確認截圖是否正確，或是否在當前畫面上。")
            return
        if not find_and_click('gift_button.png', '送禮按鈕', confidence=0.85, timeout=6):
            return
        if not find_and_click(['assets/shared/Zero.png'], '第二組密碼', confidence=0.85, clicks=5, timeout=3):
            return
        if not find_and_click('assets/shared/Confirm.png', '楓幣商城確認', confidence=0.9, timeout=3):
            return
        time.sleep(0.5)
        if customer_name:
            print(f"正在輸入對象名稱：{customer_name}")
            pyperclip.copy(customer_name)
            time.sleep(0.2)
            pyautogui.keyDown('ctrl')
            time.sleep(0.1)  # 按住 Ctrl 停頓 0.1 秒
            pyautogui.press('v')
            time.sleep(0.1)  # 按下 V 停頓 0.1 秒
            pyautogui.keyUp('ctrl')
            time.sleep(0.5)
            
        print("所有自動化步驟操作完成！")

    except pyautogui.FailSafeException:
        print("\n[警告] 已觸發安全機制，程式強制中斷。")
    except Exception as e:
        print(f"\n發生未預期的嚴重錯誤: {e}")

if __name__ == "__main__":
    main(customer_name="測試對象", number="1")
