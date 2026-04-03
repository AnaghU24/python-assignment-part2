# -------------------------------
# GIVEN DATA
# -------------------------------

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}
# -------------------------------
# TASK 1: EXPLORE MENU
# -------------------------------

print("\n===== MENU =====")

# Get unique categories from menu
categories = set(item["category"] for item in menu.values())

# Loop through each category
for category in categories:
    print(f"\n===== {category} =====")

    # Loop through menu items and filter by category
    for item, details in menu.items():
        if details["category"] == category:
            # Check availability
            if details["available"]:
                status = "Available"
            else:
                status = "Unavailable"

            # Print formatted item
            print(f"{item:<15} Rs.{details['price']:.2f}   [{status}]")


# -------------------------------
# MENU STATISTICS
# -------------------------------

# Total number of items
total_items = len(menu)

# Total available items
available_items = 0
for item in menu.values():
    if item["available"]:
        available_items += 1

# Most expensive item
most_expensive_item = None
highest_price = 0

for name, details in menu.items():
    if details["price"] > highest_price:
        highest_price = details["price"]
        most_expensive_item = name

# Items under Rs.150
cheap_items = []
for name, details in menu.items():
    if details["price"] < 150:
        cheap_items.append((name, details["price"]))


# -------------------------------
# PRINT RESULTS
# -------------------------------

print("\nTotal number of items:", total_items)
print("Total available items:", available_items)

print("Most expensive item:", most_expensive_item, "-", highest_price)

print("\nItems under Rs.150:")
for name, price in cheap_items:
    print(name, "-", price)

# -------------------------------
# TASK 2: CART OPERATIONS
# -------------------------------

cart = []

# Function to add item to cart
def add_to_cart(item_name, quantity):
    # Check if item exists in menu
    if item_name not in menu:
        print(f"{item_name} not found in menu.")
        return

    # Check availability
    if not menu[item_name]["available"]:
        print(f"{item_name} is currently unavailable.")
        return

    # Check if already in cart
    for item in cart:
        if item["item"] == item_name:
            item["quantity"] += quantity
            print(f"Updated {item_name} quantity to {item['quantity']}")
            return

    # Add new item
    cart.append({
        "item": item_name,
        "quantity": quantity,
        "price": menu[item_name]["price"]
    })
    print(f"Added {item_name} x{quantity} to cart")


# Function to remove item
def remove_from_cart(item_name):
    for item in cart:
        if item["item"] == item_name:
            cart.remove(item)
            print(f"Removed {item_name} from cart")
            return
    print(f"{item_name} not found in cart")


# -------------------------------
# SIMULATION STEPS
# -------------------------------

print("\n--- CART OPERATIONS ---")

add_to_cart("Paneer Tikka", 2)
print(cart)

add_to_cart("Gulab Jamun", 1)
print(cart)

add_to_cart("Paneer Tikka", 1)  # should update
print(cart)

add_to_cart("Mystery Burger", 1)  # does not exist
print(cart)

add_to_cart("Chicken Wings", 1)  # unavailable
print(cart)

remove_from_cart("Gulab Jamun")
print(cart)


# -------------------------------
# ORDER SUMMARY
# -------------------------------

print("\n========== Order Summary ==========")

subtotal = 0

for item in cart:
    total_price = item["quantity"] * item["price"]
    subtotal += total_price
    print(f"{item['item']:<15} x{item['quantity']}    Rs.{total_price:.2f}")

print("------------------------------------")

gst = subtotal * 0.05
total = subtotal + gst

print(f"Subtotal:            Rs.{subtotal:.2f}")
print(f"GST (5%):            Rs.{gst:.2f}")
print(f"Total Payable:       Rs.{total:.2f}")
print("====================================")

# -------------------------------
# TASK 3: INVENTORY TRACKER
# -------------------------------

import copy

# Step 1: Create deep copy of inventory
inventory_backup = copy.deepcopy(inventory)

print("\n--- BEFORE MODIFICATION ---")
print("Original stock:", inventory["Paneer Tikka"]["stock"])
print("Backup stock:", inventory_backup["Paneer Tikka"]["stock"])

# Step 2: Modify original inventory to prove deep copy
inventory["Paneer Tikka"]["stock"] = 5

print("\n--- AFTER MODIFICATION ---")
print("Original stock:", inventory["Paneer Tikka"]["stock"])
print("Backup stock:", inventory_backup["Paneer Tikka"]["stock"])

# Restore original value
inventory["Paneer Tikka"]["stock"] = inventory_backup["Paneer Tikka"]["stock"]

# -------------------------------
# ORDER FULFILMENT
# -------------------------------

print("\n--- ORDER FULFILMENT ---")

for item in cart:
    name = item["item"]
    qty_needed = item["quantity"]

    stock_available = inventory[name]["stock"]

    if stock_available >= qty_needed:
        inventory[name]["stock"] -= qty_needed
    else:
        print(f"Warning: Only {stock_available} units available for {name}")
        inventory[name]["stock"] = 0

# -------------------------------
# REORDER ALERT
# -------------------------------

print("\n--- REORDER ALERTS ---")

# Manually set a low stock to demonstrate alert condition
inventory["Rasgulla"]["stock"] = 3

for name, details in inventory.items():
    if details["stock"] <= details["reorder_level"]:
        print(f"Reorder Alert: {name} — Only {details['stock']} unit(s) left (reorder level: {details['reorder_level']})")

# -------------------------------
# FINAL CHECK
# -------------------------------

print("\n--- FINAL INVENTORY CHECK ---")

print("Current Inventory:", inventory)
print("\nBackup Inventory:", inventory_backup)

# -------------------------------
# TASK 4: SALES LOG ANALYSIS
# -------------------------------

print("\n--- DAILY REVENUE ---")

daily_revenue = {}

# Calculate total revenue per day
for date, orders in sales_log.items():
    total = 0
    for order in orders:
        total += order["total"]
    daily_revenue[date] = total
    print(f"{date} : Rs.{total:.2f}")

# -------------------------------
# BEST SELLING DAY
# -------------------------------

best_day = max(daily_revenue, key=daily_revenue.get)
print("\nBest Selling Day:", best_day, "-", f"Rs.{daily_revenue[best_day]:.2f}")

# -------------------------------
# MOST ORDERED ITEM
# -------------------------------

item_count = {}

for orders in sales_log.values():
    for order in orders:
        for item in order["items"]:
            if item in item_count:
                item_count[item] += 1
            else:
                item_count[item] = 1

most_ordered = max(item_count, key=item_count.get)
print("Most Ordered Item:", most_ordered, "-", item_count[most_ordered], "times")

# -------------------------------
# ADD NEW DAY
# -------------------------------

sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0},
]

print("\n--- UPDATED DAILY REVENUE ---")

# Recalculate after adding new day
daily_revenue = {}

for date, orders in sales_log.items():
    total = 0
    for order in orders:
        total += order["total"]
    daily_revenue[date] = total
    print(f"{date} : Rs.{total:.2f}")

# Updated best day
best_day = max(daily_revenue, key=daily_revenue.get)
print("\nUpdated Best Selling Day:", best_day, "-", f"Rs.{daily_revenue[best_day]:.2f}")

# -------------------------------
# NUMBERED ORDER LIST
# -------------------------------

print("\n--- ALL ORDERS ---")

count = 1

for date, orders in sales_log.items():
    for order in orders:
        items_str = ", ".join(order["items"])
        print(f"{count}. [{date}] Order #{order['order_id']} — Rs.{order['total']:.2f} — Items: {items_str}")
        count += 1