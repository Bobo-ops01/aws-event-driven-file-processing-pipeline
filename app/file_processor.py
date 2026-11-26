import csv 
from pathlib import Path
def read_orders(file_path: Path):
    with file_path.open(mode="r", newline="", encoding ="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        orders = list(reader)

    return orders

def calculate_summary(orders):
    amounts = []

    for order in orders:
        amount = int(order["amount"])
        amounts.append(amount)

    total_orders = len(orders)
    total_sales = sum(amounts)

    average_order_value = (
        total_sales / total_orders if total_orders > 0 else 0
    )

    return {
        "total_orders": total_orders,
        "total_sales": total_sales,
        "average_order_value": average_order_value
    }

if __name__ == "__main__":
  if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent

    orders_file = project_root / "sample_data" / "orders.csv"

    orders = read_orders(orders_file)

    print("Data types:")
    print(type(orders))
    print(type(orders[0]["amount"]))

    summary = calculate_summary(orders)

    print("\nOrder Summary")
    print("--------------------")
    print(f"Total orders: {summary['total_orders']}")
    print(f"Total sales: {summary['total_sales']}")
    print(f"Average order value: {summary['average_order_value']}")