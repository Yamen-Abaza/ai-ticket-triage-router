# AI Support Ticket Triage & Priority Router

An open-source triage toolkit that classifies incoming customer support tickets by intent, urgency, and sentiment, and routes high-priority issues to the right queue.

## Features
- **Automated Intent & Urgency Tagging:** Categorizes tickets into billing, technical bugs, shipping delays, feature requests, or general inquiries.
- **Priority Scoring Rules:** Flags urgent incidents (such as payment failures or service outages) for immediate escalation.
- **Structured Routing Payload:** Outputs clean JSON objects ready to connect with helpdesks, webhooks, or automation pipelines.
- **Configurable Severity Thresholds:** Easy-to-adjust rules so teams can tune routing behavior without rewriting core logic.

## Repository Structure
- `prompts/triage_classifier.md` — System prompt and classification rubric for ticket evaluation.
- `schemas/ticket_routing.json` — Standardized JSON output schema for routed tickets.
- `scripts/route_ticket.py` — Lightweight Python script to validate and prioritize ticket payloads.

## Quick Start
1. Clone the repository:
   ```bash
   git clone [https://github.com/Yamen-Abaza/ai-ticket-triage-router.git](https://github.com/YOUR_USERNAME/ai-ticket-triage-router.git)
