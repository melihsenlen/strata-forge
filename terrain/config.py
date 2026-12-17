import yaml
from pathlib import Path


def load(config: str = "config.yaml") -> dict:
    path = Path(config)
    if not path.exists():
        raise FileNotFoundError(f"Config file not found at {config}")
    
    with open(path) as y:
        return yaml.safe_load(y)

def mesh_path(config: dict) -> Path:
    return Path(config["output"]["file"])

def cmap_rule(config: dict) -> tuple[list, list]:
    config = config["cmap"]
    starts = [i["start"] for i in config]
    colors = [i["color"] for i in config]
    return starts, colors