# ============================================================
#  Product Management System
#  A menu-driven CLI app using core Python (no external libs)
# ============================================================

# ---------------------
# Sample Data for Testing
# ---------------------
products = [
    {"id": 1, "name": "Laptop",     "quantity": 10, "price": 55000.00},
    {"id": 2, "name": "Mouse",      "quantity": 50, "price":   850.00},
    {"id": 3, "name": "Keyboard",   "quantity": 30, "price":  1200.00},
    {"id": 4, "name": "Monitor",    "quantity": 15, "price": 12500.00},
    {"id": 5, "name": "USB Hub",    "quantity": 25, "price":   650.00},
]

# Auto-incrementing ID counter (starts after sample data)
next_id = 6


# ---------------------
# Helper Utilities
# ---------------------

def print_separator(char="─", width=62):
    """Print a horizontal separator line."""
    print(char * width)


def print_header(title):
    """Print a styled section header."""
    print_separator("═")
    print(f"  {title}")
    print_separator("═")


def pause():
    """Pause execution until the user presses Enter."""
    input("\n  Press Enter to return to menu...")


# ---------------------
# Core Feature 1: Add Product
# ---------------------

def add_product():
    """
    Prompt the user for product details and add a new product.
    Prevents duplicate names (case-insensitive).
    Validates quantity (int) and price (float) using try-except.
    """
    global next_id
    print_header("ADD NEW PRODUCT")

    # --- Name ---
    name = input("  Enter product name : ").strip()
    if not name:
        print("  ⚠  Product name cannot be empty.")
        pause()
        return

    # Duplicate check (case-insensitive)
    if _find_product_by_name(name) is not None:
        print(f"  ⚠  '{name}' already exists. Use Update to modify it.")
        pause()
        return

    # --- Quantity ---
    try:
        quantity = int(input("  Enter quantity      : "))
        if quantity < 0:
            raise ValueError("Quantity must be non-negative.")
    except ValueError as e:
        print(f"  ✗  Invalid quantity — {e}")
        pause()
        return

    # --- Price ---
    try:
        price = float(input("  Enter price (₹)     : "))
        if price < 0:
            raise ValueError("Price must be non-negative.")
    except ValueError as e:
        print(f"  ✗  Invalid price — {e}")
        pause()
        return

    # Build and store the new product
    new_product = {"id": next_id, "name": name, "quantity": quantity, "price": price}
    products.append(new_product)
    next_id += 1

    print(f"\n  ✔  '{name}' added successfully! (ID: {new_product['id']})")
    pause()


# ---------------------
# Core Feature 2: View All Products
# ---------------------

def view_products():
    """
    Display all products in a neatly formatted table.
    Shows a friendly message when the list is empty.
    """
    print_header("ALL PRODUCTS")

    if not products:
        print("  No products found. Add some products first!")
        pause()
        return

    # Table header
    print(f"  {'ID':<5} {'Name':<20} {'Qty':>6} {'Price (₹)':>12} {'Value (₹)':>14}")
    print_separator()

    for p in products:
        value = p["quantity"] * p["price"]
        print(f"  {p['id']:<5} {p['name']:<20} {p['quantity']:>6} {p['price']:>12,.2f} {value:>14,.2f}")

    print_separator()
    print(f"  Total products listed: {len(products)}")
    pause()


# ---------------------
# Core Feature 3: Total Quantity
# ---------------------

def total_quantity():
    """Calculate and display the sum of quantities across all products."""
    print_header("TOTAL QUANTITY")

    if not products:
        print("  No products available.")
        pause()
        return

    total = sum(p.get("quantity", 0) for p in products)
    print(f"  Total units in inventory : {total:,}")
    pause()


# ---------------------
# Core Feature 4: Total Inventory Value
# ---------------------

def total_inventory_value():
    """Calculate and display the total monetary value of the inventory."""
    print_header("TOTAL INVENTORY VALUE")

    if not products:
        print("  No products available.")
        pause()
        return

    total_value = sum(p.get("quantity", 0) * p.get("price", 0.0) for p in products)
    print(f"  Total inventory value : ₹{total_value:,.2f}")
    pause()


# ---------------------
# Core Feature 5: Search Product by Name
# ---------------------

def search_product():
    """
    Search for a product by name (case-insensitive, partial match supported).
    Displays all matching results in a table.
    """
    print_header("SEARCH PRODUCT")

    keyword = input("  Enter product name to search: ").strip().lower()
    if not keyword:
        print("  ⚠  Search keyword cannot be empty.")
        pause()
        return

    matches = [p for p in products if keyword in p["name"].lower()]

    if not matches:
        print(f"  ✗  No product found matching '{keyword}'.")
    else:
        print(f"\n  Found {len(matches)} result(s):\n")
        print(f"  {'ID':<5} {'Name':<20} {'Qty':>6} {'Price (₹)':>12}")
        print_separator()
        for p in matches:
            print(f"  {p['id']:<5} {p['name']:<20} {p['quantity']:>6} {p['price']:>12,.2f}")
        print_separator()

    pause()


