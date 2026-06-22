"""
MCP Server — AI & Data Science Tools
Author: Syed Hashim S
"""

import ast
import math
import json
import operator
import statistics
from datetime import datetime
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("AI-DataScience-Tools")


# ---------------------------------------------------------------------------
# Tool 1 – Profile
# ---------------------------------------------------------------------------

@mcp.tool()
def get_profile() -> dict[str, Any]:
    """Return Syed Hashim's developer profile and contact information."""
    return {
        "name": "Syed Hashim S",
        "title": "AI & Data Science Undergraduate",
        "location": "Chennai, Tamil Nadu, India",
        "degree": "B.Tech - AI & Data Science (2023–2027)",
        "institution": "B.S. Abdur Rahman Crescent Institute of Science & Technology",
        "stack": [
            "Python", "JavaScript", "Node.js",
            "TensorFlow", "DeepFace", "OpenCV",
            "Flask", "Supabase", "SQLite",
            "Power BI", "Tableau", "Pandas",
        ],
        "currently_learning": [
            "Advanced ML pipelines",
            "LLMs & RAG systems",
            "AWS Cloud Architecture",
        ],
        "contact": {
            "email": "syedhashim081005@gmail.com",
            "linkedin": "https://linkedin.com/in/syed-hashim3b7056383",
            "github": "https://github.com/sumu8105",
        },
        "motto": "Data tells stories. AI writes the future. 🚀",
    }


# ---------------------------------------------------------------------------
# Tool 2 – Projects
# ---------------------------------------------------------------------------

@mcp.tool()
def list_projects() -> list[dict[str, str]]:
    """List Syed Hashim's featured AI/ML projects."""
    return [
        {
            "name": "AI Smart Interview & Placement Assistant",
            "stack": "Node.js · JavaScript · HTML/CSS · Supabase · JSON",
            "highlights": (
                "Role-based dashboards for candidates & companies; "
                "tracks 7+ interview metrics: relevance, clarity, confidence, "
                "technical depth, pace, filler words & camera attention."
            ),
        },
        {
            "name": "Real-Time Emotion Detection & Analytics",
            "stack": "Python · OpenCV · DeepFace · TensorFlow · SQLite · Supabase · Flask",
            "highlights": (
                "Detects 7 emotion classes across multiple faces in real-time; "
                "stores session data in SQLite + CSV + Supabase; "
                "Flask dashboard with session summaries & reports."
            ),
        },
        {
            "name": "VeriSynth AI — Deepfake Detection System",
            "stack": "Browser-Based Prototype · Image/Video/Voice Analysis · Forensic Scoring",
            "highlights": (
                "Unified deepfake detection for image, video & voice media; "
                "generates fake-probability scores with forensic explanations "
                "highlighting suspicious indicators."
            ),
        },
    ]


# ---------------------------------------------------------------------------
# Tool 3 – Statistics calculator
# ---------------------------------------------------------------------------

@mcp.tool()
def calculate_stats(numbers: list[float]) -> dict[str, float]:
    """
    Calculate descriptive statistics for a list of numbers.

    Args:
        numbers: A non-empty list of numeric values.

    Returns:
        Dictionary containing count, sum, mean, median, mode (if unique),
        variance, std_dev, min, max, and range.
    """
    if not numbers:
        raise ValueError("The list must not be empty.")

    result: dict[str, float] = {
        "count": float(len(numbers)),
        "sum": sum(numbers),
        "mean": statistics.mean(numbers),
        "median": statistics.median(numbers),
        "min": min(numbers),
        "max": max(numbers),
        "range": max(numbers) - min(numbers),
    }

    if len(numbers) >= 2:
        result["variance"] = statistics.variance(numbers)
        result["std_dev"] = statistics.stdev(numbers)
    else:
        result["variance"] = 0.0
        result["std_dev"] = 0.0

    try:
        result["mode"] = float(statistics.mode(numbers))
    except statistics.StatisticsError:
        pass  # No unique mode — omit key

    return result


# ---------------------------------------------------------------------------
# Tool 4 – Math expression evaluator (AST-based, no eval)
# ---------------------------------------------------------------------------

_ALLOWED_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

_ALLOWED_FUNCTIONS: dict[str, Any] = {
    name: getattr(math, name)
    for name in dir(math)
    if not name.startswith("_") and callable(getattr(math, name))
}
_ALLOWED_FUNCTIONS.update({"abs": abs, "round": round, "min": min, "max": max})

_MAX_POW_MAGNITUDE = 1_000


def _safe_eval_node(node: ast.AST) -> float:
    """Recursively evaluate an AST node using only whitelisted operations."""
    if isinstance(node, ast.Expression):
        return _safe_eval_node(node.body)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return float(node.value)
        raise ValueError(f"Unsupported constant type: {type(node.value).__name__}")
    if isinstance(node, ast.BinOp):
        op_type = type(node.op)
        if op_type not in _ALLOWED_OPS:
            raise ValueError(f"Unsupported operator: {op_type.__name__}")
        left = _safe_eval_node(node.left)
        right = _safe_eval_node(node.right)
        if op_type is ast.Pow and (abs(left) > _MAX_POW_MAGNITUDE or abs(right) > _MAX_POW_MAGNITUDE):
            raise ValueError("Exponentiation operands too large (max 1000).")
        return _ALLOWED_OPS[op_type](left, right)
    if isinstance(node, ast.UnaryOp):
        op_type = type(node.op)
        if op_type not in _ALLOWED_OPS:
            raise ValueError(f"Unsupported unary operator: {op_type.__name__}")
        return _ALLOWED_OPS[op_type](_safe_eval_node(node.operand))
    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name):
            raise ValueError("Only named function calls are allowed.")
        func_name = node.func.id
        if func_name not in _ALLOWED_FUNCTIONS:
            raise ValueError(f"Function not allowed: '{func_name}'")
        args = [_safe_eval_node(arg) for arg in node.args]
        return float(_ALLOWED_FUNCTIONS[func_name](*args))
    raise ValueError(f"Unsupported expression node: {type(node).__name__}")


