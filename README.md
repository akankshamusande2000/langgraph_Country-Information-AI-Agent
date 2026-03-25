# Country Information AI Agent 🌍

An AI agent built with **LangGraph** and **Google Gemini** that provides detailed information about countries using the public **REST Countries API**.

## 🚀 Features
- **Intent Extraction**: Identifies the country and specific fields (population, currency, etc.) from natural language queries.
- **Real-time Data Fetching**: Retrieves structured data from `https://restcountries.com/v3.1/name/{country}`.
- **Answer Synthesis**: Generates grounded, human-readable answers based on the retrieved API data.
- **Production-Ready Structure**: Built with separation of concerns and error handling.

## 🛠️ Technology Stack
- **LangGraph**: Orchestrates the agent workflow (Start -> Intent -> Tool -> Synthesis -> End).
- **LangChain**: Interfaces with LLMs and structured tool outputs.
- **Google Gemini 1.5 Flash**: High-performance LLM for reasoning and synthesis.
- **REST Countries API**: Source of truth for world country data.

## 🏗️ Architecture & Design Decisions
The agent is designed as a directed graph where each node represents a specific business logic step:

1. **`node_extract_intent`**: Uses structured output from Gemini to transform a user query into parameters (country name and requested fields).
2. **`node_call_tool`**: Fetches raw data from the external API. This decoupling allows us to handle API failures or rate limits independently of the synthesis logic.
3. **`node_synthesize_answer`**: Merges the user's intent with the raw API data to produce a concise, grounded response.

**Key Design Decisions:**
- **State Management**: Using `TypedDict` for the agent state ensures type safety and traceability across nodes.
- **Modular Components**: The tools, nodes, and graph are in separate modules, making them easy to test and maintain.
- **Production Readiness**: We use structured data extraction (Pydantic) to minimize the variability of the tool invocation.

## 📦 Getting Started

### 1. Prerequisites
- Python 3.9+
- A [Google AI API Key](https://aistudio.google.com/app/apikey) (Gemini API)

### 2. Installation
```bash
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file from the example:
```bash
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY
```

### 4. Running the Agent
```bash
python main.py
```

## 🧪 Testing
We have included automated tests to ensure the tool functions correctly:
```bash
python -m unittest tests/test_tools.py
```

## 📈 Production Roadmap & Limitations
- **Scaling**: For enterprise usage, we could add caching (e.g., Redis) or a rate-limiter for API calls.
- **Multi-Country Support**: Currently designed for single-country queries; can be expanded for comparisons (e.g., "Which is larger, France or Germany?").
- **Language Support**: The agent works best in English, though it can be adapted for multi-lingual use.
- **Error Handling**: Currently gracefully handles missing countries and API timeouts.

---
*Created as part of the Country Information AI Agent Assignment.*
