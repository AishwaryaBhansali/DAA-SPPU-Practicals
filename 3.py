# Fractional Knapsack Problem using Greedy Method (User Input Version)

class Item:
    def __init__(self, profit, weight):
        self.profit = profit
        self.weight = weight

def fractional_knapsack(items, capacity):
    # Step 1: Sort items by profit/weight ratio (descending)
    items.sort(key=lambda x: x.profit / x.weight, reverse=True)

    total_profit = 0.0
    remaining_capacity = capacity

    # Step 2: Pick items according to sorted ratio
    for item in items:
        if item.weight <= remaining_capacity:
            # Take full item
            total_profit += item.profit
            remaining_capacity -= item.weight
        else:
            # Take fractional part
            total_profit += item.profit * (remaining_capacity / item.weight)
            break

    return total_profit


# Main Function
if __name__ == "__main__":
    print("Fractional Knapsack Problem using Greedy Method\n")

    # Input number of items
    n = int(input("Enter number of items: "))

    items = []
    for i in range(n):
        print(f"\nEnter details for Item {i+1}:")
        profit = int(input("Profit: "))
        weight = int(input("Weight: "))
        items.append(Item(profit, weight))

    capacity = int(input("\nEnter Knapsack Capacity: "))

    max_profit = fractional_knapsack(items, capacity)

    print("\nItems sorted by Profit/Weight ratio (descending):")
    for item in sorted(items, key=lambda x: x.profit / x.weight, reverse=True):
        print(f"Profit = {item.profit}, Weight = {item.weight}, Ratio = {item.profit/item.weight:.2f}")

    print(f"\nMaximum Profit: {max_profit:.2f}")
