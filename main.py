import sys
from bot import CoCBot

def print_menu():
    print("\n--- CoC Bot Mod Menu ---")
    print("1. Start Bot")
    print("2. Set Loot Thresholds")
    print("3. Exit")

def main():
    bot = CoCBot()

    while True:
        print_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            try:
                bot.start()
            except KeyboardInterrupt:
                bot.stop()
        elif choice == '2':
            gold = int(input("Enter minimum gold: "))
            elixir = int(input("Enter minimum elixir: "))
            bot.loot_threshold = {"gold": gold, "elixir": elixir}
            print(f"Thresholds set to Gold: {gold}, Elixir: {elixir}")
        elif choice == '3':
            print("Exiting...")
            sys.exit()
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
