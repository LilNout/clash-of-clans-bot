from ppadb.client import Client as AdbClient
import numpy as np
from PIL import Image
import io

class ADBClient:
    def __init__(self, host="127.0.0.1", port=5037):
        self.host = host
        self.port = port
        self.client = AdbClient(host=self.host, port=self.port)
        self.device = None

    def connect(self):
        """Connect to the first available device."""
        try:
            devices = self.client.devices()
            if len(devices) == 0:
                return False
            self.device = devices[0]
            return True
        except Exception:
            return False

    def get_device_size(self):
        """Returns the device screen resolution as (width, height)."""
        if not self.device:
            if not self.connect():
                return None

        size_str = self.device.shell("wm size")
        # Example output: "Physical size: 1080x1920"
        if "size:" in size_str:
            size = size_str.split(":")[-1].strip().split("x")
            return int(size[0]), int(size[1])
        return None

    def get_screenshot(self):
        """Captures a screenshot and returns it as a numpy array."""
        if not self.device:
            if not self.connect():
                return None

        result = self.device.screencap()
        if result:
            image = Image.open(io.BytesIO(result))
            return np.array(image)
        return None

    def tap(self, x, y):
        """Performs a tap at (x, y)."""
        if not self.device:
            if not self.connect():
                return
        self.device.shell(f"input tap {x} {y}")

    def swipe(self, x1, y1, x2, y2, duration=200):
        """Performs a swipe from (x1, y1) to (x2, y2)."""
        if not self.device:
            if not self.connect():
                return
        self.device.shell(f"input swipe {x1} {y1} {x2} {y2} {duration}")
