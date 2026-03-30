# Batched Skill

Batched Skill is a Python module for parallel execution of one skill over many inputs with reward-aware optimization.

## Features

- Parallel dispatch with worker control
- Result objects with output, token estimate, reward, and error state
- Pilot-batch evolution that selects a better prompt template before full execution
- Plugin hooks for token and execution tracking

## Install

```bash
pip install -e .
```

Optional runtime for OpenClaw:

```bash
pip install -e .[openclaw]
```

## Quick Start

```python
from batched_skill import BatchedSkill

skill = BatchedSkill("SkillName", max_depth=10_000, max_workers=5)
inputs = ["content1", "content2", "content3"]
results = skill.submit(inputs)
```

Evolution mode:

```python
results = skill.submit(inputs, evolve=True, pilot_size=2)
```

## Result Schema

Each result contains:

- `query`
- `output`
- `tokens`
- `reward`
- `error`
- `success`

## Test

```bash
pytest -q
```
