# Teacher Insights Dashboard

## Run Locally
pip install -r requirements.txt
python app.py

## Deployment (Render)
Build Command:
pip install -r requirements.txt

Start Command:
gunicorn app:app

## Features
- Teacher activity summary
- Weekly activity trends (Chart.js)
- Duplicate handling via UNIQUE constraint
- REST API endpoints
