try:
    import win32gui
    import win32ui
    import win32con
    import pyautogui
except ImportError:
    # These will be mocked in tests
    win32gui = None
    win32ui = None
    win32con = None
    pyautogui = None

import numpy as np
from PIL import Image

class WinClient:
    def __init__(self, window_title="BlueStacks"):
        self.window_title = window_title
        self.hwnd = None

    def connect(self):
        """Finds the window handle for the specified title."""
        if win32gui is None:
            return False
        self.hwnd = win32gui.FindWindow(None, self.window_title)
        return self.hwnd != 0

    def get_device_size(self):
        """Returns the window size as (width, height)."""
        if not self.hwnd:
            if not self.connect():
                return None

        rect = win32gui.GetWindowRect(self.hwnd)
        w = rect[2] - rect[0]
        h = rect[3] - rect[1]
        return w, h

    def get_screenshot(self):
        """Captures the window content and returns it as a numpy array."""
        if not self.hwnd or win32gui is None:
            if not self.connect():
                return None

        rect = win32gui.GetWindowRect(self.hwnd)
        w = rect[2] - rect[0]
        h = rect[3] - rect[1]

        hwndDC = win32gui.GetWindowDC(self.hwnd)
        mfcDC  = win32ui.CreateDCFromHandle(hwndDC)
        saveDC = mfcDC.CreateCompatibleDC()

        saveBitMap = win32ui.CreateBitmap()
        saveBitMap.CreateCompatibleBitmap(mfcDC, w, h)

        saveDC.SelectObject(saveBitMap)

        # Use PrintWindow with PW_RENDERFULLCONTENT (0x2) for hardware accelerated windows
        result = win32gui.PrintWindow(self.hwnd, saveDC.GetSafeHdc(), 2)

        bmpinfo = saveBitMap.GetInfo()
        bmpstr = saveBitMap.GetBitmapBits(True)

        im = Image.frombuffer(
            'RGB',
            (bmpinfo['bmWidth'], bmpinfo['bmHeight']),
            bmpstr, 'raw', 'BGRX', 0, 1)

        win32gui.DeleteObject(saveBitMap.GetHandle())
        saveDC.DeleteDC()
        mfcDC.DeleteDC()
        win32gui.ReleaseDC(self.hwnd, hwndDC)

        if result == 1:
            return np.array(im)
        return None

    def tap(self, x, y):
        """Performs a click at (x, y) relative to the window."""
        if not self.hwnd or pyautogui is None:
            if not self.connect():
                return

        rect = win32gui.GetWindowRect(self.hwnd)
        # Convert relative coordinates to screen coordinates
        screen_x = rect[0] + x
        screen_y = rect[1] + y
        pyautogui.click(screen_x, screen_y)

    def swipe(self, x1, y1, x2, y2, duration=200):
        """Performs a swipe from (x1, y1) to (x2, y2) relative to the window."""
        if not self.hwnd or pyautogui is None:
            if not self.connect():
                return

        rect = win32gui.GetWindowRect(self.hwnd)
        start_x = rect[0] + x1
        start_y = rect[1] + y1
        end_x = rect[0] + x2
        end_y = rect[1] + y2
        pyautogui.moveTo(start_x, start_y)
        pyautogui.dragTo(end_x, end_y, duration=duration/1000.0, button='left')
