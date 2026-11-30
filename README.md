# LangGraph Cafe Barista ☕

A step-by-step LangGraph tutorial that builds a cafe barista, from a simple graph up to a tool-calling agent.

| Graph | File | What it shows |
|---|---|---|
| `0_graph` | `modules/0_barista.py` | A single-node StateGraph |
| `1_graph` | `modules/1_barista.py` | Conditional edges (hot vs. iced drink) |
| `2_graph` | `modules/2_barista.py` | Calling an LLM (gpt-4o-mini) with tools bound |
| `3_graph` | `modules/3_barista_agent.py` | A tool-calling agent (menu, prices, totals, discounts) |

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then add your OPENAI_API_KEY (LangSmith keys are optional)
```

## Run

```bash
langgraph dev
```

This opens LangGraph Studio, where you can pick any of the four graphs from `langgraph.json`.
