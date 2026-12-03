import tkinter as tk
from tkinter import ttk, messagebox
import math
from database import (
    initialize_database,
    add_product as db_add_product,
    get_products as db_get_products,
    search_product as db_search_product,
    update_product as db_update_product,
    delete_product as db_delete_product,
    get_low_stock_products as db_get_low_stock_products
)
selected_product_id = None
MAX_SQLITE_INTEGER = 9223372036854775807

#Δημιουργω συναρτηση για search products
def search_products():
    search_name = search_entry.get().strip()

    #Ελεγχος για κενο entry
    if not search_name:
        messagebox.showwarning(
            "Warning!",
            "Please enter a product name to search."
        )
        return

    products, success = db_search_product(search_name)
    #Error στην αναζητηση
    if not success:
        messagebox.showerror(
            "Database Error!",
            "Could not search products."
        )
        return

    populate_table(products)

    #ελεγχος αν δεν βρεθηκε προιον
    if not products:
        messagebox.showinfo(
            "Search Results",
            "No products found."
        )

#Συναρτηση για την εμφανιση ολων των προιοντων
def show_all_products():
    search_entry.delete(0, tk.END)
    refresh_table()

#Δημιουργω συναρτηση για show low stock
def show_low_stock_products():
    products, success = db_get_low_stock_products()

    if not success:
        messagebox.showerror(
            "Database Error!",
            "Could not load low stock products."
        )
        return

    populate_table(products)

    if not products:
        messagebox.showinfo(
            "Low Stock",
            "There are no low stock products."
        )

#Δημιουργω συναρτηση για μετατροπη Price και Stock
def validate_product_data(price, stock):
    try:
        price = float(price)
        stock = int(stock)

    except ValueError:
        messagebox.showwarning(
            "Warning!",
            "Please enter valid numbers."
        )
        return None

    if not math.isfinite(price) or price < 0:
        messagebox.showwarning("Warning!", "Invalid price.")
        return None

    if stock < 0 or stock > MAX_SQLITE_INTEGER:
        messagebox.showwarning("Warning!", "Invalid stock.")
        return None

    return price, stock

#Δημιουργω συναρτηση για την add product
def add_product():
    name = product_name_entry.get().strip()
    price = price_entry.get().strip()
    stock = stock_entry.get().strip()

    if not name or not price or not stock:
        messagebox.showwarning("Warning!", "Please fill in all fields.")
        return

    validated_data = validate_product_data(price, stock)

    if validated_data is None:
        return

    price, stock = validated_data

    success = db_add_product(name, price, stock)

    if not success:
        messagebox.showerror("Database Error!", "Could not add product.")
        return

    messagebox.showinfo("Success!", "Product added successfully.")

    product_name_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    stock_entry.delete(0, tk.END)

    refresh_table()

#Συναρτηση για select product
def get_selected_product(event=None):
    global selected_product_id

    selected_item = table.selection()

    if not selected_item:
        clear_update_form()
        return

    selected_item = selected_item[0]
    product = table.item(selected_item)
    product_values = product["values"]

    selected_product_id = product_values[0]
    product_name = product_values[1]
    product_price = product_values[2]
    product_stock = product_values[3]

    #Γεμιζω read-only fields
    product_id_entry.config(state="normal")
    product_id_entry.delete(0, tk.END)
    product_id_entry.insert(0, selected_product_id)
    product_id_entry.config(state="readonly")

    product_name_update_entry.config(state="normal")
    product_name_update_entry.delete(0, tk.END)
    product_name_update_entry.insert(0, product_name)
    product_name_update_entry.config(state="readonly")

    #Γεμιζω editable fields
    new_price_entry.delete(0, tk.END)
    new_price_entry.insert(0, product_price)

    new_stock_entry.delete(0, tk.END)
    new_stock_entry.insert(0, product_stock)

#Δημιουργω συναρτηση για clear update forms
def clear_update_form():
    global selected_product_id

    selected_product_id = None

    #Καθαριζω ID
    product_id_entry.config(state="normal")
    product_id_entry.delete(0, tk.END)
    product_id_entry.config(state="readonly")

    #Καθαριζω product name
    product_name_update_entry.config(state="normal")
    product_name_update_entry.delete(0, tk.END)
    product_name_update_entry.config(state="readonly")

    #Καθαριζω editable fields
    new_price_entry.delete(0, tk.END)
    new_stock_entry.delete(0, tk.END)

#Δημιουργω συναρτηση για clear table
def clear_table():
    clear_update_form()
    #Καθαριζω existing table rows
    for item in table.get_children():
        table.delete(item)

#αποθηκευω sort directions
sort_directions = {
    0: False,
    1: False,
    2: False,
    3: False
}

