import os
import questionary
from markets import get_market_input, view_all_markets, search_by_category


def clear_screen():
    os.system("clear")


def main():
    while True:
        clear_screen()

        print("Welcome to Ostium Market Explorer!\n")

        choice = questionary.select(
            "Choose an option:",
            choices=[
                "Search for a market",
                "View all markets",
                "Search by category",
                "Exit",
            ],
        ).ask()

        if choice == "Search for a market":
            clear_screen()
            get_market_input()
            input("\nPress Enter to return to the menu...")

        elif choice == "View all markets":
            clear_screen()
            view_all_markets()
            input("\nPress Enter to return to the menu...")

        elif choice == "Search by category":
            clear_screen()
            search_by_category()
            input("\nPress Enter to return to the menu...")

        elif choice == "Exit":
            clear_screen()
            print("Goodbye!")
            break




if __name__ == "__main__":
    main()