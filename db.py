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

def get_options(table, id_col, *name_cols):
    cols = ", ".join(name_cols)
    try:
        with mysql.connector.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cursor:
                cursor.execute(f"SELECT {id_col}, {cols} FROM `{table}`")
                return cursor.fetchall()
    except mysql.connector.Error as e:
        print(f"Database error: {e}")
        return []

def steep_log(limit=None):
    query = """
        SELECT
            tea.tea_name,
            types.type_name,
            log.steep_date,
            log.amt_used,
            log.notes
        FROM `Steep Log` log
        JOIN Teas tea ON tea.tea_id = log.tea_id
        JOIN `Tea Types` types ON types.type_id = tea.type_id
        ORDER BY log.steep_date DESC
    """
    if limit:
        query += " LIMIT %s"
    try:
        with mysql.connector.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, (limit,) if limit else None)
                return cursor.fetchall()
    except mysql.connector.Error as e:
        print(f"Database error: {e}")
        return []
    
def all_teas(limit=None):
    query = """
        SELECT
            tea.tea_name,
            types.type_name,
            origins.origin_name,
            tea.vintage,
            vendors.vendor_name,
            tea.date_purchased
        FROM Teas tea
        JOIN `Tea Types` types ON types.type_id = tea.type_id
        JOIN Origins origins ON origins.origin_id = tea.origin_id
        JOIN Vendors vendors ON vendors.vendor_id = tea.vendor_id
    """
    if limit:
        query += " LIMIT %s"
    try:
        with mysql.connector.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, (limit,) if limit else None)
                return cursor.fetchall()
    except mysql.connector.Error as e:
        print(f"Database error: {e}")
        return []
    
def get_teas_with_vendors():
    query = """
        SELECT t.tea_id, t.tea_name, v.vendor_name
        FROM Teas t
        LEFT JOIN Vendors v ON t.vendor_id = v.vendor_id
        ORDER BY t.tea_name
    """
    try:
        with mysql.connector.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cursor:
                cursor.execute(query)
                return cursor.fetchall()
    except mysql.connector.Error as e:
        print(f"Database error: {e}")
        return []