import csv
from pathlib import Path
from mcp.server import MCPServer

mcp = MCPServer("Electronics Inventory")

INVENTORY = Path(__file__).parent / "inventory.csv"


@mcp.tool()
def lookup_product(name: str) -> list[dict]:
    """Search for a product by name or product ID."""

    results = []

    with open(INVENTORY, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if name.lower() in row["product"].lower() or name.upper() == row["id"]:
                results.append(row)

    return results
@mcp.tool()
def check_stock(product_id: str) -> str:
    """Check stock availability using a product ID."""

    with open(INVENTORY, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["id"] == product_id.upper():

                stock = int(row["stock"])

                if stock < 10:
                    status = "Low stock - restocking recommended"
                else:
                    status = "Sufficient stock"

                return f'{row["product"]}: {stock} units. {status}'

    return "Product not found"

@mcp.tool()
def create_restock_task(product_id: str, quantity: int) -> str:
    """Create a task to restock a product."""

    if quantity <= 0:
        return "Quantity must be greater than zero"

    with open(INVENTORY, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["id"] == product_id.upper():

                tasks_file = INVENTORY.parent / "tasks.csv"
                new_file = not tasks_file.exists()

                with open(tasks_file, "a", newline="") as tasks:
                    writer = csv.writer(tasks)

                    if new_file:
                        writer.writerow(
                            ["product_id", "product", "quantity", "status"]
                        )

                    writer.writerow(
                        [row["id"], row["product"], quantity, "Pending"]
                    )

                return f'Task created: Restock {quantity} units of {row["product"]}'

    return "Product not found"

if __name__ == "__main__":
    mcp.run(transport="stdio")
