class RepairResult:
    def __init__(self, target: int, before: int, after: int):
        self.target = target
        self.before = before
        self.after = after
        self.delta = after - target

    @property
    def has_warning(self) -> bool:
        return self.after != self.target
