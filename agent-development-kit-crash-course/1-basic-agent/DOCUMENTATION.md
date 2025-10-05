# 1-Basic-Agent: Complete Documentation

## Overview

This example demonstrates how to create the simplest possible ADK (Agent Development Kit) agent - a greeting agent that welcomes users and engages in basic conversation.

---

## 📚 Key Definitions

### What is an Agent?
An **agent** is an AI-powered program that uses a Large Language Model (LLM) to understand natural language, reason about tasks, make decisions, and generate human-like responses. Unlike traditional programs that follow fixed rules, agents can adapt their behavior dynamically based on context and instructions.

### What is ADK?
**ADK (Agent Development Kit)** is Google's framework for building AI agents powered by Gemini models. It provides tools, APIs, and infrastructure to create, test, and deploy intelligent agents.

### What is root_agent?
**`root_agent`** is the required variable name that ADK looks for when discovering and loading your agent. Every agent must define this variable in their `agent.py` file.

### What is an LLM?
**LLM (Large Language Model)** is an AI model trained on vast amounts of text data that can understand and generate human-like text. Examples include Gemini, GPT, Claude, etc.

### What is Non-Deterministic?
**Non-deterministic** means the same input can produce slightly different outputs each time. Agents are non-deterministic because the LLM generates responses dynamically rather than using fixed templates.

---

## 📁 Project Structure

```
1-basic-agent/                    # Parent directory (run commands here)
    ├── greeting_agent/           # Agent package directory
    │   ├── __init__.py          # Makes agent discoverable by ADK
    │   ├── agent.py             # Defines the root_agent
    │   ├── .env                 # API key configuration (create this)
    │   └── .env.example         # Example environment file
    ├── README.md                # Original documentation
    └── DOCUMENTATION.md         # This file
```

### File Purposes

#### `__init__.py`
- **Purpose**: Makes the agent package discoverable by ADK
- **Contents**: Must contain `from . import agent`
- **Why Required**: ADK scans for this import to locate your agent
- **DO NOT**: Remove or modify this import statement

#### `agent.py`
- **Purpose**: Defines your agent's configuration and behavior
- **Contents**: Must define a variable named `root_agent`
- **Why Important**: This is the entry point for your agent
- **Components**: name, model, description, instruction

#### `.env`
- **Purpose**: Stores sensitive configuration like API keys
- **Contents**: Environment variables (e.g., `GOOGLE_API_KEY=xxx`)
- **Security**: Never commit this file to version control
- **Location**: Must be in the `greeting_agent/` directory

---

## 🔧 Agent Components Explained

### 1. Name
```python
name="greeting_agent"
```
- **Definition**: Unique identifier for your agent
- **Used For**: Logging, debugging, multi-agent coordination
- **Best Practice**: Use lowercase with underscores (snake_case)
- **Examples**: `customer_support`, `email_writer`, `code_assistant`

### 2. Model
```python
model="gemini-2.0-flash"
```
- **Definition**: Specifies which LLM powers the agent
- **Options**:
  - `gemini-2.0-flash` - Fast, cost-effective (recommended for most cases)
  - `gemini-2.0-pro` - More powerful reasoning for complex tasks
  - `gemini-2.0-pro-exp` - Experimental features
- **Trade-offs**: More powerful = slower + more expensive
- **Documentation**: https://ai.google.dev/gemini-api/docs/models

### 3. Description
```python
description="Greeting agent"
```
- **Definition**: Brief summary of what the agent does
- **Used For**: Agent discovery, routing in multi-agent systems
- **Best Practice**: One sentence, focus on purpose
- **Example**: "Handles customer refund requests and processes returns"

### 4. Instruction
```python
instruction="""
You are a helpful assistant that greets the user. 
Ask for the user's name and greet them by name.
"""
```
- **Definition**: The most critical parameter that defines agent behavior
- **Used For**: Shaping personality, defining tasks, setting constraints
- **Think of it as**: The agent's job description and training manual
- **Should Include**:
  - **Role/Identity**: Who the agent is (e.g., "You are a customer service rep")
  - **Task**: What the agent should do (e.g., "Help users with orders")
  - **Behavior**: How to act (e.g., "Be polite and professional")
  - **Constraints**: What NOT to do (e.g., "Don't share sensitive data")
  - **Format**: How to structure responses (e.g., "Use bullet points")

