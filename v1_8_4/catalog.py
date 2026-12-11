import json
from pathlib import Path
from .custom_fluid import CustomFluid, validate_custom_fluid

DEFAULT_CATALOG = Path(__file__).with_name("custom_fluids.json")

def _read(path):
    p = Path(path)
    if not p.exists(): return {}
    data = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(data, dict): raise ValueError("Catalog must be a JSON object")
    return data

def save_fluid(fluid, path=DEFAULT_CATALOG, overwrite=False):
    errors = validate_custom_fluid(fluid)
    if errors: raise ValueError("; ".join(errors))
    data = _read(path); key = fluid.name.strip().casefold()
    if key in data and not overwrite: raise FileExistsError(fluid.name)
    data[key] = fluid.to_dict()
    p = Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return str(p)

def load_fluid(name, path=DEFAULT_CATALOG):
    data = _read(path); key = name.strip().casefold()
    if key not in data: raise KeyError(name)
    fluid = CustomFluid(**data[key])
    errors = validate_custom_fluid(fluid)
    if errors: raise ValueError("; ".join(errors))
    return fluid

def list_fluids(path=DEFAULT_CATALOG):
    return sorted(v["name"] for v in _read(path).values())

def delete_fluid(name, path=DEFAULT_CATALOG):
    data = _read(path); key = name.strip().casefold()
    if key not in data: return False
    del data[key]
    p = Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return True
