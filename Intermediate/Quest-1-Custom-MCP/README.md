# Electronics Inventory MCP Server

A Python MCP server built for my NEXLEVR AI Integration
internship. It connects Claude Desktop to a fictional
electronics shop's inventory.

## Tools

- lookup_product: Search for products by name or ID.
- check_stock: Check available stock and identify low inventory.
- create_restock_task: Save restocking tasks to a CSV file.

## Setup

Requirements: Python 3.12 and Claude Desktop.

Create a virtual environment and install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Connect to Claude Desktop

Add the following entry inside mcpServers in your
claude_desktop_config.json file.

Replace the example paths with the actual location
of your project.

```json
"electronics-inventory": {
  "command": "/absolute/project/path/.venv/bin/python",
  "args": [
    "/absolute/project/path/server.py"
  ]
}
```

Restart Claude Desktop after saving the configuration.

## Example

Ask Claude:

"Find the Arduino Uno, check its stock and create a
restocking task for 30 units if the stock is below 10."

The server reads inventory.csv and saves the new task
in tasks.csv.

## Notes

The inventory contains fictional business data.
Restocking tasks do not place actual purchase orders.
The project runs locally and requires no API keys.

## Author

Adithya Jayachandran