@mcp.tool()
def evaluate_expression(expression: str) -> dict[str, Any]:
    """
    Safely evaluate a mathematical expression using an AST-based parser.

    Supports standard arithmetic operators (+, -, *, /, //, **, %)
    and callable functions from Python's math module (sqrt, log, sin, cos, etc.).

    Args:
        expression: A mathematical expression string, e.g. "sqrt(144) + log(10)".

    Returns:
        Dictionary with the original expression and its numeric result.
    """
    try:
        tree = ast.parse(expression.strip(), mode="eval")
        result = _safe_eval_node(tree)
    except Exception as exc:
        raise ValueError(f"Could not evaluate expression: {exc}") from exc

    return {"expression": expression, "result": result}


# ---------------------------------------------------------------------------
# Tool 5 – Datetime
# ---------------------------------------------------------------------------

@mcp.tool()
def get_datetime(timezone_name: str = "UTC") -> dict[str, str]:
    """
    Return the current date and time in the requested timezone.

    Args:
        timezone_name: IANA timezone name, e.g. "UTC", "Asia/Kolkata", "US/Eastern".
                       Defaults to "UTC".

    Returns:
        Dictionary with iso, date, time, weekday, and timezone fields.
    """
    try:
        tz = ZoneInfo(timezone_name)
    except ZoneInfoNotFoundError:
        raise ValueError(
            f"Unknown timezone '{timezone_name}'. "
            "Use an IANA name such as 'UTC', 'Asia/Kolkata', or 'US/Eastern'."
        )

    now = datetime.now(tz)
    return {
        "iso": now.isoformat(),
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "weekday": now.strftime("%A"),
        "timezone": timezone_name,
    }


# ---------------------------------------------------------------------------
# Tool 6 – Markdown table formatter
# ---------------------------------------------------------------------------

@mcp.tool()
def format_markdown_table(
    headers: list[str],
    rows: list[list[str]],
) -> str:
    """
    Format tabular data as a Markdown table string.

    Args:
        headers: List of column header strings.
        rows:    List of rows, where each row is a list of cell values.

    Returns:
        A formatted Markdown table string.
    """
    if not headers:
        raise ValueError("Headers must not be empty.")

    col_widths = [
        max(
            [len(str(headers[i]))]
            + [len(str(row[i])) if i < len(row) else 0 for row in rows]
        )
        for i in range(len(headers))
    ]

    def _pad_cell(cells: list[str], col_index: int) -> str:
        value = str(cells[col_index]) if col_index < len(cells) else ""
        return value.ljust(col_widths[col_index])

    def format_row(cells: list[str]) -> str:
        padded = [_pad_cell(cells, i) for i in range(len(headers))]
        return "| " + " | ".join(padded) + " |"

    separator = "| " + " | ".join("-" * w for w in col_widths) + " |"

    lines = [format_row(headers), separator] + [format_row(row) for row in rows]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Tool 7 – JSON prettifier
# ---------------------------------------------------------------------------

@mcp.tool()
def pretty_json(data: str, indent: int = 2) -> str:
    """
    Parse and pretty-print a JSON string.

    Args:
        data:   A valid JSON string.
        indent: Number of spaces to use for indentation (default 2).

    Returns:
        A formatted, indented JSON string.
    """
    try:
        parsed = json.loads(data)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON: {exc}") from exc
    return json.dumps(parsed, indent=indent, ensure_ascii=False)


# ---------------------------------------------------------------------------
# Resource – Tech Stack
# ---------------------------------------------------------------------------

@mcp.resource("profile://tech-stack")
def tech_stack_resource() -> str:
    """Expose the full tech stack as a readable resource."""
    stack = {
        "languages": ["Python", "JavaScript", "HTML5", "CSS3"],
        "frameworks_libraries": [
            "TensorFlow", "OpenCV", "DeepFace",
            "Flask", "Node.js", "Pandas", "NumPy", "Matplotlib",
        ],
        "cloud_devops": ["AWS", "Git", "GitHub", "VMware"],
        "databases": ["SQLite", "Supabase", "MS SQL Server"],
        "tools_bi": ["Power BI", "Tableau"],
    }
    return json.dumps(stack, indent=2)


# ---------------------------------------------------------------------------
# Prompt – Project pitch generator
# ---------------------------------------------------------------------------

@mcp.prompt()
def project_pitch(project_name: str, one_liner: str) -> str:
    """
    Generate a structured project pitch prompt.

    Args:
        project_name: Name of the project.
        one_liner:    One-sentence description of the project.
    """
    return (
        f"You are a technical writer helping an AI & Data Science student pitch their project.\n\n"
        f"Project: {project_name}\n"
        f"Description: {one_liner}\n\n"
        f"Write a concise, compelling 3-paragraph pitch covering:\n"
        f"1. The problem it solves\n"
        f"2. How it works (technical overview)\n"
        f"3. Impact and future scope\n\n"
        f"Keep the tone professional yet enthusiastic."
    )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    mcp.run()
