from app.config import load_config


def test_empty_config_uses_defaults():
    assert load_config("") == {"port": 8000, "debug": False}
