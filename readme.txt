Federated Keyboard Backend
==========================

A federated learning backend for keyboard prediction models.

Setup
-----
1. Create virtual environment:
   python -m venv venv

2. Activate it:
   venv\Scripts\activate

3. Install dependencies:
   pip install -r requirements.txt

4. Copy .env.example to .env and adjust values.

5. Run the app:
   python run.py

Environment Variables
---------------------
See .env.example for all required variables.

Services
--------
- Flask app on port 5000
- Redis (required for Celery)
- Celery worker for async tasks

Project Structure
-----------------
app/          - Main application package
  routes/     - API endpoints
  models/     - Database models
  services/   - Business logic
  tasks/      - Celery async tasks
  ml/         - Machine learning modules
  utils/      - Utility functions
migrations/   - Database migrations
scripts/      - Utility scripts
docker/       - Docker configuration
