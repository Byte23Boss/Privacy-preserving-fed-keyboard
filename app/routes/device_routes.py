from flask import Blueprint, request

from app.services.model_service import register_device, store_update
from serializer import DeviceSchema, ModelUpdateSchema


device_bp = Blueprint("device_routes", __name__, url_prefix="/devices")


@device_bp.route("/register", methods=["POST"])
def register_device_route():
    payload = request.get_json(silent=True) or {}
    device_id = payload.get("device_id")
    if not device_id:
        return {"error": "device_id required"}, 400
    device = register_device(device_id, payload.get("metadata"))
    return DeviceSchema().dump(device), 201


@device_bp.route("/<device_id>/updates", methods=["POST"])
def submit_update(device_id):
    payload = request.get_json(silent=True) or {}
    if not payload:
        return {"error": "payload required"}, 400
    update = store_update(device_id, payload)
    return ModelUpdateSchema().dump(update), 201
