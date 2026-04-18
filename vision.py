import cv2
import numpy as np

class Vision:
    def __init__(self):
        pass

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
