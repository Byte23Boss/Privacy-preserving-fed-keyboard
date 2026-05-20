from datetime import datetime

from ..db import db


class Device(db.Model):
    __tablename__ = "devices"

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.String(128), unique=True, nullable=False)
    registered_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_seen = db.Column(db.DateTime, default=datetime.utcnow)
    device_metadata = db.Column(db.JSON, default=dict)
    update_count = db.Column(db.Integer, default=0)

    def touch(self):
        self.last_seen = datetime.utcnow()
        self.update_count = (self.update_count or 0) + 1
