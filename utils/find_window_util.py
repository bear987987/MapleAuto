import win32gui
import win32con

def focus_window(window_title):
    """
    尋找指定標題的視窗，並將其還原、推到最上層並取得焦點
    """
    # 1. 尋找符合標題的視窗 Handle (HWND)
    hwnd = win32gui.FindWindow(None, window_title)
    
    if hwnd:
        try:
            # 2. 如果視窗被最小化了，強制還原它
            win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
            
            # 3. 將視窗推到最上層，並讓它成為目前的輸入焦點
            win32gui.SetForegroundWindow(hwnd)
            return True # 成功則回傳 True
        except Exception as e:
            print(f"切換視窗焦點時發生錯誤: {e}")
            return False # 失敗則回傳 False
    else:
        print(f"找不到標題為「{window_title}」的視窗")
        return False