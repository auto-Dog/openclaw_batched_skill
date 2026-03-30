from collections.abc import Callable, Sequence
from dataclasses import dataclass, field

from batched_skill.agent.executor import OpenClawExecutor
from batched_skill.agent.plugin import BatchedSkillPlugin
from batched_skill.core.result import BatchResult
from batched_skill.core.scheduler import BatchScheduler
from batched_skill.evolution.evaluator import RewardEvaluator
from batched_skill.evolution.optimizer import PromptOptimizer


@dataclass(slots=True)
class BatchedSkill:
    skill_name: str
    max_depth: int = 10_000
    max_workers: int = 5
    executor: OpenClawExecutor | None = None
    plugin: BatchedSkillPlugin | None = None
    evaluator: RewardEvaluator | None = None
    optimizer: PromptOptimizer | None = None
    scheduler: BatchScheduler = field(init=False)

    def __post_init__(self) -> None:
        self.executor = self.executor or OpenClawExecutor(self.skill_name)
        self.plugin = self.plugin or BatchedSkillPlugin()
        self.evaluator = self.evaluator or RewardEvaluator()
        self.optimizer = self.optimizer or PromptOptimizer(self.evaluator)
        self.scheduler = BatchScheduler(self.max_workers)

    def submit(
        self,
        inputs: Sequence[str],
        evolve: bool = False,
        pilot_size: int = 2,
    ) -> list[BatchResult]:
        normalized = [self._trim_input(item) for item in inputs]
        if evolve:
            template = self.optimizer.choose_template(
                normalized,
                self.executor.execute,
                pilot_size=pilot_size,
            )
            normalized = self.optimizer.apply_template(normalized, template)
        jobs = [self._build_job(query) for query in normalized]
        return self.scheduler.run(jobs)

    def _trim_input(self, text: str) -> str:
        return text[: self.max_depth]

    def _build_job(self, query: str) -> Callable[[], BatchResult]:
        def job() -> BatchResult:
            try:
                output, tokens = self.executor.execute(query)
                result = BatchResult(
                    query=query,
                    output=output,
                    tokens=tokens,
                    reward=0.0,
                    error=None,
                )
                result.reward = self.evaluator.score(result)
                self.plugin.on_result(tokens=tokens, success=True)
                return result
            except Exception as exc:
                result = BatchResult(
                    query=query,
                    output=None,
                    tokens=0,
                    reward=0.0,
                    error=str(exc),
                )
                result.reward = self.evaluator.score(result)
                self.plugin.on_result(tokens=0, success=False)
                return result

        return job
