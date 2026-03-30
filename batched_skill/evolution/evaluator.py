from batched_skill.core.result import BatchResult


class RewardEvaluator:
    def __init__(self, token_weight: float = 0.002) -> None:
        self.token_weight = token_weight

    def score(self, result: BatchResult) -> float:
        success_value = 1.0 if result.success else 0.0
        penalty = max(result.tokens, 0) * self.token_weight
        return success_value - penalty
