import pytest
import numpy as np
import cv2
import os
from vision import Vision

def test_find_template(tmp_path):
    vision = Vision()

    # Create a large random background
    screenshot = np.random.randint(0, 256, (200, 200, 3), dtype=np.uint8)

    # Create a unique template
    template = np.zeros((20, 20, 3), dtype=np.uint8)
    template[:, :] = [255, 128, 64] # Unique color in BGR

    # Place template in screenshot at (100, 100) top-left
    screenshot[100:120, 100:120] = template

    # Save template
    template_path = str(tmp_path / "template.png")
    cv2.imwrite(template_path, template)

    # Vision expects RGB screenshot
    screenshot_rgb = cv2.cvtColor(screenshot, cv2.COLOR_BGR2RGB)

    pos = vision.find_template(screenshot_rgb, template_path, threshold=0.99)

    assert pos is not None
    # Top-left is (100, 100), size is (20, 20), center should be (110, 110)
    assert pos == (110, 110)

def test_find_template_not_found(tmp_path):
    vision = Vision()
    screenshot = np.random.randint(0, 256, (200, 200, 3), dtype=np.uint8)
    screenshot_rgb = cv2.cvtColor(screenshot, cv2.COLOR_BGR2RGB)

    template = np.zeros((20, 20, 3), dtype=np.uint8)
    template[:, :] = [1, 2, 3] # Color that's very unlikely to match highly

    template_path = str(tmp_path / "template.png")
    cv2.imwrite(template_path, template)

    pos = vision.find_template(screenshot_rgb, template_path, threshold=0.99)
    assert pos is None
