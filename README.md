# Multi-Agent Customer Support System (V1)

An AI customer support app that classifies each query, answers safe questions and escalates serious ones to human support.

## Features
- Classification with Groq AI, with a rule-based fallback
- Answers based on a small Markdown knowledge base
- Escalation of high priority issues and complaints
- Off-topic questions are declined
- Structured data with Pydantic, Streamlit UI, 14 tests

## Architecture
```mermaid
flowchart TD
    U[Customer query] --> S[Supervisor Agent]
    S --> C[Classification Agent]
    C --> D{Escalate?}
    D -->|Yes| E[Escalation Agent]
    D -->|No| R[Resolution Agent]
    E --> O[Ticket shown in UI]
    R --> O
```

## Tech Stack
Python, Groq, Pydantic, Streamlit, Pytest

## Run Locally
```bash
pip install -r requirements.txt
cp .env.example .env   # add your GROQ_API_KEY
python -m streamlit run main.py
```

## Tests
```bash
python -m pytest
```

## Limitations
- Tickets are not saved
- No access to real orders or payments

## Planned for V2
- RAG, sentiment analysis, employee dashboard, human approval