#αποθηκευω ονοματα στηλων
column_names = {
    0: "ID",
    1: "Name",
    2: "Price",
    3: "Stock"
}

# Αποθηκεύω τα ονόματα των Treeview columns
column_ids = {
    0: "id",
    1: "name",
    2: "price",
    3: "stock"
}

last_sorted_column = None
current_sort_reverse = None

#εκτελεση ταξινομησης πινακα
def apply_sort(column, reverse):
    items = table.get_children()

    column_types = {
        0: int,
        1: str,
        2: float,
        3: int
    }

    data = []

    for item in items:
        values = table.item(item)["values"]

        if column == 1:
            sort_value = str(values[column]).casefold()
        else:
            sort_value = column_types[column](values[column])

        data.append((sort_value, item))

    data.sort(key=lambda row: row[0], reverse=reverse)

    for index, (_, item) in enumerate(data):
        table.move(item, "", index)

# Ενημερώνω τα χρώματα των γραμμών
def apply_row_colors():
    items = table.get_children()

    for index, item in enumerate(items):
        if index % 2 == 0:
            table.item(item, tags=("evenrow",))
        else:
            table.item(item, tags=("oddrow",))

#Δημιουργω συναρτηση για τελευταια ταξινομηση πινακα
def populate_table(products):
    clear_table()

    for product in products:
        table.insert("", tk.END, values=product)

    #Διατηρω την τελευταια ταξινομηση
    if last_sorted_column is not None:
        apply_sort(last_sorted_column, current_sort_reverse)

    apply_row_colors()

# Δημιουργώ συνάρτηση για sort table
def sort_table(column):
    global last_sorted_column, current_sort_reverse

    reverse = sort_directions[column]

    # Εκτελώ την ταξινόμηση
    apply_sort(column, reverse)
    apply_row_colors()

    # Αφαιρώ το βελάκι από την προηγούμενη στήλη
    if last_sorted_column is not None:
        previous_column = column_ids[last_sorted_column]
        table.heading(
            previous_column,
            text=column_names[last_sorted_column]
        )

    # Ενημερώνω το βελάκι της τρέχουσας στήλης
    arrow = "▼" if reverse else "▲"

    table.heading(
        column_ids[column],
        text=f"{column_names[column]} {arrow}"
    )

    last_sorted_column = column
    current_sort_reverse = reverse

    # Αλλάζω την κατεύθυνση για το επόμενο κλικ
    sort_directions[column] = not reverse

#Δημιουργω συναρτηση για Update Product
def update_product():

    #Ελεγχος για επιλογη αντικειμενου
    if selected_product_id is None:
        messagebox.showwarning(
            "Warning!",
            "Please select a product first."
        )
        return

    new_price = new_price_entry.get().strip()
    new_stock = new_stock_entry.get().strip()

    #Ελεγχος για αδειο field
    if not new_price or not new_stock:
        messagebox.showwarning(
            "Warning!",
            "Please fill in both fields."
        )
        return

    validated_data = validate_product_data(new_price, new_stock)
    
    if validated_data is None:
        return
    
    new_price, new_stock = validated_data

    updated, success = db_update_product(
        selected_product_id,
        new_price,
        new_stock
    )

    #Ελεγχος αποτυχιας λειτουργιας
    if not success:
        messagebox.showerror(
            "Database Error!",
            "Could not update product."
        )
        return
    #Ελεγχος μη ευρεσης προιοντος
    if not updated:
        messagebox.showwarning(
            "Warning!",
            "Product was not found."
        )
        return
    #Μηνυμα επιτυχιας
    messagebox.showinfo(
        "Success!",
        "Product updated successfully."
    )

    refresh_table()

#Δημιουρω συναρτηση για Delete product
def delete_product():

    #Ελεγχος επιλογης
    if selected_product_id is None:
        messagebox.showwarning(
            "Warning!",
            "Please select a product first!"
        )
        return

    #Ζηταω επιβεβαιωση
    confirm = messagebox.askyesno(
        "Confirm Deletion",
        "Are you sure you want to delete this product?"
    )

    if not confirm:
        return

    #Διαγραφη προιοντος
    deleted, success = db_delete_product(selected_product_id)

    if not success:
        messagebox.showerror(
            "Database Error!",
            "Could not delete product."
        )
        return

    if not deleted:
        messagebox.showwarning(
            "Warning!",
            "Product was not found."
        )
        return

    messagebox.showinfo(
        "Success!",
        "Product deleted successfully!"
    )

    #κανω Refresh
    refresh_table()

#Δημιουργια παραθυρου
root = tk.Tk()

