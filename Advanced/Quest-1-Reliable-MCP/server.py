import sqlite3
import logging
import time
import re

from pathlib import Path
from collections import deque
from threading import Lock
from contextlib import closing
from mcp.server import MCPServer

mcp = MCPServer("Reliable Electronics Inventory")

BASE = Path(__file__).parent
DATABASE = BASE / "inventory.db"

logging.basicConfig(force=True,
    filename=str(BASE / "server.log"),
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

requests = deque()
lock = Lock()

MAX_REQUESTS = 5
TIME_WINDOW = 30


def allow_request(tool):
    with lock:
        now = time.monotonic()

        while requests and now - requests[0] >= TIME_WINDOW:
            requests.popleft()

        if len(requests) >= MAX_REQUESTS:
            logging.warning(f"{tool}: Rate limit exceeded")
            return False

        requests.append(now)
        return True


def query_database(tool, sql, parameters=()):
    try:
        with closing(sqlite3.connect(
            DATABASE.as_uri() + "?mode=ro",
            uri=True
        )) as connection:

            connection.row_factory = sqlite3.Row
            rows = connection.execute(sql, parameters).fetchall()
            result = [dict(row) for row in rows]

        logging.info(f"{tool}: Success, {len(result)} results")
        return result

    except sqlite3.Error:
        logging.error(f"{tool}: Database error")
        return {"error": "Database unavailable"}


@mcp.tool()
def lookup_product(name: str):
    """Search for a product by name."""

    if not allow_request("lookup_product"):
        return {"error": "Rate limit exceeded. Try again later."}

    name = name.strip()

    if not re.fullmatch(r"[A-Za-z0-9 .-]{1,50}", name):
        logging.warning("lookup_product: Invalid input")
        return {"error": "Invalid product name"}

    return query_database(
        "lookup_product",
        "SELECT * FROM products WHERE name LIKE ?",
        (f"%{name}%",)
    )


@mcp.tool()
def check_stock(product_id: str):
    """Check availability using a product ID like P001."""

    if not allow_request("check_stock"):
        return {"error": "Rate limit exceeded. Try again later."}

    product_id = product_id.strip().upper()

    if not re.fullmatch(r"P[0-9]{3}", product_id):
        logging.warning("check_stock: Invalid product ID")
        return {"error": "Invalid product ID"}

    return query_database(
        "check_stock",
        "SELECT id, name, stock FROM products WHERE id = ?",
        (product_id,)
    )


@mcp.tool()
def list_products():
    """List all available products and prices."""

    if not allow_request("list_products"):
        return {"error": "Rate limit exceeded. Try again later."}

    return query_database(
        "list_products",
        "SELECT * FROM products ORDER BY id"
    )


if __name__ == "__main__":
    logging.info("MCP server started")
    mcp.run(transport="stdio")
