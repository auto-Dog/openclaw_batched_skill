from batched_skill.core.scheduler import BatchScheduler
from batched_skill.core.skill import BatchedSkill


class FakeExecutor:
    def execute(self, query: str) -> tuple[str, int]:
        return f"ok:{query}", len(query.split())


def test_scheduler_keeps_input_order() -> None:
    scheduler = BatchScheduler(max_workers=3)
    jobs = [
        lambda: "a",
        lambda: "b",
        lambda: "c",
    ]
    assert scheduler.run(jobs) == ["a", "b", "c"]


def test_batched_skill_submit_returns_results() -> None:
    skill = BatchedSkill("demo", executor=FakeExecutor(), max_workers=2)
    results = skill.submit(["x y", "z"])
    assert len(results) == 2
    assert results[0].output == "ok:x y"
    assert results[0].success is True
    assert results[1].tokens == 1


def test_batched_skill_evolution_runs() -> None:
    skill = BatchedSkill("demo", executor=FakeExecutor(), max_workers=2)
    results = skill.submit(["alpha beta", "gamma"], evolve=True, pilot_size=1)
    assert len(results) == 2
    assert all(item.success for item in results)
