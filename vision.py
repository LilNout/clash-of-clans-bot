import cv2
import numpy as np
import pytesseract
import re

class Vision:
    def __init__(self):
        pass

    def extract_loot(self, screenshot):
        """
        Extracts gold and elixir amounts from the screenshot using OCR.
        """
        if screenshot is None:
            return None

        # Gold and Elixir are usually in the top left or top right depending on the screen
        # Let's assume some relative crops for gold and elixir
        h, w, _ = screenshot.shape

        # Adjust these crops based on the actual UI
        gold_crop = screenshot[int(h*0.05):int(h*0.15), int(w*0.75):int(w*0.95)]
        elixir_crop = screenshot[int(h*0.15):int(h*0.25), int(w*0.75):int(w*0.95)]

        def ocr_amount(img):
            gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
            _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV)
            text = pytesseract.image_to_string(thresh, config='--psm 7 digits')
            # Clean up text to get only digits
            digits = re.sub(r'\D', '', text)
            return int(digits) if digits else 0

        try:
            gold = ocr_amount(gold_crop)
            elixir = ocr_amount(elixir_crop)
            return {"gold": gold, "elixir": elixir}
        except Exception as e:
            print(f"OCR Error: {e}")
            return None

    def find_template(self, screenshot, template_path, threshold=0.8):
        """
        Finds a template image within a screenshot.
        Returns the (x, y) coordinates of the center of the match, or None if not found.
        """
        if screenshot is None:
            return None

        # Convert screenshot to BGR for OpenCV
        img_bgr = cv2.cvtColor(screenshot, cv2.COLOR_RGB2BGR)
        template = cv2.imread(template_path)

        if template is None:
            return None

        # TM_CCOEFF_NORMED can return high values for flat areas.
        # TM_SQDIFF_NORMED is often more robust for exact matches.
        res = cv2.matchTemplate(img_bgr, template, cv2.TM_SQDIFF_NORMED)
        min_val, _, min_loc, _ = cv2.minMaxLoc(res)

        # For TM_SQDIFF_NORMED, smaller is better. 0 is perfect match.
        # threshold here needs to be re-interpreted.
        # Let's say we want at least 1 - threshold similarity.
        if min_val <= (1 - threshold):
            h, w, _ = template.shape
            center_x = min_loc[0] + w // 2
            center_y = min_loc[1] + h // 2
            return (int(center_x), int(center_y))

        return None