#Ρυθμισεις παραθυρου
root.title("Mini ERP - Inventory Management")
root.geometry("1100x850")
root.minsize(900, 700)
root.configure(bg='#F4F6FA')

#Δημιουργια Visual theme
style = ttk.Style(root)
style.theme_use("clam")

#Treeview rows
style.configure(
    "Treeview",
    background="#FFFFFF",
    foreground="#263445",
    fieldbackground="#FFFFFF",
    rowheight=34,
    font=("Segoe UI", 10)
)

#Treeview headings
style.configure(
    "Treeview.Heading",
    background="#E8EEF5",
    foreground="#263445",
    font=("Segoe UI", 10, "bold"),
    padding=(10, 8),
    relief="flat"
)

#Γενικη εμφανιση frame
style.configure(
    "TFrame",
    background="#F4F6FA"
)

#Γενικη εμφανιση label
style.configure(
    "TLabel",
    background="#F4F6FA",
    foreground="#263445",
    font=("Segoe UI", 10)
)

#Κεντρικος Τιτλος
style.configure(
    "HeaderTitle.TLabel",
    background="#F4F6FA",
    foreground="#172B4D",
    font=("Segoe UI", 25, "bold")
)

# Υπότιτλος
style.configure(
    "HeaderSubtitle.TLabel",
    background="#F4F6FA",
    foreground="#64748B",
    font=("Segoe UI", 11)
)

#επιλογη γραμμης
style.map(
    "Treeview",
    background=[("selected", "#2563EB")],
    foreground=[("selected", "#FFFFFF")]
)

#Hover στις επικεφαλιδες
style.map(
    "Treeview.Heading",
    background=[("active", "#D5E1EF")]
)

# Εμφάνιση των LabelFrames
style.configure(
    "TLabelframe",
    background="#F4F6FA",
    bordercolor="#D9E1EC",
    relief="solid"
)

style.configure(
    "TLabelframe.Label",
    background="#F4F6FA",
    foreground="#172B4D",
    font=("Segoe UI", 10, "bold")
)

# Εμφάνιση των Entry fields
style.configure(
    "TEntry",
    padding=(8, 6),
    font=("Segoe UI", 10),
    fieldbackground="#FFFFFF",
    foreground="#263445"
)

# Γενική εμφάνιση κουμπιών
style.configure(
    "TButton",
    font=("Segoe UI", 9, "bold"),
    padding=(12, 7),
    background="#E8EEF5",
    foreground="#263445"
)

style.map(
    "TButton",
    background=[("active", "#D5E1EF")]
)

# Μπλε κουμπιά για βασικές ενέργειες
style.configure(
    "Primary.TButton",
    background="#2563EB",
    foreground="#FFFFFF",
    font=("Segoe UI", 9, "bold"),
    padding=(12, 7)
)

style.map(
    "Primary.TButton",
    background=[
        ("active", "#1D4ED8"),
        ("pressed", "#1E40AF")
    ],
    foreground=[
        ("active", "#FFFFFF"),
        ("pressed", "#FFFFFF")
    ]
)

# Κόκκινο κουμπί για διαγραφή
style.configure(
    "Danger.TButton",
    background="#DC4545",
    foreground="#FFFFFF",
    font=("Segoe UI", 9, "bold"),
    padding=(12, 7)
)

style.map(
    "Danger.TButton",
    background=[
        ("active", "#B91C1C"),
        ("pressed", "#991B1B")
    ],
    foreground=[
        ("active", "#FFFFFF"),
        ("pressed", "#FFFFFF")
    ]
)

#Δημιουργία του header
header_frame = ttk.Frame(root)
header_frame.pack(fill="x", padx=20, pady=15)

title_label = ttk.Label(
    header_frame,
    text="Mini ERP",
    style="HeaderTitle.TLabel"
)

title2_label = ttk.Label(
    header_frame,
    text="Inventory Management System",
    style="HeaderSubtitle.TLabel"
)

title_label.pack()
title2_label.pack()

#Δημιουργια του frame για τον πινακα
table_frame = ttk.Frame(root)

table_frame.pack(fill="both", expand=True, padx=20, pady=5)

table = ttk.Treeview(
    table_frame,
    columns=("id", "name", "price", "stock"),
    show="headings",
    selectmode="browse",
    height=6
)
# Εναλλασσόμενα χρώματα γραμμών
table.tag_configure("evenrow", background="#FFFFFF")
table.tag_configure("oddrow", background="#F1F5F9")

table.heading("id", text="ID", command=lambda: sort_table(0))
table.heading("name", text="Name", command=lambda: sort_table(1))
table.heading("price", text="Price", command=lambda: sort_table(2))
table.heading("stock", text="Stock", command=lambda: sort_table(3))

