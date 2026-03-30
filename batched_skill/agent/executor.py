from collections.abc import Sequence
from os import getenv
from typing import Any

from batched_skill.agent.prompt_builder import build_pipeline_steps
from batched_skill.utils.token_tracker import count_text_tokens


class OpenClawExecutor:
    def __init__(
        self,
        skill_name: str,
        client: Any | None = None,
        allow_mock_fallback: bool = True,
    ) -> None:
        self.skill_name = skill_name
        self.client = client
        self.allow_mock_fallback = allow_mock_fallback

    def execute(self, query: str) -> tuple[str, int]:
        steps = build_pipeline_steps(self.skill_name, query)
        pipeline_result = self._run_pipeline(steps)
        output = self._extract_output(pipeline_result)
        tokens = self._estimate_tokens(steps, output)
        return output, tokens

    def _run_pipeline(self, steps: Sequence[str]) -> Any:
        if self.client is not None:
            return self.client.pipeline(list(steps))
        try:
            from openclaw2 import OpenClaw
        except Exception:
            if self.allow_mock_fallback:
                return [steps[0], f"mock:{steps[-1]}"]
            raise
        api_key = getenv("OPENCLAW_API_KEY")
        if not api_key and self.allow_mock_fallback:
            return [steps[0], f"mock:{steps[-1]}"]
        remote_client = OpenClaw.remote(api_key=api_key)
        self.client = remote_client
        return remote_client.pipeline(list(steps))

    @staticmethod
    def _extract_output(pipeline_result: Any) -> str:
        if isinstance(pipeline_result, str):
            return pipeline_result
        if isinstance(pipeline_result, Sequence) and pipeline_result:
            return str(pipeline_result[-1])
        return str(pipeline_result)

    @staticmethod
    def _estimate_tokens(steps: Sequence[str], output: str) -> int:
        merged = "\n".join(steps) + "\n" + output
        return count_text_tokens(merged)
