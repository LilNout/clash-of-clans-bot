import sys
from bot import CoCBot
from adb_client import ADBClient
from win_client import WinClient

def print_menu():
    print("\n--- CoC Bot Mod Menu ---")
    print("1. Start Bot")
    print("2. Set Loot Thresholds")
    print("3. Change Bot Mode (ADB/Windows)")
    print("4. Exit")

def main():
    client = ADBClient()
    bot = CoCBot(client=client)

    while True:
        print_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            try:
                bot.start()
            except KeyboardInterrupt:
                bot.stop()
        elif choice == '2':
            try:
                gold = int(input("Enter minimum gold: "))
                elixir = int(input("Enter minimum elixir: "))
                bot.loot_threshold = {"gold": gold, "elixir": elixir}
                print(f"Thresholds set to Gold: {gold}, Elixir: {elixir}")
            except ValueError:
                print("Invalid input. Please enter numbers.")
        elif choice == '3':
            print("\nSelect Bot Mode:")
            print("1. ADB (Android Emulator)")
            print("2. Windows (Native BlueStacks window)")
            mode_choice = input("Choice: ")
            if mode_choice == '1':
                client = ADBClient()
                bot.adb = client
                print("Switched to ADB mode.")
            elif mode_choice == '2':
                client = WinClient()
                bot.adb = client
                print("Switched to Windows mode.")
            else:
                print("Invalid choice.")
        elif choice == '4':
            print("Exiting...")
            sys.exit()
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