table.column("id", width=70, minwidth=60, anchor="center", stretch=False)
table.column("name", width=400, minwidth=200, anchor="w")
table.column("price", width=150, minwidth=100, anchor="center")
table.column("stock", width=120, minwidth=80, anchor="center")

# Δημιουργία κάθετης μπάρας κύλισης
table_scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=table.yview
)

table.configure(yscrollcommand=table_scrollbar.set)

table.pack(side="left", fill="both", expand=True)
table_scrollbar.pack(side="right", fill="y")

table.bind("<<TreeviewSelect>>", get_selected_product)

# Φόρμα για Add Product
add_frame = ttk.LabelFrame(
    root,
    text="Add New Product",
    padding=10
)
add_frame.pack(fill="x", padx=20, pady=7)

ttk.Label(add_frame, text="Product Name").grid(
    row=0, column=0, padx=5
)
ttk.Label(add_frame, text="Price").grid(
    row=0, column=1, padx=5
)
ttk.Label(add_frame, text="Stock").grid(
    row=0, column=2, padx=5
)

product_name_entry = ttk.Entry(add_frame, width=25)
price_entry = ttk.Entry(add_frame, width=15)
stock_entry = ttk.Entry(add_frame, width=15)

product_name_entry.grid(row=1, column=0, padx=5, pady=5)
price_entry.grid(row=1, column=1, padx=5, pady=5)
stock_entry.grid(row=1, column=2, padx=5, pady=5)

add_button = ttk.Button(
    add_frame,
    text="Add Product",
    command=add_product,
    style="Primary.TButton"
)
add_button.grid(row=1, column=3, padx=10)

# Φόρμα για Search Product
search_frame = ttk.LabelFrame(
    root,
    text="Search Products",
    padding=10
)
search_frame.pack(fill="x", padx=20, pady=7)

search_entry = ttk.Entry(search_frame, width=35)
search_entry.pack(side="left", padx=5)

# Κουμπιά
search_button = ttk.Button(
    search_frame,
    text="Search",
    command=search_products
)
search_button.pack(side="left", padx=5)

show_all_button = ttk.Button(
    search_frame,
    text="Show All",
    command=show_all_products
)
show_all_button.pack(side="left", padx=5)

low_stock_button = ttk.Button(
    search_frame,
    text="Low Stock",
    command=show_low_stock_products
)
low_stock_button.pack(side="left", padx=5)

# Φόρμα για Update Product
update_frame = ttk.LabelFrame(
    root,
    text="Update Product",
    padding=10
)
update_frame.pack(fill="x", padx=20, pady=7)

ttk.Label(update_frame, text="Product ID").grid(
    row=0, column=0, padx=5
)
ttk.Label(update_frame, text="Product Name").grid(
    row=0, column=1, padx=5
)
ttk.Label(update_frame, text="New Price").grid(
    row=0, column=2, padx=5
)
ttk.Label(update_frame, text="New Stock").grid(
    row=0, column=3, padx=5
)

product_id_entry = ttk.Entry(
    update_frame, width=10, state="readonly"
)
product_name_update_entry = ttk.Entry(
    update_frame, width=25, state="readonly"
)
new_price_entry = ttk.Entry(update_frame, width=15)
new_stock_entry = ttk.Entry(update_frame, width=15)

product_id_entry.grid(row=1, column=0, padx=5, pady=5)
product_name_update_entry.grid(row=1, column=1, padx=5, pady=5)
new_price_entry.grid(row=1, column=2, padx=5, pady=5)
new_stock_entry.grid(row=1, column=3, padx=5, pady=5)

# Κουμπιά Update και Delete
update_buttons_frame = ttk.Frame(update_frame)
update_buttons_frame.grid(
    row=1,
    column=4,
    padx=(15, 5),
    pady=5,
    sticky="w"
)

update_button = ttk.Button(
    update_buttons_frame,
    text="Update Product",
    command=update_product,
    style="Primary.TButton"
)

delete_button = ttk.Button(
    update_buttons_frame,
    text="Delete Product",
    command=delete_product,
    style="Danger.TButton"
)

update_button.pack(side="left", padx=(0, 8))
delete_button.pack(side="left")

#Δημιουργω συναρτηση για το refresh table
def refresh_table():
    
    #Παιρνω τα προιοντα απο την βαση
    products, success = db_get_products()

    if not success:
        messagebox.showerror("Database Error!", "Could not load products.")
        return
    
    populate_table(products)

initialized = initialize_database()

if not initialized:
    messagebox.showerror(
        "Database Error!",
        "Could not initialize the database."
    )
    root.destroy()

if initialized:
    show_all_products()
    root.mainloop()