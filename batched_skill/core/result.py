from dataclasses import dataclass


@dataclass(slots=True)
class BatchResult:
    query: str
    output: str | None
    tokens: int
    reward: float
    error: str | None = None

    @property
    def success(self) -> bool:
        return self.error is None
