from app.config import load_config


def test_empty_config_uses_defaults():
    assert load_config("") == {"port": 8000, "debug": False}


def test_config_with_port_override():
    yaml_input = "port: 9000"
    result = load_config(yaml_input)
    assert result == {"port": 9000, "debug": False}


def test_config_with_debug_override():
    yaml_input = "debug: true"
    result = load_config(yaml_input)
    assert result == {"port": 8000, "debug": True}


def test_config_with_both_overrides():
    yaml_input = """
port: 3000
debug: true
"""
    result = load_config(yaml_input)
    assert result == {"port": 3000, "debug": True}


def test_config_with_additional_fields():
    yaml_input = """
port: 5000
debug: false
host: localhost
"""
    result = load_config(yaml_input)
    assert result["port"] == 5000
    assert result["debug"] is False
    assert result["host"] == "localhost"


def test_config_with_nested_structure():
    yaml_input = """
port: 8080
database:
  host: db.example.com
  port: 5432
"""
    result = load_config(yaml_input)
    assert result["port"] == 8080
    assert result["debug"] is False
    assert result["database"]["host"] == "db.example.com"
    assert result["database"]["port"] == 5432
