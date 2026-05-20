from app import create_app
from app.db import db
from app.models.device_model import Device


def main():
    app = create_app("development")
    with app.app_context():
        db.create_all()
        if not Device.query.first():
            device = Device(device_id="device-sample", metadata={"platform": "android"})
            db.session.add(device)
            db.session.commit()


if __name__ == "__main__":
    main()
