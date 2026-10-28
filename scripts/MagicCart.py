import pyautogui
import time
from utils.click_util import find_and_click

def main():
    print("程式將在 0 秒後開始執行，請將視窗切換到準備狀態...")
    #time.sleep(1)
    isRefreshd = False
    isPurchased = False
    try:
        # if not find_and_click('assets/gui_main/MapleIcon.png', 'Maple應用程式', confidence=0.9, timeout=3):
        #     return
        
        if not find_and_click('assets/magic_cart/Server.png', '選擇伺服器', confidence=0.9, timeout=5):
            return
        pyautogui.press('enter')  # 直接進入1頻
        time.sleep(0.5)               # 按完後稍作等待，再進行下一個動作
        pyautogui.press('enter')  # 選擇第一隻角色
        if not find_and_click(['assets/magic_cart/Mall.png'], '購物商城', confidence=0.85, clicks=5, timeout=8):
            return

        if not find_and_click('assets/magic_cart/Special.png', '下方頁籤', confidence=0.9, timeout=8):
            return

        if not find_and_click('assets/magic_cart/MagicCart.png', '魔法馬車', confidence=0.9, timeout=8):
            return
        # 檢查初始情況是否有白金剪刀
        if find_and_click('assets/magic_cart/Buy126.png', '白金剪刀', confidence=0.99, timeout=1):
            # 有就按下購買白金剪刀的按鈕
            if find_and_click('assets/magic_cart/Buy126Confirm.png', '購買按鈕', confidence=0.9, timeout=5):
                # 確認購買
                if find_and_click('assets/magic_cart/BuyFinalConfirm.png', '確認購買', confidence=0.9, timeout=5):
                    isPurchased = True
                else:
                    return
            else:
                return
        find_and_click('assets/magic_cart/BuyComplete.png', '確認', confidence=0.9, timeout=0.5)
        if find_and_click('assets/magic_cart/Refresh.png', '刷新', confidence=0.9, timeout=5):
            if find_and_click('assets/magic_cart/RefreshConfirm.png', '確認刷新', confidence=0.9, timeout=5):
                isRefreshd = True
            else:
                return
        else:
            return
        # 刷新後重新尋找白金剪刀
        if isRefreshd:
            if find_and_click('assets/magic_cart/Buy126.png', '白金剪刀', confidence=0.99, timeout=1):
                # 有就按下購買白金剪刀的按鈕
                if find_and_click('assets/magic_cart/Buy126Confirm.png', '購買按鈕', confidence=0.9, timeout=5):
                    # 確認購買
                    if find_and_click('assets/magic_cart/BuyFinalConfirm.png', '確認購買', confidence=0.9, timeout=5):
                        isPurchased = True
                    else:
                        return
                else:
                    return
        find_and_click('assets/magic_cart/BuyComplete.png', '確認', confidence=0.9, timeout=0.5)
        # if isPurchased:
        #     if find_and_click(['assets/gui_main/Sell.png'], '序號儲存區', confidence=0.9, clicks=1,timeout=1):
        #         # 如何尋找這次買的序號是個問題
        #         if find_and_click(['Copy.png'], '複製序號', confidence=0.9, clicks=1,timeout=5):
        #             pass
        #         else:
        #             return
        if not isPurchased:
            if not find_and_click('assets/magic_cart/ExitMall.png', '登出選單', confidence=0.9, timeout=5):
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
