# Quest 2 – Filesystem MCP integration

I connected Claude Desktop to a local Filesystem MCP server and used it to read fictional sales and expenses CSV files and create a financial report.

## Evidence

- [Demo recording (MP4)](MCP_Demo.mp4) — shows the MCP permission prompt and the allowed directory.
- [Combined document with embedded recording (HTML)](NEXLEVR_Quest_2_MCP_Integration.html) — download and open in a browser to play the embedded video.

## Permissions

The Filesystem MCP server was configured to expose only the dedicated NEXLEVR-MCP project folder and its subdirectories. Read access allowed Claude to retrieve the CSV files, and write access allowed it to save a report. I selected Allow once for the tool call shown in the video. The original CSVs remained unchanged.

The separate business analysis produced 363,000 SEK in revenue, 231,000 SEK in expenses and 132,000 SEK in profit (36.36% margin). The supplied video demonstrates the connection and permission boundaries; it does not capture the full business analysis session.
