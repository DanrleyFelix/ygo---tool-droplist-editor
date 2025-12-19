from src.models.entities.drop_list import DropList
from src.models.entities.universal_drop_list import UniversalDroplist
from src.models.services import ProbabilityRepairService
from src.models.services import RepairResult


class RepairDroplistUseCase:
    def execute(
        self,
        droplist: DropList,
        universal: UniversalDroplist,
    ) -> RepairResult:
        return ProbabilityRepairService.repair(
            droplist=droplist,
            universal=universal,
        )