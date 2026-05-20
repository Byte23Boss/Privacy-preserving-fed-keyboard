from datetime import datetime

from app.celery_app import celery
from app.db import db
from app.models.device_model import Device
from app.models.model_update_model import ModelUpdate


def register_device(device_id, metadata=None):
    metadata = metadata or {}
    device = Device.query.filter_by(device_id=device_id).first()
    if device:
        device.device_metadata = metadata
        device.last_seen = datetime.utcnow()
    else:
        device = Device(device_id=device_id, device_metadata=metadata)
        db.session.add(device)
    db.session.commit()
    return device


def store_update(device_id, payload):
    update = ModelUpdate(device_id=device_id, payload=payload)
    db.session.add(update)
    device = Device.query.filter_by(device_id=device_id).first()
    if not device:
        device = Device(device_id=device_id)
        db.session.add(device)
    device.touch()
    db.session.commit()
    celery.send_task("app.tasks.aggregation_tasks.aggregate_models")
    return update
