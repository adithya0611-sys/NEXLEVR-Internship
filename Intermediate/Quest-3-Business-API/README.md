# Connect an AI to business data

Intermediate Quest 3 — Adithya Jayachandran

I built a small REST API for a fictional electronics shop and connected it to a local AI assistant using function calling. The assistant retrieves actual product prices and stock levels from the CSV rather than relying on the model's own knowledge.

## Files

- [api.py](api.py) — FastAPI service
- [assistant.py](assistant.py) — local Ollama assistant with two read-only functions
- [inventory.csv](inventory.csv) — six fictional products
- [Business_API_Demo.mp4](Business_API_Demo.mp4) — 73-second demonstration

## How it works

Customer question → Ollama (Qwen 2.5 3B) → Python function → HTTP request to FastAPI → CSV → JSON response → AI answer.

The assistant uses `search_product(name)` or `get_products()` according to the customer's question. The function calls and API responses are printed in Terminal so the retrieval is visible.

| Endpoint | Purpose |
| --- | --- |
| GET / | Server status |
| GET /products | List the inventory |
| GET /search?name=Arduino | Case-insensitive product search |

## Setup on macOS

Install Python 3.12 and Ollama if needed. From this project folder:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn api:app --port 8000
```

In a separate terminal, start the Ollama server:

```bash
ollama serve
```

In another terminal, download the model if it is not already installed:

```bash
ollama pull qwen2.5:3b
```

From the project folder, launch the assistant:

```bash
source .venv/bin/activate
python assistant.py
```

Interactive API documentation is available at http://localhost:8000/docs. Both servers must remain running during the demo. No AI API key is needed.

## Demo results

| Customer question | Result observed |
| --- | --- |
| Arduino Uno price and availability | In stock, 299 SEK |
| Raspberry Pi 5 stock | 8 units |
| What products do you sell? | Six products listed |
| Do you sell iPhones? | No |
| exit | Cleanly returns to the shell |

## Limitations

This is a local, read-only demonstration using fictional inventory data. The model may choose to retrieve the full catalogue instead of searching for an individual item. It can still make mistakes, so important responses should be checked against the API result. Each question is processed independently. Ollama must be running or the script will report a connection error. No live customer data, secrets or order-management functionality are included.
