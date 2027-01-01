# Multi-Agent AI Customer Support & Operations System

A customer support app where cooperating agents classify each query, detect sentiment, retrieve knowledge and either send a pre-approved answer or escalate to a human who approves the reply.

**Live demo:** https://multi-agent-customer-support-operations-system-ecya3vkvbh3uprz.streamlit.app/

## Features
- Groq-powered classification and sentiment analysis, validated with Pydantic, with rule-based fallbacks
- Business rules: high priority, complaints, payment disputes and security issues are escalated
- Retrieval (TF-IDF) over a Markdown knowledge base to ground employee reply drafts
- Human approval: the AI drafts, an employee approves or rejects
- Password-protected employee dashboard and ticket status lookup
- Customers receive pre-approved answers; the model only selects the topic

## Architecture
```mermaid
flowchart TD
    U[Customer query] --> UI[Streamlit UI]
    UI --> S[Supervisor Agent]
    S --> C[Classification Agent]
    C --> V[Pydantic validation and business rules]
    V --> S
    S --> M[Sentiment and Priority Agent]
    M --> S
    S --> K[Knowledge Agent: TF-IDF]
    K --> S
    S --> D{Escalate?}
    D -->|No| R[Resolution Agent: picks an approved answer]
    D -->|Yes| E[Escalation Agent]
    E --> DR[Resolution Agent writes a draft]
    R --> T[(SQLite ticket store)]
    DR --> T
    T --> UI
    T <--> H[Employee Dashboard: approve or reject]
    C -.-> G[Groq API]
    M -.-> G
    R -.-> G
    DR -.-> G
```

Classification, Sentiment and Resolution use the language model. Resolution only selects a topic for customer answers; free text is written only in drafts that an employee reviews. Supervisor, Knowledge and Escalation are deterministic Python.

## Technology Stack
Python, Groq, Pydantic, Streamlit, SQLite, Pytest

## Project Structure
```
main.py            Customer interface
pages/             Employee dashboard
app/agents/        Supervisor and agents
app/core/          Configuration and business rules
app/services/      LLM, knowledge and ticket storage
app/models/        Pydantic models
app/data/          Knowledge base
tests/             Automated tests
docs/              SRS and screenshots
```

## Installation and Configuration
```bash
pip install -r requirements.txt
cp .env.example .env
```
Set `GROQ_API_KEY` and `DASHBOARD_PASSWORD` in `.env`. `GROQ_MODEL` is optional. Never commit `.env`.

## Run
```bash
python -m streamlit run main.py
```

## Testing
```bash
python -m pytest
```
The tests use fake language models, so they need no real API calls. The Streamlit pages and the live Groq integration are checked manually.

## Deployment (Streamlit Community Cloud)
1. Push the repository to GitHub.
2. On share.streamlit.io create an app with branch `main` and file `main.py`.
3. Under Settings, Secrets add:
```toml
GROQ_API_KEY = "your_key"
DASHBOARD_PASSWORD = "your_password"
```
4. Reboot the app after updates if old behaviour remains.

## Screenshots
| Resolved query | Escalated query |
|---|---|
| ![Resolved](docs/screenshots/resolution.png) | ![Escalated](docs/screenshots/escalation.png) |

| Employee dashboard | Approved reply |
|---|---|
| ![Dashboard](docs/screenshots/dashboard.png) | ![Status](docs/screenshots/ticket_status.png) |

## Limitations
- Tickets in SQLite can be lost when the hosted app restarts
- TF-IDF matches words, not meaning
- One shared dashboard password; no user accounts or rate limiting
- Anyone who has a ticket ID can see its status and approved reply
- Prompt injection is not fully prevented
- No access to real orders or payments

## Future Improvements
Embedding-based retrieval, a hosted database, staff accounts, notifications and more languages.

See the [Software Requirements Specification](docs/SRS.md).
