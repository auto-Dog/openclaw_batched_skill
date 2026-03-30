from collections.abc import Callable, Sequence
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import TypeVar

T = TypeVar("T")


class BatchScheduler:
    def __init__(self, max_workers: int) -> None:
        if max_workers < 1:
            raise ValueError("max_workers must be >= 1")
        self.max_workers = max_workers

    def run(self, jobs: Sequence[Callable[[], T]]) -> list[T]:
        if not jobs:
            return []
        ordered: list[T | None] = [None] * len(jobs)
        with ThreadPoolExecutor(max_workers=self.max_workers) as pool:
            futures = {pool.submit(job): i for i, job in enumerate(jobs)}
            for future in as_completed(futures):
                index = futures[future]
                ordered[index] = future.result()
        return [item for item in ordered if item is not None]
