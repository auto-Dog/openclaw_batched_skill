from batched_skill import BatchedSkill


def main() -> None:
    my_skill = BatchedSkill("SkillName", max_depth=10_000, max_workers=5)
    my_inputs = [
        "content1",
        "content2",
        "content3",
    ]
    results = my_skill.submit(my_inputs)
    for item in results:
        print(
            {
                "query": item.query,
                "success": item.success,
                "tokens": item.tokens,
                "reward": item.reward,
                "output": item.output,
                "error": item.error,
            }
        )


if __name__ == "__main__":
    main()
