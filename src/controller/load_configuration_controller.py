from src.modules.utils import Path, Dict
from src.models.repository import DroplistJsonRepository
from src.models.entities.drop_list import DropList
from src.models.entities.universal_drop_list import UniversalDroplist


class LoadConfigurationController:
    def load(
        self,
        path: Path,
    ) -> tuple[UniversalDroplist, Dict[int, DropList]]:
        repository = DroplistJsonRepository(path)
        return repository.load()
