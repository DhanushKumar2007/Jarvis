import pyautogui
import subprocess
import time
import os
import threading
from PIL import ImageGrab
from voice import speak

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.2

CHROME_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe"),
]

scrolling = False
scroll_thread = None

def find_chrome():
    for p in CHROME_PATHS:
        if os.path.exists(p):
            return p
    return None

def continuous_scroll(direction):
    global scrolling
    while scrolling:
        pyautogui.scroll(direction)
        time.sleep(0.15)

def find_and_click_like():
    import numpy as np
    screenshot = ImageGrab.grab()
    img = np.array(screenshot)
    width, height = screenshot.size

    screen_cx = width // 2
    screen_cy = height // 2

    search_x1 = screen_cx - 300
    search_x2 = screen_cx + 300
    search_y1 = screen_cy - 200
    search_y2 = screen_cy + 200

    region = img[search_y1:search_y2, search_x1:search_x2]

    red_mask = (region[:,:,0] > 180) & (region[:,:,1] < 80) & (region[:,:,2] < 80)
    red_pixels = np.sum(red_mask)

    if red_pixels > 50:
        ys, xs = np.where(red_mask)
        cx = int(xs.mean()) + search_x1
        cy = int(ys.mean()) + search_y1
        print(f"[HANDS] Found red like button at ({cx}, {cy}), clicking")
        pyautogui.click(cx, cy)
        return True

    heart_y = screen_cy + 100
    heart_x = screen_cx - 180
    print(f"[HANDS] Clicking estimated like position ({heart_x}, {heart_y})")
    pyautogui.click(heart_x, heart_y)
    time.sleep(0.3)
    pyautogui.click(heart_x, heart_y)
    return True

def execute_action(action: dict):
    global scrolling, scroll_thread

    reply = action.get("reply", "")
    action_type = action.get("action_type", "speak")
    app = action.get("app", "")

    speak(reply)
    time.sleep(0.2)

    if action_type == "launch":

        if app == "instagram":
            print("[HANDS] Launching Instagram desktop app")
            subprocess.Popen(["explorer.exe", "shell:AppsFolder\\Facebook.InstagramBeta_8xx8rvfyw5nnt!App"])

        elif app == "chrome":
            url = action.get("url")
            chrome = find_chrome()
            if chrome:
                if url:
                    subprocess.Popen([chrome, url])
                else:
                    subprocess.Popen([chrome])
                print(f"[HANDS] Launched Chrome")
            else:
                subprocess.Popen(["start", url or "chrome"], shell=True)

        elif app == "notepad":
            subprocess.Popen(["notepad.exe"])

        elif app == "calc":
            subprocess.Popen(["calc.exe"])

        elif app == "explorer":
            subprocess.Popen(["explorer.exe"])

        elif app == "taskmgr":
            subprocess.Popen(["taskmgr.exe"])

        elif app == "code":
            subprocess.Popen(["code"], shell=True)

        else:
            subprocess.Popen(["start", app], shell=True)

    elif action_type == "scroll":
        scrolling = False
        time.sleep(0.1)
        direction = action.get("direction", -15)
        scrolling = True
        scroll_thread = threading.Thread(target=continuous_scroll, args=(direction,), daemon=True)
        scroll_thread.start()
        print(f"[HANDS] Scrolling {'down' if direction < 0 else 'up'} continuously")

    elif action_type == "stop_scroll":
        scrolling = False
        print("[HANDS] Scroll stopped")

    elif action_type == "like":
        scrolling = False
        time.sleep(0.3)
        find_and_click_like()

    elif action_type == "hotkey":
        keys = action.get("keys", [])
        print(f"[HANDS] Hotkey: {keys}")
        pyautogui.hotkey(*keys)

    elif action_type == "speak":
        pass