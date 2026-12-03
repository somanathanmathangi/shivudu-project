# Shiva AI

## Run locally
```
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env    # then put your real key in .env
uvicorn main:app --reload
```
Open http://127.0.0.1:8000

## Deploy (Render)
1. Push to GitHub (`.env` is git-ignored).
2. Render > New > Blueprint (uses render.yaml) > add ANTHROPIC_API_KEY.
3. Settings > Custom Domains to attach your own domain (e.g. shivaai.com).
