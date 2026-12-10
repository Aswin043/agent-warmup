
# Agent Warmup

A hands-on exploration of AI agent engineering, progressing from basic LLM interactions to a multi-step, web-enabled research agent using Google Gemini and Tavily.

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?logo=google)
![Pydantic](https://img.shields.io/badge/Pydantic-Validation-E92063)
![Tavily](https://img.shields.io/badge/Tavily-Web_Search-green)

## Features

- LLM integration with Google Gemini
- Structured outputs using Pydantic
- Manual function calling and tool execution
- Multi-step agent orchestration
- Real-time web search using Tavily
- Source tracking and citation checking
- Retry logic and execution limits

## Project Structure

| File | Description |
|------|-------------|
| `ex1.py` | Basic LLM interaction |
| `ex2.py` | Structured outputs and research planning |
| `ex3.py` | Manual function calling |
| `ex4.py` | Multi-step agent execution |
| `final-agent.py` | Web-enabled research agent |

## Agent Workflow

```mermaid
flowchart LR
    A[User Query] --> B[Gemini]
    B --> C[Tool Execution]
    C --> D[Web Search]
    D --> B
    B --> E[Answer with Citations]
```

## Tech Stack

Python · Google Gemini · Pydantic · Tavily · uv

## Purpose

Built to explore the fundamentals of agentic AI, tool calling, information retrieval and evidence-grounded research without relying on high-level agent frameworks.

---

