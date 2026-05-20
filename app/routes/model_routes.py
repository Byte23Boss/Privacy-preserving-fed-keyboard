from flask import Blueprint, current_app

from app.models.global_model_model import GlobalModel
from app.model_loader import latest_global_model
from app.tasks.aggregation_tasks import aggregate_models
from serializer import GlobalModelSchema


model_bp = Blueprint("model_routes", __name__, url_prefix="/models")


@model_bp.route("/global", methods=["GET"])
def get_global_model():
    record = GlobalModel.query.order_by(GlobalModel.version.desc()).first()
    if not record:
        payload = latest_global_model(current_app.config["MODEL_STORAGE_PATH"])
        if not payload:
            return {"message": "no global model available"}, 404
        return payload, 200
    return GlobalModelSchema().dump(record), 200


@model_bp.route("/aggregate", methods=["POST"])
def start_aggregation():
    task = aggregate_models.delay()
    return {"task_id": task.id}, 202
