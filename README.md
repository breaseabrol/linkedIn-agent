# LinkedIn Content Creation Agentic Loop

Drafts and refines LinkedIn posts with a bounded writer-critic loop (LangGraph + Groq).

## Setup
    python3 -m venv .venv && source .venv/bin/activate
    pip install -e ".[dev]"
    cp .env.example .env   # add your GROQ_API_KEY
    pytest
    python -m linkedin_agent.main "What I learned writing regression tests"

## Status
- [ ] Writer-critic loop
- [ ] Human approval and persistence
- [ ] LinkedIn publishing
- [ ] Research and memory
- [ ] Evaluation