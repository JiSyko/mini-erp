import sqlite3
from contextlib import contextmanager
DATABASE_NAME = "mini_erp.db"

def create_connection():
    return sqlite3.connect(DATABASE_NAME)

@contextmanager
def get_db_connection():
    connection = create_connection()

    try:
        yield connection
    finally:
        connection.close()

def set_database_name(name):
    global DATABASE_NAME
    DATABASE_NAME = name

#Κανω connect με την βαση
def initialize_database():
    #Δημιουργω πινακα
    try:
        with get_db_connection() as connection:
            cursor = connection.cursor()

            with connection:
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS Products (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        price REAL NOT NULL CHECK(price >= 0),
                        stock INTEGER NOT NULL CHECK(stock >= 0)
                    )
                """)
        return True
    
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return False

#Προσθετουμε αντικειμενο στον πινακα
def add_product(name, price, stock):
    
    try:
        with get_db_connection() as connection:
            cursor = connection.cursor()

            with connection:
                cursor.execute(
                "INSERT INTO Products (name, price, stock) VALUES (?, ?, ?)",
                (name, price, stock)
                )
            return True
    
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return False
    
    except OverflowError as e:
        print(f"Number is too large: {e}")
        return False

#Φτιαχνω την εμφανιση αντικειμενου
def get_products():
    try:
        with get_db_connection() as connection:
            cursor = connection.cursor()

            cursor.execute("SELECT id, name, price, stock FROM Products ORDER BY id ASC")
            products = cursor.fetchall()

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return None, False
    
    return products, True

#Φτιαχνω την αναζητηση αντικειμενου απο το ID
def get_product_by_id(product_id):
    
    try:
        with get_db_connection() as connection:
            cursor = connection.cursor()

            cursor.execute("SELECT * FROM Products WHERE id = ?",
                        (product_id,)
            )
            product = cursor.fetchone()

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return None, False

    except OverflowError as e:
        print(f"Number is too large: {e}")
        return None, False
    
    return product, True
    
#φτιαχνω την αναζητηση αντικειμενου
def search_product(search_name):
    
    try:
        with get_db_connection() as connection:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT id, name, price, stock FROM Products WHERE name LIKE ? COLLATE NOCASE ORDER BY id ASC",
                (f'%{search_name}%',)
            )

            products = cursor.fetchall()

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return None, False
    
    return products, True

#Φτιαχνω την ενημερωση αντικειμενου
def update_product(product_id, new_price, new_stock):
    
    try:
        with get_db_connection() as connection:
            cursor = connection.cursor()

            with connection:
                cursor.execute(
                            "UPDATE Products SET price = ?, stock = ? WHERE id = ?",
                            (new_price, new_stock, product_id)
                )
                updated = cursor.rowcount
        return updated > 0, True

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return False, False

    except OverflowError as e:
        print(f"Number is too large: {e}")
        return False, False


#Φτιαχνω την διαγραφη αντικειμενου
def delete_product(product_id):
    
    try:
        with get_db_connection() as connection:
            cursor = connection.cursor()

            with connection:
                cursor.execute(
                            "DELETE FROM Products WHERE id = ?",
                            (product_id,)
                )
                deleted = cursor.rowcount
        return deleted > 0, True

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return False, False

    except OverflowError as e:
        print(f"Number is too large: {e}")
        return False, False

#Φτιαχνω την ενημερωση για χαμηλο αποθεμα
def get_low_stock_products():
    
    try:
        with get_db_connection() as connection:
            cursor = connection.cursor()

            cursor.execute(
                        "SELECT * FROM Products WHERE stock <= 5"
            )
            products = cursor.fetchall()

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return None, False

    return products, True
