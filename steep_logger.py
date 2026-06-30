import re
from db import add_steep

# Main function runs logging function and exits with user input
def steep_logger_main():
    print('Welcome to TeaDB Steep Logger!')
    try:
        run_prog = input('Would you like to log a steep? (Y/N): ')
        while run_prog.upper() == "Y":
            log_steep()
            run_prog = input("Log another steep? (Y/N): ")
    except ValueError:
        print("Invalid input. Please type 'y' or 'n'")
        input("Press any key to try again...")

# Takes inputs for values of `Steep Log` Table, runs function to add to DB
def log_steep():
    tea_id = input('Which tea did you drink? (ID #): ')
    steep_date = valid_date("When did you make it? (YYYY-MM-DD)")
    steep_amt = valid_amt()
    steep_notes = input('Please type any tasting or brewing notes here: ')
    add_steep(tea_id, steep_date, steep_amt, steep_notes)
    print("Logged Data:")
    print(f"ID: {tea_id}\nDate: {steep_date}\nAmt: {steep_amt}\nNotes: {steep_notes}")

# Validates date format for steep_date var
def valid_date(s):
    date_valid = False
    while date_valid == False:
        test_date = input(s)
        format = r'^\d{4}-\d{2}-\d{2}$'
        if re.match(format, test_date):
            date_valid = True
        else:
            print("Date invalid. Please try again")
    return test_date

# Validates float given in amt_used var
def valid_amt():
    amt_valid = False
    while amt_valid == False:
        try:
            test_amt = float(input('How much did you use? (g): '))
            amt_valid = True
        except ValueError:
            print("Amount invalid. Please try again")
    return test_amt

if __name__ == "__steep_logger_main__":
    steep_logger_main()