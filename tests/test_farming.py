import pytest
from unittest.mock import MagicMock, patch
from bot import CoCBot
import numpy as np

@patch('bot.ADBClient')
@patch('bot.Vision')
def test_train_troops(mock_vision_class, mock_adb_class):
    mock_adb = mock_adb_class.return_value
    mock_adb.get_device_size.return_value = (1920, 1080)

    bot = CoCBot(client=mock_adb)
    bot.train_troops()

    # Check if tap was called 4 times (Train button, Quick Train tab, Preset 1, Close)
    assert mock_adb.tap.call_count == 4

@patch('bot.ADBClient')
@patch('bot.Vision')
def test_run_loop_return_home(mock_vision_class, mock_adb_class):
    mock_adb = mock_adb_class.return_value
    mock_vision = mock_vision_class.return_value

    mock_adb.connect.return_value = True
    mock_adb.get_screenshot.return_value = np.zeros((100, 100, 3))
    mock_adb.get_device_size.return_value = (1920, 1080)

    bot = CoCBot(client=mock_adb)
    bot.running = True

    # side_effect to find return_home.png then stop
    def find_template_side_effect(screenshot, template_path, **kwargs):
        if "return_home.png" in template_path:
            bot.running = False
            return (100, 100)
        return None

    mock_vision.find_template.side_effect = find_template_side_effect

    bot.run_loop()

    # Check if tap was called for return home
    mock_adb.tap.assert_any_call(100, 100)
    # Check if train_troops was called (it calls tap 4 times)
    assert mock_adb.tap.call_count >= 5

@patch('win_client.win32gui')
@patch('win_client.pyautogui')
def test_win_client_connect(mock_pyautogui, mock_win32gui):
    from win_client import WinClient
    mock_win32gui.FindWindow.return_value = 12345

    client = WinClient(window_title="TestWindow")
    assert client.connect() is True
    assert client.hwnd == 12345
    mock_win32gui.FindWindow.assert_called_with(None, "TestWindow")
