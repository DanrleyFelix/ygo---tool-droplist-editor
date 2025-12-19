from src.models.entities import DropList, CardDrop, UniversalDroplist
from src.models.services.repair_result import RepairResult
from src.modules.utils import Iterable, Protocol


class AdjustableSource(Protocol):
    def cards_that_can_increase(self) -> Iterable[CardDrop]: ...
    def cards_that_can_decrease(self) -> Iterable[CardDrop]: ...


class ProbabilityRepairService:
    
    TARGET_TOTAL = 2048

    @staticmethod
    def repair(
        droplist: DropList,
        universal: UniversalDroplist,
    ) -> RepairResult:
        before = droplist.total_probability()

        diff = ProbabilityRepairService.TARGET_TOTAL - before

        if diff != 0:
            if diff > 0:
                diff -= ProbabilityRepairService._increase_from(universal, diff)
                if diff > 0:
                    ProbabilityRepairService._increase_from(droplist, diff)
            else:
                diff = -diff
                diff -= ProbabilityRepairService._decrease_from(universal, diff)
                if diff > 0:
                    ProbabilityRepairService._decrease_from(droplist, diff)

        after = droplist.total_probability()
        return RepairResult(
            target=ProbabilityRepairService.TARGET_TOTAL,
            before=before,
            after=after,
        )

    @staticmethod
    def _increase_from(source: AdjustableSource, amount: int) -> int:
        increased = 0
        for card in source.cards_that_can_increase():
            if amount <= 0:
                break
            added = card.increase(amount)
            amount -= added
            increased += added
        return increased

    @staticmethod
    def _decrease_from(source: AdjustableSource, amount: int) -> int:
        decreased = 0
        for card in source.cards_that_can_decrease():
            if amount <= 0:
                break
            removed = card.decrease(amount)
            amount -= removed
            decreased += removed
        return decreased
