from flask import current_app

from app.db import db
from app.model_loader import save_global_model
from app.models.global_model_model import GlobalModel
from app.models.model_update_model import ModelUpdate
from app.ml.federated_averaging import federated_average_weights


def run_aggregation():
    updates = ModelUpdate.query.all()
    weights = [item.payload.get("weights") for item in updates if item.payload.get("weights")]
    aggregated = federated_average_weights(weights)
    if aggregated is None:
        return None
    storage_path = current_app.config["MODEL_STORAGE_PATH"]
    path = save_global_model(aggregated, base_path=storage_path)
    version = GlobalModel.next_version()
    record = GlobalModel(version=version, path=str(path), model_metadata={"sources": len(weights)})
    db.session.add(record)
    ModelUpdate.query.delete()
    db.session.commit()
    return {"version": version, "path": str(path)}
