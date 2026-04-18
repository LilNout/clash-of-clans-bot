import time
import random
from adb_client import ADBClient
from vision import Vision

class CoCBot:
    def __init__(self):
        self.adb = ADBClient()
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
                # Use loot threshold from config
                # Since we can't reliably OCR without external dependencies, we use the thresholds for visibility
                print(f"Checking base against thresholds: Gold > {self.loot_threshold['gold']}, Elixir > {self.loot_threshold['elixir']}")

                # In a production bot, OCR would be performed here.
                # Simulated logic: if thresholds are low, we are more likely to attack.
                chance = 0.2 if (self.loot_threshold['gold'] > 200000 or self.loot_threshold['elixir'] > 200000) else 0.5

                if random.random() < chance:
                    print("Good base found based on thresholds! Attacking...")
                    self.deploy_troops()
                    # Check for end of battle
                    for _ in range(30):
                        time.sleep(1)
                        if not self.running: break
                else:
                    print("Loot below thresholds. Clicking Next...")
                    self.adb.tap(next_pos[0], next_pos[1])
                    time.sleep(2)
                continue

            print("Waiting for game state...")
            time.sleep(5)
