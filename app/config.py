"""Application settings loaded from YAML."""
import yaml

DEFAULTS = {"port": 8000, "debug": False}


def load_config(text):
    data = yaml.load(text, Loader=yaml.SafeLoader) or {}
    merged = dict(DEFAULTS)
    merged.update(data)
    return merged
