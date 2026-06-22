# AI & Data Science MCP Server

A [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server built with Python that exposes AI/Data Science utility tools, profile information, and smart prompts — ready to plug into any MCP-compatible client such as [Claude Desktop](https://claude.ai/download) or [VS Code Copilot](https://code.visualstudio.com/).

---

## 🛠️ Available Tools

| Tool | Description |
|------|-------------|
| `get_profile` | Returns developer profile & contact info |
| `list_projects` | Lists featured AI/ML projects |
| `calculate_stats` | Descriptive statistics on a list of numbers |
| `evaluate_expression` | Safely evaluates math expressions (supports `math` module) |
| `get_datetime` | Returns current date & time for any IANA timezone (defaults to UTC) |
| `format_markdown_table` | Formats rows + headers into a Markdown table |
| `pretty_json` | Parses and pretty-prints a JSON string |

## 📦 Resources

| URI | Description |
|-----|-------------|
| `profile://tech-stack` | Full tech stack as JSON |

## 💬 Prompts

| Prompt | Description |
|--------|-------------|
| `project_pitch` | Generates a structured project pitch prompt |

---

## 🚀 Quick Start

### 1. Install dependencies

```bash
cd mcp-server
pip install -r requirements.txt
```

### 2. Run the server (stdio transport — default)

```bash
python server.py
```

### 3. Connect with Claude Desktop

Add the following to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "ai-datascience-tools": {
      "command": "python",
      "args": ["/absolute/path/to/mcp-server/server.py"]
    }
  }
}
```

> **Config file locations**
> - macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
> - Windows: `%APPDATA%\Claude\claude_desktop_config.json`

### 4. Connect with VS Code (MCP extension)

Add to `.vscode/mcp.json` in your workspace:

```json
{
  "servers": {
    "ai-datascience-tools": {
      "type": "stdio",
      "command": "python",
      "args": ["${workspaceFolder}/mcp-server/server.py"]
    }
  }
}
```

---

## 🔧 Example Usage

Once connected to a client, you can ask:

- *"What projects has Syed Hashim built?"*
- *"Calculate statistics for [12, 45, 67, 23, 89, 34]"*
- *"Evaluate sqrt(256) + log(100)"*
- *"What is the current UTC time?"*
- *"Format this data as a Markdown table: headers=[Name, Score], rows=[[Alice, 95], [Bob, 88]]"*
- *"Generate a project pitch for my Emotion Detection system"*

---

## 📁 File Structure

```
mcp-server/
├── server.py          # Main MCP server
├── requirements.txt   # Python dependencies
└── README.md          # This file
```

---

## 🧠 Built With

- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) — `FastMCP` high-level API
- Python standard library (`statistics`, `math`, `json`, `datetime`)
