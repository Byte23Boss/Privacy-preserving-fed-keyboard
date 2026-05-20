from datetime import datetime

from ..db import db


class GlobalModel(db.Model):
    __tablename__ = "global_models"

    id = db.Column(db.Integer, primary_key=True)
    version = db.Column(db.Integer, nullable=False)
    path = db.Column(db.String(512), nullable=False)
    model_metadata = db.Column(db.JSON, default=dict)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    @classmethod
    def next_version(cls):
        last = cls.query.order_by(cls.version.desc()).first()
        baseline = last.version if last else 0
        return baseline + 1
