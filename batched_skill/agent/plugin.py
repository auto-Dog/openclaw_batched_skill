from dataclasses import dataclass, field


@dataclass(slots=True)
class BatchedSkillPlugin:
    name: str = "batched_skill_plugin"
    calls: int = 0
    total_tokens: int = 0
    events: list[str] = field(default_factory=list)

    def install(self, client: object) -> None:
        self.events.append(f"installed:{type(client).__name__}")

    def on_result(self, tokens: int, success: bool) -> None:
        self.calls += 1
        self.total_tokens += max(tokens, 0)
        self.events.append(f"result:{success}:{tokens}")
