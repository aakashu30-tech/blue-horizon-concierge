# Blue Horizon: AI Concierge for Luxury Hotels
 
An AI-powered concierge system integrating NL2SQL booking,
vector-based FAQ search, and real-time data from
Neon PostgreSQL and Redis.
 
## Tech Stack
- FastAPI · LlamaIndex · OpenAI · Streamlit
- Neon PostgreSQL · Redis · Poetry · Docker
 
## Quick Start
```bash
git clone git@github.com:YOUR_USERNAME/blue-horizon-concierge.git
cd blue-horizon-concierge
cp .env.example .env    # Fill in your credentials
poetry install
poetry run python run_concierge.py
