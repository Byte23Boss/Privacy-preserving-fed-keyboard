from datetime import datetime

from ..db import db


class ModelUpdate(db.Model):
    __tablename__ = "model_updates"

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.String(128), db.ForeignKey("devices.device_id"), nullable=False)
    payload = db.Column(db.JSON, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    device = db.relationship("Device", backref=db.backref("updates", lazy=True))
