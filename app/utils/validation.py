def has_device_id(payload):
    return bool(payload.get("device_id"))


def has_weights(payload):
    return bool(payload.get("weights"))
