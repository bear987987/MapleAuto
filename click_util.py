import pyautogui
import time

# 統一將全域安全設定放在這裡
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.2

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
                    return True  # 成功找到並點擊，回傳 True
            except pyautogui.ImageNotFoundException:
                pass
            except Exception:
                pass
                
        # 所有圖片都找過一輪沒找到，才休息 0.5 秒
        time.sleep(0.5)
        
    print(f"[失敗] 等待 {timeout} 秒後，畫面上仍未出現 {description} 的圖片。")
    return False # 失敗，回傳 False