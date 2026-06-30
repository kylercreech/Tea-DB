from steep_logger import steep_logger_main
from new_data import new_data_main

def main():
    print("\n-- Welcome to TeaDB Interface --")
    active = True
    while active:
        print("1. Log Steep\n2. Add New Data\n3. Exit")
        try:
            user_mode = int(input("What would you like to do?: "))
            if user_mode == 1:
                steep_logger_main()
            elif user_mode == 2:
                new_data_main()
            elif user_mode == 3:
                active = False
            else:
                print("Please choose a number from the list.\n")
                input("Press any key to try again...")
        except ValueError:
            print("Invalid input. Please choose a number from the list.")
            input("Press any key to try again...")
    print("Goodbye!")

if __name__ == "__main__":
    main()