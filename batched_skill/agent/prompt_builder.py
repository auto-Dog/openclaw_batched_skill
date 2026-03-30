def build_pipeline_steps(skill_name: str, query: str) -> list[str]:
    return [
        f"Use your skill: {skill_name}, and process: {query}",
        "Create an optimization plan based on the summary",
        "Write a brief report",
    ]
