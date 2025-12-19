from src.modules.utils import json, asdict
from src.modules.utils import List, TypeVar

T = TypeVar("T")

def export_to_json(obj: List[T], path: str):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(
            [asdict(o) for o in obj],
            f,
            indent=4,
            ensure_ascii=False
        )
