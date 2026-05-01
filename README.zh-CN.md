# 多 Agent 协同共赢化系统

这是一个可直接运行的 Python 工程示例，用来演示“多 Agent 协同 + 共赢优化”的完整链路。系统把不同利益相关方的目标转成可计算的效用函数，再通过协调 Agent、优化 Agent、批判 Agent 和报告 Agent，自动搜索更均衡、更容易达成共识的方案。

## 解决的核心痛点

很多团队在做 token plan、补贴预算、产品策略、资源分配时，只优化单一目标，例如增长、成本或速度，结果容易造成隐性冲突：用户体验受损、基础设施成本上升、财务不可控、评估通过率下降。这个系统通过显式建模多方偏好，把“谁会受益、谁会受损、是否可接受”变成可追踪的计算过程。

## 核心逻辑流

1. 输入利益相关方、权重、否决阈值和可选策略。
2. Stakeholder Agents 分别提出各自偏好的方案。
3. Optimizer Agent 枚举候选方案并筛选 Pareto 前沿。
4. Critic Agent 检查每个方案是否低于某一方的否决线。
5. Coordinator Agent 选择最终方案并写入事件日志。
6. Reporter Agent 生成 Markdown 决策报告。

## 快速运行

```bash
cd multi_agent_winwin_system
export PYTHONPATH=src
python -m winwin_agents.cli --config examples/sample_config.json --rounds 5 --output outputs --show-report
```

运行测试：

```bash
export PYTHONPATH=src
python -m unittest discover -s tests
```

## 输出文件

运行后会生成：

- `outputs/events.jsonl`：每轮 Agent 消息和决策事件
- `outputs/final_state.json`：最终结构化状态
- `outputs/report.md`：可提交或复盘的决策报告
