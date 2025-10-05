# 3-LiteLLM-Agent: Documentation

## Overview

LiteLLM allows ADK agents to use 100+ different LLM providers (OpenAI, Anthropic, Meta, Mistral, etc.) through a unified interface, giving you flexibility to choose models based on cost, performance, or capabilities.

---

## 📚 Key Definitions

| Term | Definition |
|------|------------|
| **LiteLLM** | Python library providing unified API for 100+ LLM providers |
| **OpenRouter** | Service that provides access to multiple LLM providers through one API |
| **Model-Agnostic** | ADK can work with any LLM provider, not just Google's Gemini |
| **Provider** | Company offering LLM services (OpenAI, Anthropic, Google, etc.) |
| **LiteLlm Adapter** | ADK's interface to connect LiteLLM models to agents |

---

## 📁 Project Structure

```
3-litellm-agent/
    └── dad_joke_agent/
        ├── __init__.py          # from . import agent
        ├── agent.py             # uses LiteLlm model adapter
        └── .env                 # OPENROUTER_API_KEY=xxx
```

**Key Difference**: Using `LiteLlm` model adapter instead of direct Gemini model string.

---

## 🎯 Why Use LiteLLM?

| Benefit | Description |
|---------|-------------|
| **Provider Flexibility** | Switch between OpenAI, Anthropic, Claude, etc. without code changes |
| **Cost Optimization** | Choose most cost-effective model for your use case |
| **Model Exploration** | Experiment with different models to find best performance |
| **Future-Proofing** | Adopt new models quickly without major refactoring |

---

## ⚠️ Important Limitations

When using non-Google models (OpenAI, Anthropic, etc.) with ADK:

| What's NOT Available | What IS Available |
|---------------------|-------------------|
| ❌ Google Search | ✅ Custom function tools |
| ❌ Code Execution | ✅ Any custom Python functions |
| ❌ Vertex AI Search | ✅ API integrations |

**Why?**: Google's built-in tools are designed specifically for Google's models and infrastructure.

**Workaround**: Create custom tools for web search (e.g., using Tavily, SerpAPI) or other needs.

---

## 🔧 Basic Usage

### Standard Gemini Agent (Example 1)
```python
from google.adk.agents import Agent

root_agent = Agent(
    name="agent",
    model="gemini-2.0-flash",  # Direct model string
    instruction="Help users"
)
```

### LiteLLM Agent (Example 3)
```python
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
import os

# Create LiteLLM model adapter
model = LiteLlm(
    model="openrouter/openai/gpt-4.1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

root_agent = Agent(
    name="agent",
    model=model,  # Use LiteLlm adapter
    instruction="Help users"
)
```

---

## 💻 Model Options

### Available Through OpenRouter

```python
# Anthropic Claude 3.5 Sonnet
model = LiteLlm(
    model="openrouter/anthropic/claude-3-5-sonnet",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# OpenAI GPT-4o
model = LiteLlm(
    model="openrouter/openai/gpt-4o",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# Meta Llama 3 70B
model = LiteLlm(
    model="openrouter/meta-llama/meta-llama-3-70b-instruct",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# Mistral Large
model = LiteLlm(
    model="openrouter/mistral/mistral-large-latest",
    api_key=os.getenv("OPENROUTER_API_KEY")
)
```

### Direct Provider Access

```python
# OpenAI directly (no OpenRouter)
model = LiteLlm(
    model="gpt-4o",
    api_key=os.getenv("OPENAI_API_KEY")
)

# Anthropic directly
model = LiteLlm(
    model="claude-3-5-sonnet-20241022",
    api_key=os.getenv("ANTHROPIC_API_KEY")
)
```

**Format**: `"openrouter/{provider}/{model-name}"` for OpenRouter, or direct model name for provider APIs.

---

## 🚀 Quick Start

```bash
# 1. Get OpenRouter API Key
# Visit https://openrouter.ai/keys and create account + key

# 2. Navigate and activate environment
cd agent-development-kit-crash-course/3-litellm-agent
source ../../adk/bin/activate  # or Windows: ../../adk/Scripts/activate

# 3. Configure API key
echo "OPENROUTER_API_KEY=your_key" > dad_joke_agent/.env

# 4. Run
adk web

# 5. Open http://localhost:8000
# Select "dad_joke_agent" and try: "Tell me a dad joke"
```

---

## 📖 Complete Example

