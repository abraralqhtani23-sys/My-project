# Task 1 - Product Profit

# Function that returns the profit (revenue - cost)
def calc_profit(revenue, cost):
    return revenue - cost

revenue = float(input("Enter revenue (SAR): "))
cost = float(input("Enter cost (SAR): "))
print(f"Profit: {calc_profit(revenue, cost)} SAR")
