from app.celery_app import celery
from app.services.aggregation_service import run_aggregation


@celery.task(name="app.tasks.aggregation_tasks.aggregate_models")
def aggregate_models():
    run_aggregation()
