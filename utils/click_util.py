import pyautogui
import time
from .paths import get_resource_path

# 統一將全域安全設定放在這裡
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.2

def find_and_click(image_names, description, confidence=0.85, clicks=1, timeout=5, grayscale=True):
    print(f"正在尋找 {description} ... (最長等待 {timeout} 秒)")
    start_time = time.time()
    
    if isinstance(image_names, str):
        image_names = [image_names]
    
    while time.time() - start_time < timeout:
        for img in image_names:
            try:
                # 【修改】透過 get_resource_path 轉換圖片路徑
                img_path = get_resource_path(img)
                location = pyautogui.locateCenterOnScreen(img_path, confidence=confidence, grayscale=grayscale)
                
                if location is not None:
                    print(f"找到 {description} (符合特徵: {img})！座標在 {location}，點擊 {clicks} 次...")
                    for _ in range(clicks):
                        pyautogui.click(location)
                    return True  # 成功找到並點擊，回傳 True
            except pyautogui.ImageNotFoundException:
                pass
            except Exception:
                pass
                
        time.sleep(0.5)
        
    print(f"[失敗] 等待 {timeout} 秒後，畫面上仍未出現 {description} 的圖片。")
    return False 

def find_image_only(image_names, description, confidence=0.85, timeout=5, grayscale=True):
    print(f"正在尋找 {description} ... (最長等待 {timeout} 秒)")
    start_time = time.time()
    
    if isinstance(image_names, str):
        image_names = [image_names]
        
    while time.time() - start_time < timeout:
        for img in image_names:
            try:
                # 【修改】透過 get_resource_path 轉換圖片路徑
                img_path = get_resource_path(img)
                location = pyautogui.locateCenterOnScreen(img_path, confidence=confidence, grayscale=grayscale)
                if location is not None:
                    print(f"找到 {description} (符合特徵: {img})！")
                    return img  # 成功找到，回傳檔名
            except pyautogui.ImageNotFoundException:
                pass
            except Exception:
                pass
            
        time.sleep(0.5)
        
    print(f"[失敗] 等待 {timeout} 秒後，畫面上仍未出現 {description} 的圖片。")
    return None
