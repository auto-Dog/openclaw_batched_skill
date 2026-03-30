from batched_skill import BatchedSkill


def main() -> None:
    skill = BatchedSkill("SkillName", max_depth=10_000, max_workers=5)
    batch_inputs = [
        "Summarize this requirement and suggest a rollout plan.",
        "Detect risks in this architecture and list mitigations.",
        "Create a concise implementation checklist.",
        "Write a brief executive summary.",
    ]
    results = skill.submit(batch_inputs, evolve=True, pilot_size=2)
    print(
        {
            "calls": skill.plugin.calls,
            "total_tokens": skill.plugin.total_tokens,
            "events": skill.plugin.events[-3:],
        }
    )
    for item in results:
        print(item.query, item.reward, item.success)


if __name__ == "__main__":
    main()
