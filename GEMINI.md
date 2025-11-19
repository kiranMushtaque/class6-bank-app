# Secure Bank Transfer System - Q4 Class06

## Tech Stack
- FastAPI + SQLAlchemy + PostgreSQL (Backend)
- Streamlit (Frontend)
- GEMINI-CLI Powered

## Features Completed
- /authenticate → Login + balance show
- /deposit → Add money
- /bank-transfer → Real transfer between users
- Persistent database (PostgreSQL)
- Beautiful Streamlit UI

## Pre-seeded Users
- Alice → 1234
- Bob → 5678
- Ahmed → 0000
- Sara → 9999

## How to Run
1. `cd backend && python seed.py` (first time only)
2. `uvicorn backend.main:app --reload`
3. New terminal → `streamlit run frontend/app.py`