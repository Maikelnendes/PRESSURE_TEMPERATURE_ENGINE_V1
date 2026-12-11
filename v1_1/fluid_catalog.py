"""In-memory registry for custom fluid definitions; no unverified default data."""
from .fluid_models import FluidProperties
from .fluid_validation import validate_fluid_properties

class FluidCatalog:
    def __init__(self) -> None:
        self._items: dict[str, FluidProperties] = {}

    def add(self, fluid: FluidProperties) -> None:
        result = validate_fluid_properties(fluid)
        if not result.valid:
            messages = "; ".join(i.message for i in result.issues if i.severity == "ERROR")
            raise ValueError(f"Cannot add invalid fluid: {messages}")
        key = fluid.name.strip().casefold()
        self._items[key] = fluid

    def get(self, name: str) -> FluidProperties:
        try:
            return self._items[name.strip().casefold()]
        except KeyError as exc:
            raise KeyError(f"Fluid '{name}' is not in the catalog.") from exc

    def list_names(self) -> list[str]:
        return sorted(item.name for item in self._items.values())

    def __len__(self) -> int:
        return len(self._items)
