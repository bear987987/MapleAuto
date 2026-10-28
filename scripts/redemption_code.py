import pyautogui
import time
import keyboard
import os
import threading  # 引入執行緒模組
import pyperclip

from utils.click_util import find_and_click, find_image_only
from utils.find_window_util import focus_window

def terminate_program():
    """強制終止程式的函式"""
    print("\n[系統] 偵測到 F12，強制終止程式...")
    os._exit(0)

def redeem_code_task():
    """按下 F1 後執行的批次兌換流程"""
    print("\n[執行] 偵測到 F1，開始執行兌換碼流程...")
    
    # 1. 讀取 Coupon.txt 檔案
    txt_filename = "Coupon.txt"
    log_filename = "RedemptionLog.txt"
    
    if not os.path.exists(txt_filename):
        print(f"[錯誤] 找不到檔案: {txt_filename}，流程中斷。")
        return
        
    with open(txt_filename, "r", encoding="utf-8") as f:
        coupons = [line.strip() for line in f if line.strip()]
        
    if not coupons:
        print(f"[錯誤] {txt_filename} 中沒有資料，流程中斷。")
        return
        
    print(f"成功讀取 {len(coupons)} 筆兌換碼。")

    # 將焦點切換至 MapleStory 視窗
    window_title = "MapleStory"
    print(f"嘗試將焦點切換至「{window_title}」...")
    if not focus_window(window_title):
        print("[錯誤] 無法切換視窗焦點，流程中斷。")
        return
    time.sleep(0.5)

    # 開始迴圈處理每一筆兌換碼
    for i, code in enumerate(coupons, 1):
        print(f"\n--- 正在處理第 {i}/{len(coupons)} 筆序號: {code} ---")
        
        pyperclip.copy(code)
        
        # 步驟 2: 點擊 Coupon.png
        print("尋找指定的輸入位置 (Coupon)...")
        if not find_and_click('assets/redemption_code/Coupon.png', '輸入框 (Coupon)'):
            print("[錯誤] 找不到 Coupon，流程中斷。")
            return
        time.sleep(0.2)

        # 步驟 3: 貼上剪貼簿內容 (Ctrl + V)
        print("正在貼上剪貼簿內容 (Ctrl + V)...")
        pyautogui.keyDown('ctrl')
        time.sleep(0.1)
        pyautogui.keyDown('v')
        time.sleep(0.1)
        pyautogui.keyUp('v')
        time.sleep(0.1)
        pyautogui.keyUp('ctrl')
        time.sleep(0.2)

        # 步驟 4: 點擊確認按鈕
        print("尋找確認按鈕 (CouponConfirm)...")
        if not find_and_click('assets/redemption_code/CouponConfirm.png', '確認按鈕 (CouponConfirm)'):
            print("[錯誤] 找不到 CouponConfirm，流程中斷。")
            return
            
        # 步驟 5: 判斷情況為兌換成功或失敗，並紀錄 log
        print("等待伺服器回應兌換結果...")
        # 網路延遲可能需要等一下，這邊給最長 10 秒等待結果畫面
        status_img = find_image_only(
            ['assets/redemption_code/RedemptionSuccessful.png', 'assets/redemption_code/RedemptionFailed.png'], 
            '兌換結果視窗', 
            timeout=10 
        )
        
        # 根據回傳的檔名判斷結果字串
        if status_img == 'assets/redemption_code/RedemptionSuccessful.png':
            status_text = "成功"
        elif status_img == 'assets/redemption_code/RedemptionFailed.png':
            status_text = "失敗"
        else:
            status_text = "未知(可能超時或畫面異常)"
            
        # 紀錄至 RedemptionLog.txt (使用 'a' 模式進行附加寫入)
        log_content = f"第{i}筆資料：{code}，儲值{status_text}\n"
        with open(log_filename, "a", encoding="utf-8") as log_file:
            log_file.write(log_content)
        print(f"[日誌] 已記錄：{log_content.strip()}")
        
        # 如果狀態不明確(找不到畫面)，就中斷以免錯亂；如果有找到，就點擊關閉視窗的確認鍵
        if status_img is None:
            print("[錯誤] 無法判斷兌換結果，為避免錯誤操作已中斷流程。")
            return
            
        # 尋找並點擊 RedemptionConfirm.png (關閉結果彈窗)
        print("尋找結果確認按鈕 (RedemptionConfirm)...")
        if not find_and_click('assets/redemption_code/RedemptionConfirm.png', '結果確認按鈕 (RedemptionConfirm)'):
            print("[錯誤] 找不到 RedemptionConfirm 導致無法關閉視窗，流程中斷。")
            return
            
        # 等待視窗關閉，準備進入下一迴圈
        time.sleep(1.0) 

    print("\n[成功] 所有兌換碼已處理完畢！")

def on_f1_pressed():
    # 建立一個新的執行緒，避免 F1 阻塞鍵盤監聽，維持 F12 的有效性
    task_thread = threading.Thread(target=redeem_code_task)
    task_thread.daemon = True
    task_thread.start()

def main():
    print("==============================")
    print("兌換碼自動化程式已啟動！")
    print(" - 按下 [F1] : 執行批次兌換流程")
    print(" - 按下 [F12]: 強制終止程式")
    print("==============================")
    
    keyboard.add_hotkey('f1', on_f1_pressed)
    keyboard.add_hotkey('f12', terminate_program)
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    main()
