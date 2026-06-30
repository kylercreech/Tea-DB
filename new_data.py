from db import add_tea, get_options, add_vendor, add_origin, add_type
from steep_logger import valid_date

def new_data_main():
    print("Welcome to TeaDB Data Addition")
    print("\n-- Data Types --\n1. New Tea\n2. New Vendor\n3. New Origin\n4. New Tea Type\n5. Exit")
    run_type = 0
    try:
        while run_type != 5:
            run_type = int(input("What data would you like to add?: "))
            match run_type:
                case 1:
                    log_tea()
                case 2:
                    log_vendor()
                case 3:
                    log_origin()
                case 4:
                    log_type()
    except ValueError:
        print("Invalid Input. Please enter a number on the list.")
        input("Press any key to try again...")

def log_tea():
    type_id = get_id()
    tea_name = input("Enter the name of the tea: ")
    vintage = int(input("Enter the vintage (year produced) of the tea: "))
    origin_id = get_origin()
    date_purchased = valid_date("When did you buy it? (YYYY-MM-DD)")
    vendor_id = get_vendor()
    add_tea(type_id, tea_name, vintage, origin_id, date_purchased, vendor_id)

def log_vendor():
    vendor_name = input("What is the name of the vendor?: ")
    origin_id = get_origin()
    add_vendor(vendor_name, origin_id)

def log_origin():
    origin_name = input("What is the name of the origin?: ")
    add_origin(origin_name)

def log_type():
    type_name = input("What is the name of the new type?: ")
    add_type(type_name)

def get_id():
    print("\n-- Tea Types --")
    types = get_options("`Tea Types`", "type_id", "type_name")
    for row in types:
        print(f"{row[0]}: {row[1]}")
    valid_ids = [row[0] for row in types]
    type_id = valid_id(valid_ids)
    return type_id

def get_origin():
    print("\n-- Origins --")
    types = get_options("Origins", "origin_id", "origin_name")
    for row in types:
        print(f"{row[0]}: {row[1]}")
    valid_ids = [row[0] for row in types]
    origin_id = valid_id(valid_ids)
    return origin_id

def get_vendor():
    print("\n-- Vendors --")
    types = get_options("Vendors", "vendor_id", "vendor_name")
    for row in types:
        print(f"{row[0]}: {row[1]}")
    valid_ids = [row[0] for row in types]
    vendor_id = valid_id(valid_ids)
    return vendor_id

def valid_id(valid_ids):
    test_id = None
    while test_id not in valid_ids:
        try:
            test_id = int(input("Choose ID #: "))
            if test_id not in valid_ids:
                print("Selection invalid. Choose an existing ID")
        except ValueError:
            print("Invalid input. Please choose a valid number")
    return test_id

if __name__ == '__new_data_main__':
    new_data_main()