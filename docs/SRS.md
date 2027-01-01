# Software Requirements Specification
## Multi-Agent AI Customer Support & Operations System (Version 1)

## 1. Introduction
This document defines the requirements of a web application that handles customer support queries with cooperating agents and human oversight.

## 2. Objectives
- Classify queries and detect urgency and sentiment
- Answer safe questions with pre-approved text
- Route serious issues to a human who approves the reply

## 3. Scope
Included: text queries, classification, sentiment, retrieval, escalation, approval, dashboard, ticket status.
Excluded: real order or payment systems, user accounts, email or chat notifications, voice.

## 4. Functional Requirements
| ID | The system shall |
|---|---|
| FR1 | accept a customer query of up to 1000 characters and reject an empty one |
| FR2 | assign a category (order, billing, technical, general, complaint) and priority |
| FR3 | detect sentiment (positive, neutral, negative) |
| FR4 | use rule-based fallbacks when AI classification or sentiment analysis fails |
| FR5 | escalate high priority, complaints, payment disputes, security issues and AI escalation requests |
| FR6 | retrieve up to two relevant knowledge sections for employee reply drafts |
| FR7 | answer non-escalated queries with pre-approved text chosen by topic, or mark the ticket open if AI is unavailable |
| FR8 | prepare a draft reply for escalated tickets, hidden from the customer until approved |
| FR9 | let an authenticated employee edit, approve or reject a pending ticket once |
| FR10 | store tickets and let a customer check status by ticket ID |

## 5. Non-Functional Requirements
- Security: secrets come from environment or Streamlit secrets and are not committed
- Reliability: AI failures do not stop ticket creation
- Maintainability: agents, business rules, services, models and interface are separate modules
- Usability: the interface works in desktop and mobile browsers
- Testability: tests run without real AI calls

## 6. System Architecture
The architecture diagram is in the [README](../README.md#architecture). The interface calls the Supervisor, which coordinates the agents and returns one result that is validated as a ticket and stored in SQLite.

## 7. Agent Responsibilities
| Agent | Responsibility | Method |
|---|---|---|
| Supervisor | orchestration and final status | Python |
| Classification | category, priority, escalation flag | Groq, rule fallback |
| Sentiment and Priority | mood and urgency; the higher priority wins | Groq, rule fallback |
| Knowledge | find relevant sections | TF-IDF |
| Resolution | picks an approved answer; writes drafts | Groq |
| Escalation | escalation decision and customer notice | Python |

## 8. User Workflows
**Customer, safe query:** submit, receive an answer with a ticket ID.
**Customer, serious query:** submit, save the ticket ID, check status later.
**Employee:** open dashboard, enter password, review the draft, edit, approve or reject.
A rejected ticket stays escalated and must be handled outside the application.

## 9. Technical Requirements
Python 3.12 or newer, packages in `requirements.txt`, a Groq API key, internet access and a modern browser.

## 10. Limitations
See [README limitations](../README.md#limitations).
