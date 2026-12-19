from fastapi import FastAPI
from pathlib import Path
import csv

app = FastAPI(title="Electronics Shop API")

DATA_FILE = Path(__file__).parent / "inventory.csv"


def load_inventory():
    with open(DATA_FILE, newline="") as file:
        return list(csv.DictReader(file))


@app.get("/")
def home():
    return {"message": "Electronics Shop API is running"}


@app.get("/products")
def get_products():
    return load_inventory()


@app.get("/search")
def search_product(name: str):
    return [
        product for product in load_inventory()
        if name.lower() in product["product"].lower()
    ]
