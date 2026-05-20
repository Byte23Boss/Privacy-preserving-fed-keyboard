from app.extensions import ma
from app.models.device_model import Device
from app.models.global_model_model import GlobalModel
from app.models.model_update_model import ModelUpdate


class DeviceSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Device
        load_instance = True


class ModelUpdateSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = ModelUpdate
        load_instance = True


class GlobalModelSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = GlobalModel
        load_instance = True
