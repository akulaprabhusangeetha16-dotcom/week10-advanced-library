import json


# 🔄 SERIALIZATION
def to_json(data: dict) -> str:
    return json.dumps(data)


# 🔄 DESERIALIZATION
def from_json(data: str) -> dict:
    return json.loads(data)