import pyautogui
import time
import keyboard  # 【新增】引入鍵盤監聽模組
import os        # 【新增】引入系統模組以執行強制中止
from utils.click_util import find_and_click

def main():
    print("程式將在 0 秒後開始執行，請將視窗切換到準備狀態...")
    #time.sleep(1)

    try:
        if not find_and_click('assets/gui_main/MapleIcon.png', 'Maple應用程式', confidence=0.9, timeout=5):
            return
        
        if not find_and_click('assets/gui_main/MapleMoneyMall.png', '楓幣商城', confidence=0.9, timeout=5):
            return
        # 【新增】將滑鼠移到畫面左上角的安全位置，避免遮擋密碼鍵盤或觸發按鈕發光
        # 🚨 注意：不要設定為 (0, 0)，因為這會觸發我們設定的 FAILSAFE 強制中斷！
        print("將滑鼠移至安全位置...")
        pyautogui.moveTo(100, 100)
        # 建議2：如果你截了不同版本的 0，可以寫成 ['Zero1.png', 'Zero2.png']
        if not find_and_click(['assets/shared/Zero.png'], '第二組密碼', confidence=0.85, clicks=5, timeout=5):
            return

        if not find_and_click('assets/shared/Confirm.png', '楓幣商城確認', confidence=0.9, timeout=5):
            return

        #if not find_and_click('assets/gui_main/TakeBackMoney.png', '楓幣楓點領回', confidence=0.9, timeout=5):
        #   return

        #if not find_and_click('assets/gui_main/ConfirmAfterTakingBack.png', '楓幣商城領回確認', confidence=0.9, timeout=5):
        #    return
        
        if not find_and_click(['assets/gui_main/Sell.png'], '販賣楓幣', confidence=0.9, clicks=1,timeout=1):
            if not find_and_click(['assets/gui_main/SellBlue.png'], '販賣楓幣', confidence=0.9, clicks=1,timeout=5):
                return

        #time.sleep(0.2)               # 給遊戲介面 0.5 秒的反應時間
        print("準備輸入倒退鍵...")
        pyautogui.press('backspace')  # 按下一次 Backspace
        time.sleep(0.5)               # 按完後稍作等待，再進行下一個動作
        pyautogui.press('5', interval=0.5)
        print("輸入數字6")
        if not find_and_click(['assets/gui_main/Amount.png'], '申請數量', confidence=0.9, timeout=5):
            return
        pyautogui.write('1000', interval=0.1)
        if not find_and_click(['assets/gui_main/ApplySell.png'], '申請販售', confidence=0.9, timeout=5):
            return
        if not find_and_click('assets/gui_main/LastConfirm.png', '楓幣商城確認', confidence=0.9, timeout=5):
            return
        if not find_and_click('assets/gui_main/Cancel.png', '關閉楓幣商城', confidence=0.9,clicks=2 ,timeout=5):
            return
        if not find_and_click('assets/gui_main/List.png', '登出選單', confidence=0.9, timeout=5):
            return
        if not find_and_click('assets/gui_main/Logout.png', '登出', confidence=0.9, timeout=5):
            return
        if not find_and_click('assets/gui_main/LogoutYes.png', '確認登出', confidence=0.9, timeout=5):
            return
        if not find_and_click('assets/gui_main/BackToHomePage.png', '回到首頁', confidence=0.9, timeout=5):
            return
        time.sleep(0.2)               # 按完後稍作等待，再進行下一個動作
        pyautogui.press('esc')  # 按下一次 Backspace
        print("輸入esc..")
        time.sleep(0.1)               # 按完後稍作等待，再進行下一個動作
        pyautogui.press('enter')
        print("輸入enter..")
        print("所有自動化步驟操作完成！")

    except pyautogui.FailSafeException:
        print("\n[警告] 已觸發安全機制，程式強制中斷。")
    except Exception as e:
        print(f"\n發生未預期的嚴重錯誤: {e}")

if __name__ == "__main__":
    main()
