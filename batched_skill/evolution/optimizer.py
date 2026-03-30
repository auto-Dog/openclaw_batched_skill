from collections.abc import Callable, Sequence

from batched_skill.core.result import BatchResult
from batched_skill.evolution.evaluator import RewardEvaluator


class PromptOptimizer:
    def __init__(self, evaluator: RewardEvaluator | None = None) -> None:
        self.evaluator = evaluator or RewardEvaluator()
        self.templates = (
            "{query}",
            "Solve with concise steps: {query}",
            "Solve with detailed analysis: {query}",
        )

    def choose_template(
        self,
        queries: Sequence[str],
        run_once: Callable[[str], tuple[str, int]],
        pilot_size: int,
    ) -> str:
        if pilot_size <= 0 or not queries:
            return self.templates[0]
        sample_queries = list(queries[:pilot_size])
        best_template = self.templates[0]
        best_score = float("-inf")
        for template in self.templates:
            scores: list[float] = []
            for query in sample_queries:
                current_query = template.format(query=query)
                output, tokens = run_once(current_query)
                result = BatchResult(
                    query=current_query,
                    output=output,
                    tokens=tokens,
                    reward=0.0,
                    error=None,
                )
                scores.append(self.evaluator.score(result))
            average_score = sum(scores) / len(scores)
            if average_score > best_score:
                best_score = average_score
                best_template = template
        return best_template

    @staticmethod
    def apply_template(queries: Sequence[str], template: str) -> list[str]:
        return [template.format(query=query) for query in queries]
