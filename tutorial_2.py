items = ["Apple", "Banana", "Cherry"]
prices = [0.50, 0.30, 0.10]
quantities = [4, 2, 10]

grand_total = 0
for i, (item, price, quantity) in enumerate(zip(items, prices, quantities), 1):
    total_cost = price * quantity
    print(f"Line #X: {item} x{quantity} = ${total_cost}")
    grand_total += total_cost

print("-"* 20)
print(f"Grand Total: ${grand_total}")
