import math
from database import initialize_database, add_product as db_add_product, get_products, search_product as db_search_product, update_product as db_update_product, get_product_by_id, delete_product as db_delete_product, get_low_stock_products

#function για να μου εμφανιζει ολα τα προιοντα
def view_products():
    products, found = get_products()
    if not found:
        print("Database error!")   
    elif not products:
        print ("======== No products available! ========")
    else:
        print ("========== INVENTORY ==========")
        for product in products:
            print (f"ID: {product[0]}")
            print (f"Product: {product[1]}")
            print (f"Price: {product[2]:.2f}€")
            print (f"Stock: {product[3]}\n")

#function για να προσθετω προιοντα
def add_product():
    
    name = input("Give product name: ").strip()

    if name:
        try:
            price = float(input("Give product price: "))
            if not math.isfinite(price) or price < 0:
                print ("invalid price!")
                return

        except ValueError:
            print ("Please enter a valid price!")
            return
        
        try:
            stock = int(input("Give stock of product: "))
            if stock > 9223372036854775807 or stock < 0:
                print ("invalid stock!")
                return 

        except ValueError:
            print ("Please enter valid stock!")
            return
        
        result = db_add_product(name, price, stock)
        if result:
            print ("Product added successfully!")
        else:
            print ("Failed to add product!")

    else:
        print ("Product name cannot be empty!")

#function για την αναζητηση προιοντων
def search_product():
    search_name = input("Give product to search: ").strip()

    if not search_name:
        print("Product name cannot be empty!")
        return

    found_product, found = db_search_product(search_name)

    if not found:
        print("Database Error!")
    elif not found_product:
        print("Product not found!")
    else:
        for product in found_product:
            print(f"ID: {product[0]}")
            print(f"Product: {product[1]}")
            print(f"Price: {product[2]:.2f}€")
            print(f"Stock: {product[3]}")

#function για την ενημερωση προιοντων
def update_product():
    try:
        product_id = int(input("Give product id: "))
        if product_id <= 0:
            print("Invalid product ID!")
            return
        
        product, found = get_product_by_id(product_id)

        if not found:
            print("Database Error!")
        elif product is None:
            print ("Product not found!")
        else:
            print(f"ID: {product[0]}")
            print(f"Product: {product[1]}")
            print(f"Price: {product[2]:.2f}€")
            print(f"Stock: {product[3]}")
                
            try:
                price = float(input("Give new price: "))
                if not math.isfinite(price) or price < 0:
                    print ("Invalid price!")
                    return
            except ValueError:
                print ("Please enter a valid price!")
                return
                
            try:
                stock = int(input("Give new stock: "))
                if stock > 9223372036854775807 or stock < 0:
                    print ("Invalid stock!")
                    return
            except ValueError:
                print ("Please enter valid stock!")
                return
                                
            result, error = db_update_product(product_id, price, stock)
            if not error:
                print("Database Error!")
            elif result:
                print ("Product updated successfully!")
            else:
                print ("Failed to update product!")
            
    except ValueError:
        print ("Please enter a valid product ID!")

#function για την διαγραφη προιοντων
def delete_product():
    try:
        product_id = int(input("Give product id: "))

        if product_id <= 0:
            print("Invalid product ID!")
            return
        
        product, found = get_product_by_id(product_id)

        if not found:
            print("Database Error!")

        elif product is None:
            print ("Product not found!") 
        else:
            result, error = db_delete_product(product_id)
            if not error:
                print("Database Error!")
            elif result:
                print("Product deleted successfully!")
            else:
                print("Failed to delete product!")
            
    except ValueError:
        print ("Please enter a valid product ID!")

#function για report αν εχω χαμηλο stock
def low_stock_report():
    print ("========== LOW STOCK REPORT ==========")

    products, found = get_low_stock_products()

    if not found:
        print("Database Error!")
    elif not products:
        print ("No products with low stock!")
    else:
        for product in products:
            print(f"ID: {product[0]}")
            print(f"Product: {product[1]}")
            print(f"Price: {product[2]:.2f}€")
            print(f"Stock: {product[3]}")

#function για το main menu
def main_menu():
    while True:
        print ("========== MINI ERP ==========")
        print ("1. View Products")
        print ("2. Add Product")
        print ("3. Search Product")
        print ("4. Update Product")
        print ("5. Delete Product")
        print ("6. Low Stock Report")
        print ("0. Exit")

        try:
            choice = int(input("Choose an option: "))
        
            if choice == 1:
                view_products()
            elif choice == 2:
                add_product()
            elif choice == 3:
                search_product()
            elif choice == 4:
                update_product()
            elif choice == 5:
                delete_product()
            elif choice == 6:
                low_stock_report()
            elif choice == 0:
                print ("Goodbye!")
                break
            else:
                print ("Invalid option!")

        except ValueError:
            print("Please enter a valid number!")
            continue

if __name__ == "__main__":
    initialized = initialize_database()

    if initialized:
        main_menu()
    else:
        print("Failed to initialize database. Application cannot start.")