```python
import os
import random
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

# Configure LiteLLM model
model = LiteLlm(
    model="openrouter/openai/gpt-4.1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# Custom tool (works with non-Google models!)
def get_dad_joke() -> dict:
    """Get a random dad joke"""
    jokes = [
        "Why did the chicken cross the road? To get to the other side!",
        "What do you call a belt made of watches? A waist of time.",
        "What do you call fake spaghetti? An impasta!"
    ]
    return {"joke": random.choice(jokes)}

# Create agent with LiteLLM model
root_agent = Agent(
    name="dad_joke_agent",
    model=model,  # Use LiteLlm adapter
    description="Dad joke agent powered by GPT-4",
    instruction="""
    You are a helpful assistant that tells dad jokes.
    Use the get_dad_joke tool to fetch jokes.
    """,
    tools=[get_dad_joke]
)
```

---

## 🔍 Troubleshooting

| Issue | Solution |
|-------|----------|
| **Import error for LiteLlm** | `pip install litellm` or check venv activation |
| **API key error** | Verify `.env` has `OPENROUTER_API_KEY=xxx` or correct provider key |
| **Model not found** | Check model name format at [OpenRouter models](https://openrouter.ai/models) |
| **Can't use Google Search** | Expected! Use custom tools or different provider search tools |
| **Rate limiting** | OpenRouter/provider limits - check your plan or add delays |
| **Agent not in dropdown** | Run from parent dir; check `__init__.py`; restart `adk web` |

---

## 📊 Choosing a Model

### By Use Case

| Use Case | Recommended Model | Why |
|----------|------------------|-----|
| **Complex reasoning** | Claude 3.5 Sonnet | Best reasoning, analysis |
| **Code generation** | GPT-4o | Excellent coding capabilities |
| **Cost-effective** | Llama 3 70B | Good performance, lower cost |
| **Fast responses** | Gemini 2.0 Flash | Very fast, efficient |
| **Long context** | Claude 3 Opus | 200K+ token context |

### By Provider

| Provider | Models | Strengths |
|----------|--------|-----------|
| **OpenAI** | GPT-4o, GPT-4 Turbo | Versatile, well-tested |
| **Anthropic** | Claude 3.5 Sonnet, Opus | Reasoning, safety |
| **Google** | Gemini 2.0 Pro/Flash | Speed, multimodal |
| **Meta** | Llama 3 | Open-source, cost-effective |
| **Mistral** | Mistral Large | European option, efficient |

---

## 🎓 Migration Guide

### From Gemini to LiteLLM

**Before (Gemini)**:
```python
from google.adk.agents import Agent

root_agent = Agent(
    name="agent",
    model="gemini-2.0-flash",
    instruction="Help users"
)
```

**After (LiteLLM)**:
```python
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
import os

model = LiteLlm(
    model="openrouter/openai/gpt-4o",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

root_agent = Agent(
    name="agent",
    model=model,  # Changed
    instruction="Help users"
)
```

**Changes Needed**:
1. Import `LiteLlm` from `google.adk.models.lite_llm`
2. Create `LiteLlm` instance with model name and API key
3. Pass `LiteLlm` instance to `model` parameter
4. Add API key to `.env` file
5. Remove Google built-in tools (if any)

---

## ✅ Quick Reference

```python
# Import
from google.adk.models.lite_llm import LiteLlm
import os

# Create LiteLLM adapter
model = LiteLlm(
    model="openrouter/{provider}/{model}",  # or direct: "gpt-4o"
    api_key=os.getenv("API_KEY_NAME")
)

# Use in agent
root_agent = Agent(
    name="agent",
    model=model,  # Pass LiteLlm instance
    instruction="...",
    tools=[custom_tools_only]  # No Google built-in tools
)
```

**Environment Variables**:
- OpenRouter: `OPENROUTER_API_KEY`
- OpenAI: `OPENAI_API_KEY`
- Anthropic: `ANTHROPIC_API_KEY`

**Commands**: `adk web` | `adk run dad_joke_agent` | `adk api_server`

---

## 🎯 Best Practices

**DO's** ✅:
- Store API keys in `.env` files
- Test with different models to find best fit
- Use OpenRouter for easy provider switching
- Create custom tools for needed capabilities
- Check provider rate limits and costs

**DON'Ts** ❌:
- Don't hardcode API keys in code
- Don't try to use Google built-in tools with non-Google models
- Don't assume all models have same capabilities
- Don't forget to handle model-specific errors
- Don't skip testing with your target model

---

## 🎓 Next Steps

**Learned**: LiteLLM integration, multi-provider support, model flexibility, limitations

**Next**: Example 4 (Structured Outputs), Example 5 (Sessions), Example 7 (Multi-Agent)

**Resources**: 
- [LiteLLM Docs](https://docs.litellm.ai/docs/)
- [OpenRouter Models](https://openrouter.ai/models)
- [ADK LiteLLM Guide](https://google.github.io/adk-docs/tutorials/agent-team/#step-2-going-multi-model-with-litellm-optional)

---

*ADK v1.15.1*
