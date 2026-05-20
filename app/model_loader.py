import json
from datetime import datetime
from pathlib import Path


def storage_path(base=None):
    path = Path(base or "global_models")
    path.mkdir(parents=True, exist_ok=True)
    return path


def save_global_model(weights, base_path=None):
    folder = storage_path(base_path)
    payload = {"weights": weights, "created_at": datetime.utcnow().isoformat()}
    filename = f"global_model_{datetime.utcnow().strftime('%Y%m%d%H%M%S')}.json"
    target = folder / filename
    target.write_text(json.dumps(payload))
    return target


def latest_global_model(directory=None):
    folder = storage_path(directory)
    files = sorted(folder.iterdir(), key=lambda item: item.stat().st_mtime, reverse=True)
    if not files:
        return None
    return json.loads(files[0].read_text())
