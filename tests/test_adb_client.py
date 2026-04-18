import pytest
from unittest.mock import MagicMock, patch
from adb_client import ADBClient
import numpy as np
from PIL import Image
import io

@patch('adb_client.AdbClient')
def test_adb_connect(mock_adb_client_class):
    mock_client = mock_adb_client_class.return_value
    mock_client.devices.return_value = [MagicMock()]

    adb = ADBClient()
    assert adb.connect() is True
    assert adb.device is not None

@patch('adb_client.AdbClient')
def test_adb_connect_fail(mock_adb_client_class):
    mock_client = mock_adb_client_class.return_value
    mock_client.devices.return_value = []

    adb = ADBClient()
    assert adb.connect() is False
    assert adb.device is None

@patch('adb_client.AdbClient')
def test_get_screenshot(mock_adb_client_class):
    adb = ADBClient()
    mock_device = MagicMock()
    adb.device = mock_device

    # Create a dummy image bytes
    img = Image.new('RGB', (100, 100), color='red')
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    mock_device.screencap.return_value = img_byte_arr.getvalue()

    screenshot = adb.get_screenshot()
    assert isinstance(screenshot, np.ndarray)
    assert screenshot.shape == (100, 100, 3)
