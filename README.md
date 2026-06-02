# 🛒 Product Management System

A clean, menu-driven **command-line application** built with **core Python only** (no external libraries).  
Designed to be beginner-friendly, interview-ready, and modular.

---

## 📋 Description

The Product Management System lets you manage a simple product inventory from the terminal.  
Products are stored as a **list of dictionaries** in memory, and the program runs in a continuous **while loop** presenting a numbered menu on every iteration.

---

## ✨ Features

| # | Feature | Details |
|---|---------|---------|
| 1 | **Add Product** | Enter name, quantity, and price; duplicates are blocked |
| 2 | **View All Products** | Formatted table with ID, name, qty, price, and line value |
| 3 | **Total Quantity** | Sum of all units across every product |
| 4 | **Total Inventory Value** | Sum of (quantity × price) for all products |
| 5 | **Search Product** | Case-insensitive partial-name search |
| 6 | **Update Product** | Edit name / quantity / price; press Enter to skip a field |
| 7 | **Delete Product** | Remove a product after confirmation prompt |
| — | **Input Validation** | `try-except` guards every numeric input |
| — | **Duplicate Prevention** | Name check before adding or renaming |
| — | **Sample Data** | 5 pre-loaded products so you can test right away |

---

## 🗂️ Project Structure

```
product-management-system/
├── product_management_system.py   # Main application (all logic here)
└── README.md                      # This file
```

---

## ▶️ How to Run

**Requirements:** Python 3.6 or higher — no pip installs needed.

```bash
# Clone or download the project, then:
python product_management_system.py
```

---

## 🧩 Code Structure

| Function | Purpose |
|----------|---------|
| `main()` | Entry point; runs the menu loop |
| `show_menu()` | Prints numbered menu options |
| `add_product()` | Collects input and appends a new product dict |
| `view_products()` | Renders all products in an aligned table |
| `total_quantity()` | Sums quantities using a generator expression |
| `total_inventory_value()` | Sums quantity × price for all products |
| `search_product()` | Filters products by keyword (partial match) |
| `update_product()` | Edits fields of an existing product |
| `delete_product()` | Removes a product after confirmation |
| `_find_product_by_name()` | Internal helper; returns a product dict or `None` |
| `print_header()` | Prints a styled section title |
| `pause()` | Waits for Enter before returning to the menu |

---

## 💡 Concepts Demonstrated (Interview Checklist)

- ✅ List of dictionaries as an in-memory data store  
- ✅ `while` loop for the main application lifecycle  
- ✅ Modular design — one function per responsibility  
- ✅ `try-except` for robust numeric input handling  
- ✅ Dictionary `.get()` to avoid `KeyError`  
- ✅ Generator expressions for efficient aggregation  
- ✅ Case-insensitive string comparison with `.lower()`  
- ✅ Global state managed cleanly with `global` keyword  
- ✅ Meaningful variable names and docstrings throughout  

---

## 📸 Sample Output

```
══════════════════════════════════════════════════════════════
       PRODUCT MANAGEMENT SYSTEM
══════════════════════════════════════════════════════════════
  1. Add Product
  2. View All Products
  3. Total Quantity
  4. Total Inventory Value
  5. Search Product
  6. Update Product
  7. Delete Product
  0. Exit
──────────────────────────────────────────────────────────────
  Enter your choice: 2

══════════════════════════════════════════════════════════════
  ALL PRODUCTS
══════════════════════════════════════════════════════════════
  ID    Name                    Qty    Price (₹)      Value (₹)
──────────────────────────────────────────────────────────────
  1     Laptop                   10     55,000.00      550,000.00
  2     Mouse                    50        850.00       42,500.00
  3     Keyboard                 30      1,200.00       36,000.00
  4     Monitor                  15     12,500.00      187,500.00
  5     USB Hub                  25        650.00       16,250.00
──────────────────────────────────────────────────────────────
  Total products listed: 5
```

---

## 👨‍💻 Author

Built as a beginner Python project for learning and interview preparation.  
Feel free to extend it with file persistence (`json` module) or a GUI!
