from src.my_advanced_lib.utils.validators import is_email, is_positive
from src.my_advanced_lib.utils.serializers import to_json, from_json


def test_email():
    assert is_email("test@gmail.com") is True
    assert is_email("invalid") is False


def test_positive():
    assert is_positive(5) is True
    assert is_positive(-1) is False


def test_json():
    data = {"a": 1}
    json_data = to_json(data)
    result = from_json(json_data)

    assert result == data