
def calculate_subtotals(receipt):
    subtotals = []
    
    for item in receipt:
        name = item[0]
        qty = item[1]
        price = item[2]
        
        total = qty * price
        subtotals.append((name, total))
    
    return subtotals

 #7.5% on non-food
def apply_tax(receipt, food_categories):
    total_tax = 0
    
    for item in receipt:
        qty = item[1]
        price = item[2]
        category = item[3]
        
        total = qty * price
        
        if category not in food_categories:
            total_tax += total * 0.075
    
    return total_tax

#  Expensive Items
def find_expensive_items(receipt, threshold=5000):
    expensive = []
    
    for item in receipt:
        name = item[0]
        qty = item[1]
        price = item[2]
        
        total = qty * price
        
        if total > threshold:
            expensive.append((name, total))
    
    return expensive

#Receipt Report
def generate_receipt_report(receipt, food_categories):
    print("\n====== RECEIPT REPORT ======")
    
    total_cost = 0
    categories = []
    
    for item in receipt:
        name, qty, price, category = item
        total = qty * price
        
        print(f"{name} x{qty} = {total}")
        
        total_cost += total
        categories.append(category)
    
    tax = apply_tax(receipt, food_categories)
    grand_total = total_cost + tax
    
    print("\nSubtotal:", total_cost)
    print("Tax:", tax)
    print("Grand Total:", grand_total)
    print("Unique Categories:", len(set(categories)))


# -----------------------------
# 5. MAIN PROGRAM
# -----------------------------

food_categories = ["food"]

# First shopping trip
trip1 = [
    ("Rice", 2, 3000, "food"),
    ("Soap", 1, 1500, "household"),
    ("Milk", 3, 1200, "food")
]

# Second shopping trip
trip2 = [
    ("Chicken", 2, 5000, "food"),
    ("Shoes", 1, 10000, "fashion"),
    ("Juice", 4, 800, "food")
]

print("\n===== TRIP 1 =====")
generate_receipt_report(trip1, food_categories)

print("\n===== TRIP 2 =====")
generate_receipt_report(trip2, food_categories)


# -----------------------------
# 6. Compare Trips
# -----------------------------
def compare_trips(trip1, trip2, food_categories):
    def total(trip):
        subtotal = 0
        for item in trip:
            subtotal += item[1] * item[2]
        return subtotal
    
    total1 = total(trip1) + apply_tax(trip1, food_categories)
    total2 = total(trip2) + apply_tax(trip2, food_categories)
    
    print("\n===== COMPARISON =====")
    
    if total1 > total2:
        print("Trip 1 is more expensive")
    elif total2 > total1:
        print("Trip 2 is more expensive")
    else:
        print("Both trips cost the same")


compare_trips(trip1, trip2, food_categories)