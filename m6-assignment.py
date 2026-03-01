print("=" * 60)
print("TECHRETAIL SALES ANALYSIS SYSTEM")
print("=" * 60)

DATA

sales_data = [
    ["Smartphone Pro", "Phones", 899.99, 15, "E101"],
    ["Laptop Ultra", "Computers", 1299.99, 10, "E105"],
    ["Wireless Earbuds", "Audio", 149.99, 30, "E101"],
    ["Smart Watch", "Wearables", 249.99, 12, "E102"],
    ["Gaming Console", "Gaming", 499.99, 8, "E103"],
    ["Bluetooth Speaker", "Audio", 79.99, 25, "E102"],
    ["Tablet Lite", "Computers", 399.99, 18, "E104"],
    ["Digital Camera", "Cameras", 599.99, 5, "E105"],
    ["VR Headset", "Gaming", 299.99, 7, "E103"],
    ["Fitness Tracker", "Wearables", 129.99, 22, "E104"],
    ["Smartphone Plus", "Phones", 699.99, 20, "E101"],
    ["Laptop Basic", "Computers", 899.99, 14, "E105"]
]

employees = {
    "E101": ["Alex Johnson", 0.05],
    "E102": ["Sarah Williams", 0.045],
    "E103": ["James Brown", 0.04],
    "E104": ["Lisa Davis", 0.05],
    "E105": ["Michael Wilson", 0.055]
}

SALES

def calculate_total_sales():
    """
    Calculate total revenue from all products sold.
    Returns total sales as a float.
    """
    total = 0
    for product in sales_data:
        price = product[2]
        quantity = product[3]
        total += price * quantity
    return total


def calculate_category_sales(category):
    """
    Calculate revenue for one product category.
    """
    total = 0
    for product in sales_data:
        if product[1] == category:
            total += product[2] * product[3]
    return total


def find_best_selling_product():
    """
    Find the product with the highest revenue.
    Returns (product_name, revenue).
    """
    best_product = ""
    highest_revenue = 0

    for product in sales_data:
        revenue = product[2] * product[3]
        if revenue > highest_revenue:
            highest_revenue = revenue
            best_product = product[0]

    return best_product, highest_revenue


COMMISION

def calculate_employee_commission(employee_id):
    """
    Calculate commission earned by an employee
    based on their total sales.
    """
    rate = employees[employee_id][1]
    employee_sales = 0

    for product in sales_data:
        if product[4] == employee_id:
            employee_sales += product[2] * product[3]

    return employee_sales * rate


def calculate_total_commission():
    """
    Calculate total commission paid to all employees.
    """
    total = 0
    for emp_id in employees:
        total += calculate_employee_commission(emp_id)
    return total

REPORTS

def generate_sales_summary(include_categories=True):
    """
    Create a formatted sales summary report.
    include_categories controls whether category
    totals appear in the report.
    """
    report = "SALES SUMMARY REPORT\n"
    report += "-" * 30 + "\n"

    total_sales = calculate_total_sales()
    avg_price = calculate_average_sale_price()

    report += f"Total Sales: ${total_sales:,.2f}\n"
    report += f"Average Sale Price: ${avg_price:,.2f}\n"

    if include_categories:
        report += "\nSales by Category:\n"
        categories = ["Phones", "Computers", "Audio",
                      "Wearables", "Gaming", "Cameras"]

        for cat in categories:
            report += f"{cat}: ${calculate_category_sales(cat):,.2f}\n"

    return report


def generate_employee_report():
    """
    Generate employee sales and commission report.
    """
    report = "EMPLOYEE PERFORMANCE REPORT\n"
    report += "-" * 30 + "\n"

    for emp_id, info in employees.items():
        name = info[0]

        total_sales = 0
        for product in sales_data:
            if product[4] == emp_id:
                total_sales += product[2] * product[3]

        commission = calculate_employee_commission(emp_id)

        report += (f"{name} | Sales: ${total_sales:,.2f} | "
                   f"Commission: ${commission:,.2f}\n")

    return report


UTILITIES

def get_products_by_category(category):
    """
    Return all products belonging to a category.
    """
    products = []
    for product in sales_data:
        if product[1] == category:
            products.append(product)
    return products


def calculate_average_sale_price():
    """
    Calculate average price per unit sold.
    """
    total_revenue = calculate_total_sales()
    total_units = 0

    for product in sales_data:
        total_units += product[3]

    if total_units == 0:
        return 0

    return total_revenue / total_units


MAIN PROGRAM

def main():
    print("\nTECHRETAIL QUARTERLY SALES ANALYSIS")
    print("-" * 40)

    # Total sales
    print("\nTOTAL QUARTERLY SALES:")
    print(f"${calculate_total_sales():,.2f}")

    # Category sales
    print("\nSALES BY CATEGORY:")
    categories = ["Phones", "Computers", "Audio",
                  "Wearables", "Gaming", "Cameras"]

    for category in categories:
        print(f"{category}: ${calculate_category_sales(category):,.2f}")

    # Best-selling product
    print("\nBEST-SELLING PRODUCT:")
    name, revenue = find_best_selling_product()
    print(f"{name} - ${revenue:,.2f}")

    # Employee commissions
    print("\nEMPLOYEE COMMISSIONS:")
    for emp_id in employees:
        emp_name = employees[emp_id][0]
        commission = calculate_employee_commission(emp_id)
        print(f"{emp_name}: ${commission:,.2f}")

    # Reports
    print("\nQUARTERLY SALES SUMMARY REPORT:")
    print(generate_sales_summary())

    print("\nEMPLOYEE PERFORMANCE REPORT:")
    print(generate_employee_report())
