import pyautogui
import time
import keyboard  # 【新增】引入鍵盤監聽模組
import os        # 【新增】引入系統模組以執行強制中止
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3

# 將 image_name 改為 image_names (支援單一字串，或字串清單)
def find_and_click(image_names, description, confidence=0.85, clicks=1, timeout=5, grayscale=True):
    print(f"正在尋找 {description} ... (最長等待 {timeout} 秒)")
    start_time = time.time()
    
    # 如果使用者只傳入一個字串(如 'Zero.png')，幫他轉成清單 ['Zero.png']
    if isinstance(image_names, str):
        image_names = [image_names]
    
    while time.time() - start_time < timeout:
        # 輪流檢查清單中的每一張圖片
        for img in image_names:
            try:
                # 加入 grayscale=True 提升辨識穩定度
                location = pyautogui.locateCenterOnScreen(img, confidence=confidence, grayscale=grayscale)
                
                if location is not None:
                    print(f"找到 {description} (符合特徵: {img})！座標在 {location}，點擊 {clicks} 次...")
                    for _ in range(clicks):
                        pyautogui.click(location)
                    return True
            except pyautogui.ImageNotFoundException:
                pass
            except Exception:
                pass
                
        # 所有圖片都找過一輪沒找到，才休息 0.5 秒
        time.sleep(0.5)
        
    print(f"[失敗] 等待 {timeout} 秒後，畫面上仍未出現 {description} 的圖片。")
    return False

def main():
    # 【新增】綁定 F12 鍵，按下時觸發 os._exit(0) 立即中斷所有程序與執行緒
    keyboard.add_hotkey('f12', lambda: os._exit(0))
    print("【系統提示】已啟用安全機制：隨時按下 F12 可立即強制中止程式。")
    print("程式將在 0 秒後開始執行，請將視窗切換到準備狀態...")
    #time.sleep(1)

    try:
        # 步驟 A 跟 B 不變
        if not find_and_click('MapleIcon.png', 'Maple應用程式', confidence=0.9, timeout=3):
            return
        
        if not find_and_click('MapleMoneyMall.png', '楓幣商城', confidence=0.9, timeout=5):
            return
        # 【新增】將滑鼠移到畫面左上角的安全位置，避免遮擋密碼鍵盤或觸發按鈕發光
        # 🚨 注意：不要設定為 (0, 0)，因為這會觸發我們設定的 FAILSAFE 強制中斷！
        print("將滑鼠移至安全位置...")
        pyautogui.moveTo(100, 100)
        # 步驟 C：應付難搞的圖形密碼
        # 建議1：將 confidence 稍微調降至 0.8 或 0.85
        # 建議2：如果你截了不同版本的 0，可以寫成 ['Zero1.png', 'Zero2.png']
        if not find_and_click(['Zero.png'], '楓幣商城密碼', confidence=0.85, clicks=5, timeout=5):
            return

        if not find_and_click('Confirm.png', '楓幣商城確認', confidence=0.9, timeout=5):
            return
        
        if not find_and_click(['Sell.png'], '販賣楓幣', confidence=0.9, timeout=5):
            return

        # 【新增功能】點擊「販賣楓幣」後，輸入一次倒退鍵
        print("準備輸入倒退鍵...")
        time.sleep(0.5)               # 給遊戲介面 0.5 秒的反應時間
        pyautogui.press('backspace')  # 按下一次 Backspace
        time.sleep(0.5)               # 按完後稍作等待，再進行下一個動作
        pyautogui.write('6', interval=0.1)
        pyautogui.press('tab', presses=3, interval=0.1)
        pyautogui.write('1000', interval=0.1)
        if not find_and_click(['ApplySell.png'], '申請販售', confidence=0.9, timeout=5):
            return
        print("所有自動化步驟操作完成！")

    except pyautogui.FailSafeException:
        print("\n[警告] 已觸發安全機制，程式強制中斷。")
    except Exception as e:
        print(f"\n發生未預期的嚴重錯誤: {e}")

if __name__ == "__main__":
    main()