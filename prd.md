# Batched Skill-PRD
## 1. 背景
在OpenClaw、CC等工具中利用封装好的某个skill进行批量任务时，当前没有较好的方案（比如multi-sub agent）将skill本身作为一个可并行方法管理，更不用说兼顾并行控制、结果收集以及错误控制，兼顾token节约等问题。导致了批量任务执行失败率高、token消耗量大等。
我们希望以一种并行调用的代码封装上述功能，这样，在进行单个skill用于多个并行输入时，就可以直接利用

进阶任务：通过小批量回测-进行skill进化-大批量执行，使得skill在运行批量任务时自我进化。
伪代码：
my_skill = BatchedSkill("SkillName", max_deepth=10k, max_workers=5)
my_inputs = ["content1","content2",...]
my_skill.submit()

符号表述：
给定批量输入$$q_1$$,$$q_2$$,...,$$q_n$$
指定skill $$s$$，执行Agent $$\pi$$
批量输出$$o_1$$,$$o_2$$,...,$$o_n$$
token消耗$$t_1$$,$$t_2$$,...,$$t_n$$
执行是否成功(奖励分数)$$r_1$$,$$r_2$$,...,$$r_n$$


目标：$$\min\sum_j t_j \max \sum_i r_i$$

## 2. 技术架构
python语言，封装成模块
```
batched_skill/
├── __init__.py
│
├── agent/                        # NEW — OpenClaw adapter layer
│   ├── executor.py               # OpenClaw.remote() + parallel pipeline() dispatch
│   ├── plugin.py                 # BatchedSkillPlugin (logging, token hooks)
│   └── prompt_builder.py         # skill + q_i → pipeline step list
│
├── core/
│   ├── skill.py                  # BatchedSkill(skill_name, max_depth, max_workers)
│   ├── result.py                 # BatchResult(output, tokens, reward, error)
│   └── scheduler.py              # job queue, concurrency control
│
├── evolution/
│   ├── evaluator.py              # reward r_i = f(success, token_cost)
│   └── optimizer.py             # pilot batch → prompt rewrite → full batch
│
├── utils/
│   └── token_tracker.py
│
├── examples/
│   ├── basic_usage.py
│   └── evolution_demo.py
├── tests/
├── pyproject.toml                # dep: openclaw2
└── README.md
```
Using openclaw dep:
```
pip install openclaw
```
Demo:
```
from openclaw2 import OpenClaw
client = OpenClaw.remote(api_key="cmdop_live_xxx")
skill_name = xxx
results = client.pipeline([f"Use your skill: {skill_name}, and process {}","Create an optimization plan based on the summary","Write a brief report",])
print(results[-1])

class LoggerPlugin:
    name = "logger"
    def install(self, c): 
        print(f"Plugin installed on {c}")
client.use(LoggerPlugin())
```

## 3. 参考资料