# ---------------------
# Advanced Feature 6: Update Product
# ---------------------

def update_product():
    """
    Update the name, quantity, or price of an existing product.
    User selects which field(s) to change; blank input keeps current value.
    """
    print_header("UPDATE PRODUCT")

    name = input("  Enter the product name to update: ").strip()
    product = _find_product_by_name(name)

    if product is None:
        print(f"  ✗  Product '{name}' not found.")
        pause()
        return

    print(f"\n  Current details → Name: {product['name']} | Qty: {product['quantity']} | Price: ₹{product['price']:.2f}")
    print("  (Press Enter to keep the current value)\n")

    # --- New Name ---
    new_name = input("  New name      : ").strip()
    if new_name:
        # Ensure no duplicate (ignoring the product being edited)
        duplicate = _find_product_by_name(new_name)
        if duplicate and duplicate["id"] != product["id"]:
            print(f"  ⚠  Another product named '{new_name}' already exists.")
            pause()
            return
        product["name"] = new_name

    # --- New Quantity ---
    new_qty_str = input("  New quantity  : ").strip()
    if new_qty_str:
        try:
            new_qty = int(new_qty_str)
            if new_qty < 0:
                raise ValueError("Quantity must be non-negative.")
            product["quantity"] = new_qty
        except ValueError as e:
            print(f"  ✗  Invalid quantity — {e}")
            pause()
            return

    # --- New Price ---
    new_price_str = input("  New price (₹) : ").strip()
    if new_price_str:
        try:
            new_price = float(new_price_str)
            if new_price < 0:
                raise ValueError("Price must be non-negative.")
            product["price"] = new_price
        except ValueError as e:
            print(f"  ✗  Invalid price — {e}")
            pause()
            return

    print(f"\n  ✔  Product updated successfully!")
    pause()


# ---------------------
# Advanced Feature 7: Delete Product
# ---------------------

def delete_product():
    """
    Remove a product from the list after user confirmation.
    Handles the case where the product does not exist.
    """
    print_header("DELETE PRODUCT")

    name = input("  Enter the product name to delete: ").strip()
    product = _find_product_by_name(name)

    if product is None:
        print(f"  ✗  Product '{name}' not found.")
        pause()
        return

    confirm = input(f"  Are you sure you want to delete '{product['name']}'? (yes/no): ").strip().lower()
    if confirm == "yes":
        products.remove(product)
        print(f"  ✔  '{product['name']}' deleted successfully.")
    else:
        print("  ℹ  Deletion cancelled.")

    pause()


# ---------------------
# Internal Helper: Find Product by Name
# ---------------------

def _find_product_by_name(name):
    """
    Return the first product dict whose name matches (case-insensitive),
    or None if not found. Used internally by other functions.
    """
    target = name.strip().lower()
    for p in products:
        if p.get("name", "").lower() == target:
            return p
    return None


# ---------------------
# Menu Display
# ---------------------

def show_menu():
    """Print the main menu options."""
    print_separator("═")
    print("       PRODUCT MANAGEMENT SYSTEM")
    print_separator("═")
    print("  1. Add Product")
    print("  2. View All Products")
    print("  3. Total Quantity")
    print("  4. Total Inventory Value")
    print("  5. Search Product")
    print("  6. Update Product")
    print("  7. Delete Product")
    print("  0. Exit")
    print_separator()


# ---------------------
# Main Program Loop
# ---------------------

def main():
    """
    Entry point. Runs the menu-driven loop until the user chooses to exit.
    Invalid menu choices are caught and handled gracefully.
    """
    menu_actions = {
        "1": add_product,
        "2": view_products,
        "3": total_quantity,
        "4": total_inventory_value,
        "5": search_product,
        "6": update_product,
        "7": delete_product,
    }

    while True:
        show_menu()
        choice = input("  Enter your choice: ").strip()

        if choice == "0":
            print("\n  Thank you for using Product Management System. Goodbye!\n")
            break
        elif choice in menu_actions:
            menu_actions[choice]()   # Call the matching function
        else:
            print("  ⚠  Invalid choice. Please enter a number from 0 to 7.")
            pause()


# ---------------------
# Run the Program
# ---------------------

if __name__ == "__main__":
    main()
