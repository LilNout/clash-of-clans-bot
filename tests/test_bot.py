import pytest
from unittest.mock import MagicMock, patch
from bot import CoCBot
import numpy as np

@patch('bot.ADBClient')
@patch('bot.Vision')
def test_bot_run_loop_attack(mock_vision_class, mock_adb_class):
    mock_adb = mock_adb_class.return_value
    mock_vision = mock_vision_class.return_value

    mock_adb.connect.return_value = True
    mock_adb.get_screenshot.return_value = np.zeros((100, 100, 3))

    bot = CoCBot()
    bot.running = True

    # Use a side effect to return (50, 50) then stop the bot
    def side_effect(screenshot, template_path, **kwargs):
        if "attack_button.png" in template_path:
            bot.running = False # Stop the loop after this check
            return (50, 50)
        return None

    mock_vision.find_template.side_effect = side_effect

    bot.run_loop()

    mock_adb.tap.assert_called_with(50, 50)
