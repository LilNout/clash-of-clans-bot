import time
import random
from adb_client import ADBClient
from vision import Vision

class CoCBot:
    def __init__(self, client=None):
        self.adb = client if client else ADBClient()
        self.vision = Vision()
        self.running = False
        self.loot_threshold = {"gold": 100000, "elixir": 100000}

    def start(self):
        self.running = True
        print("Bot started...")
        self.run_loop()

    def stop(self):
        self.running = False
        print("Bot stopped.")

    def train_troops(self):
        """Navigates to the training menu and trains troops using a quick train preset."""
        print("Training troops...")
        size = self.adb.get_device_size()
        if not size:
            # Fallback coordinates
            train_button = (50, 900)
            quick_train_tab = (400, 100)
            train_preset_1 = (1400, 300)
            close_button = (1700, 100)
        else:
            w, h = size
            train_button = (int(w * 0.05), int(h * 0.9))
            quick_train_tab = (int(w * 0.3), int(h * 0.1))
            train_preset_1 = (int(w * 0.8), int(h * 0.3))
            close_button = (int(w * 0.95), int(h * 0.1))

        # Click Train button
        self.adb.tap(train_button[0], train_button[1])
        time.sleep(1)
        # Click Quick Train tab
        self.adb.tap(quick_train_tab[0], quick_train_tab[1])
        time.sleep(1)
        # Click Train on preset 1
        self.adb.tap(train_preset_1[0], train_preset_1[1])
        time.sleep(1)
        # Close menu
        self.adb.tap(close_button[0], close_button[1])
        time.sleep(1)

    def deploy_troops(self):
        """Deploys troops at the four corners of the base."""
        size = self.adb.get_device_size()
        if not size:
            # Fallback to hardcoded if size cannot be determined
            corners = [(100, 100), (1800, 100), (100, 900), (1800, 900)]
        else:
            w, h = size
            corners = [
                (int(w * 0.1), int(h * 0.1)),
                (int(w * 0.9), int(h * 0.1)),
                (int(w * 0.1), int(h * 0.9)),
                (int(w * 0.9), int(h * 0.9))
            ]

        print(f"Deploying troops on {size if size else 'default'} resolution...")
        for corner in corners:
            self.adb.tap(corner[0], corner[1])
            time.sleep(random.uniform(0.1, 0.3))

    def run_loop(self):
        if not self.adb.connect():
            print("No device connected. Exiting.")
            self.running = False
            return

        while self.running:
            screenshot = self.adb.get_screenshot()

            # Check for Attack button
            attack_pos = self.vision.find_template(screenshot, "assets/attack_button.png")
            if attack_pos:
                print("Attack button found! Clicking...")
                self.adb.tap(attack_pos[0], attack_pos[1])
                time.sleep(2)
                continue

            # Check for Next button (searching for base)
            next_pos = self.vision.find_template(screenshot, "assets/next_button.png")
            if next_pos:
                print(f"Checking base against thresholds: Gold > {self.loot_threshold['gold']}, Elixir > {self.loot_threshold['elixir']}")

                loot = self.vision.extract_loot(screenshot)
                if loot:
                    print(f"Loot found: Gold: {loot['gold']}, Elixir: {loot['elixir']}")
                    is_good_base = loot['gold'] >= self.loot_threshold['gold'] and loot['elixir'] >= self.loot_threshold['elixir']
                else:
                    print("Could not extract loot via OCR, using random chance.")
                    is_good_base = random.random() < 0.2

                if is_good_base:
                    print("Good base found based on thresholds! Attacking...")
                    self.deploy_troops()
                    # Check for end of battle
                    for _ in range(30):
                        time.sleep(2)
                        # Look for return home button
                        inner_screenshot = self.adb.get_screenshot()
                        return_home_pos = self.vision.find_template(inner_screenshot, "assets/return_home.png")
                        if return_home_pos:
                            print("Battle finished! Returning home...")
                            self.adb.tap(return_home_pos[0], return_home_pos[1])
                            time.sleep(5)
                            self.train_troops()
                            break
                        if not self.running: break
                else:
                    print("Loot below thresholds. Clicking Next...")
                    self.adb.tap(next_pos[0], next_pos[1])
                    time.sleep(2)
                continue

            # Check for Return Home button outside of battle search (e.g. if we are stuck)
            return_home_pos = self.vision.find_template(screenshot, "assets/return_home.png")
            if return_home_pos:
                print("Return Home button found! Clicking...")
                self.adb.tap(return_home_pos[0], return_home_pos[1])
                time.sleep(5)
                self.train_troops()
                continue

            print("Waiting for game state...")
            time.sleep(5)
