# 2-Tool-Agent: Documentation

## Overview

Tools extend agents beyond conversation by enabling them to perform actions: search the web, execute code, call APIs, query databases, and interact with external systems.

---

## 📚 Key Definitions

| Term | Definition |
|------|------------|
| **Tool** | A capability/function an agent can invoke to perform specific actions |
| **Built-in Tools** | Pre-made tools provided by ADK (Google Search, Code Execution, Vertex AI Search) |
| **Custom Function Tools** | Python functions you write for the agent to call |
| **Tool Calling** | When an agent decides to use a tool, calls it with parameters, and uses results in response |
| **Docstring** | Function description that helps the LLM understand when/how to use the tool |
| **JSON-Serializable** | Data types convertible to JSON: strings, numbers, booleans, lists, dictionaries |

---

## 📁 Project Structure

```
2-tool-agent/
    └── tool_agent/
        ├── __init__.py          # from . import agent
        ├── agent.py             # defines root_agent with tools parameter
        └── .env                 # GOOGLE_API_KEY=xxx
```

**Key Difference**: Adding `tools=[...]` parameter to Agent.

---

## 🔧 Types of Tools

### Built-in Tools (ADK Provided)

| Tool | Import | Purpose |
|------|--------|---------|
| **google_search** | `from google.adk.tools import google_search` | Search the web |
| **built_in_code_execution** | `from google.adk.tools import built_in_code_execution` | Run Python code |
| **vertex_ai_search** | `from google.adk.tools import vertex_ai_search` | Search your indexed data |

```python
from google.adk.agents import Agent
from google.adk.tools import google_search

root_agent = Agent(
    name="search_agent",
    model="gemini-2.0-flash",
    instruction="Use google_search to find information",
    tools=[google_search]
)
```

### Custom Function Tools (You Create)

```python
def get_current_time() -> dict:
    """Get the current time in YYYY-MM-DD HH:MM:SS format"""
    from datetime import datetime
    return {"current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

root_agent = Agent(
    name="time_agent",
    model="gemini-2.0-flash",
    instruction="Use get_current_time for time queries",
    tools=[get_current_time]
)
```

**Key Components**: Function name, type hints, clear docstring, return dict, error handling

---

## ⚠️ Important Limitations

| Limitation | ❌ NOT Supported | ✅ Supported |
|------------|-----------------|-------------|
| **One Built-in Per Agent** | `tools=[google_search, built_in_code_execution]` | `tools=[google_search]` |
| **Can't Mix Types** | `tools=[google_search, custom_func]` | `tools=[custom1, custom2, custom3]` |
| **No Default Params** | `def tool(x: str = "default"):` | `def tool(x: str):` |

**Workaround**: Use multi-agent architecture (Example 7) to combine different tool types.

---

## 📖 Best Practices

```python
def search_database(query: str) -> dict:
    """
    Search the product database for matching items.
    
    Args:
        query: Search term (e.g., "laptop", "phone")
    
    Returns:
        Dictionary with status, results, and count
    """
    try:
        results = db.query(query)
        return {
            "status": "success",
            "error_message": None,
            "result": results,
            "count": len(results)
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": str(e),
            "result": None
        }
```

**DO's** ✅:
- Return dictionaries with `status`, `result`, `error_message`
- Write clear, detailed docstrings (LLM reads these!)
- Use JSON-serializable types: `str`, `int`, `float`, `bool`, `list`, `dict`
- Handle errors with try/except
- Use descriptive names: `get_current_weather`, `calculate_cost`

**DON'Ts** ❌:
- Don't use default parameters
- Don't mix built-in and custom tools
- Don't use complex objects (classes, file handles)
- Don't skip error handling

---

## 🎯 How Tool Calling Works

```
User → Agent analyzes → Agent calls tool → Tool returns results → Agent generates response → User
```

**Example**: "What's the latest AI news?"
1. Agent recognizes need for current information
2. Calls `google_search("latest AI news")`
3. Receives search results
4. Synthesizes into response with citations

---

## 🚀 Quick Start

```bash
# 1. Navigate and activate environment
cd agent-development-kit-crash-course/2-tool-agent
source ../../adk/bin/activate  # or Windows: ../../adk/Scripts/activate

# 2. Configure API key
echo "GOOGLE_API_KEY=your_key" > tool_agent/.env

# 3. Run
adk web

# 4. Open http://localhost:8000 and test:
# - "Search for recent news about AI"
# - "Find information about quantum computing"
```

---

## 💻 Code Examples

### Using Built-in Tool
```python
from google.adk.agents import Agent
from google.adk.tools import google_search

root_agent = Agent(
    name="search_agent",
    model="gemini-2.0-flash",
    instruction="Use google_search to find current information",
    tools=[google_search]
)
```

### Single Custom Tool
```python
def get_weather(city: str) -> dict:
    """Get current weather for a city"""
    return {"city": city, "temp": 72, "conditions": "Sunny"}

root_agent = Agent(
    name="weather_agent",
    model="gemini-2.0-flash",
    instruction="Use get_weather for weather queries",
    tools=[get_weather]
)
```

### Multiple Custom Tools
```python
from datetime import datetime

def get_current_time() -> dict:
    """Get current time"""
    return {"time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

def get_day_of_week() -> dict:
    """Get current day"""
    return {"day": datetime.now().strftime("%A")}

# Multiple custom tools work!
root_agent = Agent(
    name="time_agent",
    model="gemini-2.0-flash",
    instruction="Use tools for time/date queries",
    tools=[get_current_time, get_day_of_week]
)
```

---

## 🎓 The Example Code

`tool_agent/agent.py` uses `google_search` built-in tool. File includes commented custom tool examples you can uncomment and try.

**To experiment**:
1. Uncomment a custom tool function
2. Change `tools=[google_search]` to `tools=[get_current_time]`
3. Update instruction
4. Restart `adk web`

---

## 🔍 Troubleshooting

| Issue | Solution |
|-------|----------|
| **Tool not called** | Mention tools in instruction; use clear prompts like "Search for..." |
| **Tool calling fails** | Check JSON-serializable types; remove defaults; return dict; add error handling |
| **Can't mix tools** | Expected! Use only built-in OR only custom (or multi-agent for both) |
| **Agent not in dropdown** | Run from parent dir; check `__init__.py` imports agent; restart `adk web` |
| **Import errors** | Activate venv; `pip install -r ../requirements.txt` |

---

## 📊 When to Use What

**Built-in Tools**: Google Search (current info), Code Execution (calculations), Vertex AI Search (your data)

**Custom Tools**: Your APIs, databases, business logic, data transformations, system actions

---

## ✅ Quick Reference

```python
# Imports
from google.adk.agents import Agent
from google.adk.tools import google_search

# Built-in tool agent
root_agent = Agent(
    name="agent",
    model="gemini-2.0-flash",
    instruction="Use google_search to find information",
    tools=[google_search]
)

# Custom tool template
def my_tool(param: str) -> dict:
    """Clear description"""
    try:
        result = do_something(param)
        return {"status": "success", "result": result}
    except Exception as e:
        return {"status": "error", "error_message": str(e)}
```

**Commands**: `adk web` | `adk run tool_agent` | `adk api_server`

---

## 🎓 Next Steps

**Learned**: Tools (built-in + custom), limitations, best practices, tool calling

**Next**: Example 3 (LiteLLM), Example 4 (Structured Outputs), Example 7 (Multi-Agent)

**Resources**: [ADK Docs](https://google.github.io/adk-docs/tools/) | [GitHub](https://github.com/google/adk)

---

*ADK v1.15.1*
