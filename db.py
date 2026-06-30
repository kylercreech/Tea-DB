import mysql.connector
from config import DB_CONFIG

def add_steep(tea_id, steep_date, amt_used, steep_notes):
    query = """
        INSERT INTO `Steep Log` (tea_id, steep_date, amt_used, notes)
        VALUES (%s, %s, %s, %s)
    """
    try:
        with mysql.connector.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, (tea_id, steep_date, amt_used, steep_notes))
            conn.commit()
        print("Steep Logged Successfully")
    except mysql.connector.Error as e:
        print(f"Database Error: {e}")

def add_tea(type_id, tea_name, vintage, origin_id, date_purchased, vendor_id):
    query = """
        INSERT INTO Teas (type_id, tea_name, vintage, origin_id, date_purchased, vendor_id)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    try:
        with mysql.connector.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, (type_id, tea_name, vintage, origin_id, date_purchased, vendor_id))
            conn.commit()
        print("Tea Logged Successfully")
    except mysql.connector.Error as e:
        print(f"Database Error: {e}")

def add_vendor(vendor_name, origin_id):
    query = """
        INSERT INTO Vendors (vendor_name, origin_id)
        VALUES (%s, %s)
    """
    try:
        with mysql.connector.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, (vendor_name, origin_id))
            conn.commit()
        print("Vendor logged successfully")
    except mysql.connector.Error as e:
        print(f"Database error: {e}")

def add_origin(origin_name):
    query = """ INSERT INTO Origins (origin_name)
    VALUES (%s)
    """
    try:
        with mysql.connector.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, (origin_name,))
            conn.commit()
        print("Origin logged successfully")
    except mysql.connector.Error as e:
        print(f"Database error: {e}")

def add_type(type_name):
    query = """
        INSERT INTO `Tea Types` (type_name)
        VALUES (%s)
    """
    try:
        with mysql.connector.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, (type_name,))
            conn.commit()
        print("Tea type logged successfully")
    except mysql.connector.Error as e:
        print(f"Database error: {e}")

def get_options(table, id_col, name_col):
    try:
        with mysql.connector.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cursor:
                cursor.execute(f"SELECT {id_col}, {name_col} FROM {table}")
                return cursor.fetchall()
    except mysql.connector.Error as e:
        print(f"Database error: {e}")
        return []

