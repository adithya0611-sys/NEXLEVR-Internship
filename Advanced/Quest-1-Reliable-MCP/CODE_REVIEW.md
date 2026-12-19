# Code Review – Reliable Inventory MCP Server

Author: Adithya Jayachandran

## Overview

I built a read-only MCP server that connects Claude Desktop
to an electronics shop inventory stored in SQLite.

Unlike my previous inventory MCP server, this version focuses
on reliability and protecting business data.

## What works well

- Read-only database access prevents inventory modification
  through the server's database connection.
- Input validation rejects incorrectly formatted product IDs.
- Parameterized SQL queries help prevent SQL injection.
- Rate limiting allows five requests every 30 seconds.
- Logging records successful requests, invalid inputs and errors.
- Database errors are handled without exposing internal details.

## Testing

I tested the server through Claude Desktop. Product searches
returned the correct information, invalid IDs were rejected,
and the sixth request within 30 seconds was blocked.

I also verified that the log file recorded server activity
and that a read-only database connection rejected a write operation.

## What I would improve

- Add automated tests instead of relying mainly on manual testing.
- Introduce authentication before allowing external access.
- Implement rate limiting per user rather than per server process.
- Store rate-limit information persistently so restarting the
  server does not reset it.
- Add log rotation to prevent log files from growing indefinitely.
- Run the server with restricted operating system permissions.

## What I learned

Building an MCP server is not just about connecting an AI
to business data. It is also important to control what the AI
can access, validate its requests and monitor its activity.

The current server works as a local demonstration, but it
would need further improvements before production use.
