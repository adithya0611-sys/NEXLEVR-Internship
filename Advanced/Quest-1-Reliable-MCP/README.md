# Reliable Electronics Inventory MCP Server

Built for the NEXLEVR AI Integration Internship – Advanced Quest 1.

A Python MCP server that allows Claude Desktop to access
an electronics shop inventory stored in SQLite.

## Tools

- lookup_product – Search for a product by name.
- check_stock – Check stock using a product ID.
- list_products – Display all products.

## Reliability features

- Read-only SQLite connection
- Input validation
- Parameterized SQL queries
- Rate limiting: 5 requests per 30 seconds
- Activity and error logging

## Installation

Requires Python 3.12.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python setup_db.py
```

## Claude Desktop configuration

Add the following server to your MCP configuration.
Replace the example paths with your own absolute paths.

```json
{
  "mcpServers": {
    "reliable-inventory": {
      "command": "/path/to/project/.venv/bin/python",
      "args": ["/path/to/project/server.py"]
    }
  }
}
```

Restart Claude Desktop after saving the configuration.

## Example questions

- How much does an Arduino Uno cost?
- How many Raspberry Pi 5 units are available?
- What products do you sell?

## Code review

See CODE_REVIEW.md for testing results, limitations
and proposed improvements.

## Author

Adithya Jayachandran
