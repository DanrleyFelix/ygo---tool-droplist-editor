from src.modules.utils import Path, Dict, Optional
from src.models.entities import DropList, UniversalDroplist
from src.models.application import RepairDroplistUseCase
from src.models.services import RepairResult
from src.models.repository import DroplistJsonRepository


class DropListController:
    def __init__(self):
        self.universal: Optional[UniversalDroplist] = None
        self.droplists: Dict[int, DropList] = {}
        self._repair_use_case = RepairDroplistUseCase()

    def load_from_json(self, path: Path) -> None:
        repo = DroplistJsonRepository(path)
        self.universal, self.droplists = repo.load()

    def save_to_json(self, path: Path) -> None:
        if self.universal is None:
            raise RuntimeError("UniversalDroplist não carregada")
        repo = DroplistJsonRepository(path)
        repo.save(self.universal, self.droplists)

    def repair_droplist(self, duelist_id: int) -> RepairResult:
        if self.universal is None:
            raise RuntimeError("UniversalDroplist não carregada")
        if duelist_id not in self.droplists:
            raise KeyError(f"Droplist do duelista {duelist_id} não encontrada")

        droplist = self.droplists[duelist_id]
        return self._repair_use_case.execute(
            droplist=droplist,
            universal=self.universal,
        )

    def get_droplist(self, duelist_id: int) -> DropList:
        return self.droplists[duelist_id]

    def get_all_droplists(self) -> Dict[int, DropList]:
        return self.droplists

    def get_universal(self) -> UniversalDroplist:
        if self.universal is None:
            raise RuntimeError("UniversalDroplist não carregada")
        return self.universal
