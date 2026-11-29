# Task 2 - Sales Commission

# Function that returns the commission based on total sales
def commission(sales):
    if sales >= 10000:
        return sales * 0.08
    else:
        return sales * 0.03

sales = float(input("Enter total sales (SAR): "))
print(f"Commission: {commission(sales)} SAR")