---

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.9 or higher
- Google AI API key (get from https://aistudio.google.com/apikey)
- Virtual environment activated

### Step 1: Navigate to Directory
```bash
cd agent-development-kit-crash-course/1-basic-agent
```

### Step 2: Activate Virtual Environment
```bash
# macOS/Linux
source ../../adk/bin/activate

# Windows CMD
../../adk/Scripts/activate.bat

# Windows PowerShell
../../adk/Scripts/Activate.ps1
```

### Step 3: Configure API Key
Create `.env` file in `greeting_agent/` directory:
```bash
cd greeting_agent
echo "GOOGLE_API_KEY=your_actual_api_key_here" > .env
cd ..
```

Or manually create `greeting_agent/.env` with:
```
GOOGLE_API_KEY=your_api_key_here
```

### Step 4: Run the Agent
```bash
adk web
```

### Step 5: Test in Browser
1. Open http://localhost:8000
2. Select "greeting_agent" from dropdown
3. Type a message and chat!

---

## 💻 ADK Commands

### `adk web`
- **Purpose**: Launches interactive web UI
- **Use When**: Testing agents with chat interface
- **Access**: Open browser to http://localhost:8000
- **Run From**: Parent directory (1-basic-agent)
- **Stop**: Press Ctrl+C

### `adk run [agent_name]`
- **Purpose**: Runs agent in terminal
- **Use When**: Quick testing without web UI
- **Example**: `adk run greeting_agent`
- **Interactive**: Type messages directly in terminal

### `adk api_server`
- **Purpose**: Starts FastAPI server
- **Use When**: Testing API requests, integrations
- **Access**: Make HTTP requests to the server
- **Documentation**: Auto-generated at /docs endpoint

---

## 🧪 Example Interactions

### Example 1: Basic Greeting
```
User: Hello!
Agent: Hello! I'm here to greet you properly. What's your name?

User: My name is Alice
Agent: Hello Alice! It's wonderful to meet you. How can I help you today?
```

### Example 2: Direct Name Introduction
```
User: Hi, I'm Bob
Agent: Hello Bob! It's great to meet you! Welcome!
```

### Example 3: Multilingual Inquiry
```
User: How do you say hello in Spanish?
Agent: In Spanish, you say "Hola" for hello! It's a warm and friendly greeting.
```

---

## 🎯 Key Concepts

### Agents vs Traditional Programs

| Aspect | Traditional Program | LLM Agent |
|--------|-------------------|-----------|
| **Behavior** | Fixed, deterministic | Dynamic, adaptive |
| **Input Handling** | Rigid patterns | Natural language |
| **Decision Making** | Pre-programmed logic | AI reasoning |
| **Output** | Same every time | Can vary |
| **Flexibility** | Low | High |
| **Speed** | Very fast | Slightly slower (API) |

### When to Use Agents
- ✅ Natural language understanding needed
- ✅ Flexible, conversational interactions
- ✅ Tasks requiring reasoning/judgment
- ✅ Handling varied, unpredictable inputs

### When NOT to Use Agents
- ❌ Need 100% predictable output
- ❌ Performance critical (microseconds matter)
- ❌ Simple, fixed logic
- ❌ No natural language needed

### How Agents Work
1. **Receive Input**: User sends message
2. **Understand Context**: Agent analyzes message + conversation history
3. **Reason**: LLM determines best response approach
4. **Generate**: Creates appropriate response
5. **Return**: Sends response to user

---

## ⚙️ Configuration Details

### Environment Variables
Located in `greeting_agent/.env`:

```bash
# Required: Your Google AI API key
GOOGLE_API_KEY=AIzaSy...

# Optional: Other configurations
# MODEL_NAME=gemini-2.0-flash
# TEMPERATURE=0.7
# MAX_TOKENS=1000
```

### API Key Security
- ✅ Store in `.env` file
- ✅ Add `.env` to `.gitignore`
- ✅ Use `.env.example` for documentation
- ❌ Never commit API keys to git
- ❌ Never hardcode keys in code
- ❌ Never share keys publicly

---

## 🔍 Troubleshooting

### Issue: Agent doesn't appear in dropdown
**Symptoms**: When running `adk web`, agent not listed

**Solutions**:
1. Verify you're in parent directory: `pwd` should show `1-basic-agent`
2. Check `__init__.py` contains: `from . import agent`
3. Verify `agent.py` defines `root_agent` variable
4. Restart `adk web` server (Ctrl+C, then restart)

### Issue: API Key Error
**Symptoms**: "API key not found" or "Invalid API key"

**Solutions**:
1. Verify `.env` file exists in `greeting_agent/` directory
2. Check format: `GOOGLE_API_KEY=your_key` (no quotes, no spaces)
3. Verify key is valid at https://aistudio.google.com/apikey
4. Make sure environment is activated

### Issue: Module Not Found
**Symptoms**: ImportError or ModuleNotFoundError

**Solutions**:
1. Activate virtual environment
2. Install dependencies: `pip install -r ../requirements.txt`
3. Verify Python version: `python --version` (need 3.9+)

### Issue: Connection Refused
**Symptoms**: Can't access http://localhost:8000

**Solutions**:
1. Check if `adk web` is running
2. Look for error messages in terminal
3. Try different port: `adk web --port 8080`
4. Check firewall settings

---

## 📖 Best Practices

### Writing Instructions
1. **Be Specific**: Clear, detailed instructions work best
2. **Define Role**: Start with "You are a..." to set identity
3. **Set Boundaries**: Explicitly state what NOT to do
4. **Include Examples**: Show desired behavior
5. **Test & Iterate**: Refine based on actual interactions

### Example: Good vs Bad Instructions

❌ **Bad** (Too Vague):
```python
instruction="Help users"
```

✅ **Good** (Clear & Specific):
```python
instruction="""
You are a friendly customer service representative for an online bookstore.
Help users find books, track orders, and answer questions about our policies.
Be polite, patient, and ask clarifying questions when needed.
If you don't know something, admit it rather than guessing.
"""
```

### Agent Naming Conventions
- ✅ `customer_support_agent` - Clear, descriptive
- ✅ `email_writer` - Concise, action-oriented
- ✅ `code_reviewer` - Purpose obvious
- ❌ `agent1` - Not descriptive
- ❌ `MyAgent` - Wrong case (use snake_case)
- ❌ `super_awesome_agent` - Not professional

---

## 🎓 Learning Path

### You Are Here: Basic Agent
**Concepts Learned**:
- ✅ Creating an agent
- ✅ Agent structure requirements
- ✅ Basic configuration (name, model, instruction)
- ✅ Running with ADK commands

### Next Steps:
1. **Example 2: Tool Agent** - Learn to give agents capabilities (call functions, APIs)
2. **Example 3: LiteLLM Agent** - Use different LLM providers
3. **Example 4: Structured Outputs** - Get predictable, typed data from agents
4. **Example 5: Sessions & State** - Maintain context across conversations
5. **Example 6: Persistent Storage** - Store and retrieve data across sessions

---

## 📚 Additional Resources

### Documentation
- [ADK Official Docs](https://google.adk.dev)
- [Gemini Models Guide](../GEMINI_MODELS.md)
- [Google AI Studio](https://aistudio.google.com)

### API References
- [Gemini API Docs](https://ai.google.dev/gemini-api/docs)
- [Model Information](https://ai.google.dev/gemini-api/docs/models)

### Community
- [GitHub Repository](https://github.com/google/adk)
- [Issue Tracker](https://github.com/google/adk/issues)

---

## 🎯 Quick Reference

### Essential Commands
```bash
# Activate environment
source ../../adk/bin/activate

# Run web UI
adk web

# Run in terminal
adk run greeting_agent

# Start API server
adk api_server
```

### Required File Structure
```
parent_folder/
    agent_folder/
        __init__.py       # from . import agent
        agent.py          # defines root_agent
        .env              # GOOGLE_API_KEY=xxx
```

### Minimal Agent Code
```python
from google.adk.agents import Agent

root_agent = Agent(
    name="my_agent",
    model="gemini-2.0-flash",
    instruction="Your instruction here"
)
```

---

## ✅ Checklist

Before running your agent, verify:
- [ ] Virtual environment activated
- [ ] `.env` file created with valid API key
- [ ] `__init__.py` imports agent module
- [ ] `agent.py` defines `root_agent`
- [ ] Running `adk web` from parent directory
- [ ] Browser can access localhost:8000

---

## 💡 Tips & Tricks

### Tip 1: Experiment with Instructions
The easiest way to change agent behavior is modifying the `instruction` parameter. Try different personalities, tones, and tasks!

### Tip 2: Start Simple
Begin with basic instructions and add complexity gradually. Test each change to understand its impact.

### Tip 3: Use Examples in Instructions
Show the agent how you want it to behave by including example interactions in your instructions.

### Tip 4: Monitor Logs
Watch the terminal running `adk web` for error messages and debugging information.

### Tip 5: Test Edge Cases
Try unusual inputs to see how your agent handles unexpected scenarios.

---

## 🎉 You've Completed Basic Agent!

**What You've Learned**:
- How to structure an ADK agent
- Agent components and their purposes
- Running and testing agents
- Basic troubleshooting

**Ready for More?**
Continue to Example 2 (Tool Agent) to learn how to give your agents real capabilities beyond conversation!

---

*Last Updated: October 2025*
*ADK Version: 1.15.1*
