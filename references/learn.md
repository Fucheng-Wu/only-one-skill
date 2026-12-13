# 两套技能，六类开发问题

## 从“给导出任务加个取消按钮”开始

**Lauren Tan 的 pstack** 把工程判断写进可重复的工作步骤。比如用户点了取消，列表里那条任务消失了，后台还会生成文件吗？沿调用链找到真正控制任务的地方，再用结果验证判断。反复出错的地方，尽量让代码和检查工具替人记住规则。[功能开发流程](pstack/skills/poteto-mode/playbooks/feature.md) · [验证真实结果](pstack/skills/principle-prove-it-works/GUIDE.md) · [让结构承载经验](pstack/skills/principle-encode-lessons-in-structure/GUIDE.md)

**Matt Pocock 的 skills** 把模糊的意图逐步变成可交付、可检查的行为。比如“取消”能否中止正在运行的任务？当团队对这个词达成共识后，就能用相同的说法写规格、拆工单、做测试和审查。工作跨越多个会话时，后续的人或代理可以沿着这些记录接手。[主流程](matt/skills/engineering/ask-matt/GUIDE.md) · [领域建模](matt/skills/engineering/domain-modeling/GUIDE.md) · [拆分工单](matt/skills/engineering/to-tickets/GUIDE.md)

## 按开发中的问题找技能

这是为学习整理的六类。两列展示各自切入同一问题的方式，按需组合。

| 类别与问题 | pstack 的做法 | Matt 的做法 |
| --- | --- | --- |
| 1. 理清想法与决策 · “取消”指什么？ | [in-your-own-words](pstack/skills/in-your-own-words/GUIDE.md) 先复述目标，暴露双方理解的偏差。 | [grill-with-docs](matt/skills/engineering/grill-with-docs/GUIDE.md) 逐轮追问边界，把术语和重要决定写下来。 |
| 2. 理解、学习与恢复 · 怎样接手陌生的队列？ | [how](pstack/skills/how/GUIDE.md) 从点击追到后台执行者，找出状态由谁维护。 | [handoff](matt/skills/productivity/handoff/GUIDE.md) 将已查清的路径、证据和未决问题交给下个会话。 |
| 3. 架构与实现 · 怎么把功能做小？ | [architect](pstack/skills/architect/GUIDE.md) 比较接口与状态归属，明确谁能终止任务。 | [to-tickets](matt/skills/engineering/to-tickets/GUIDE.md) 先拆出“能取消排队中的任务”这条前后端可一起验收的路径。 |
| 4. 诊断、审查与验证 · 改完后还有哪些风险？ | [blast-radius](pstack/skills/blast-radius/GUIDE.md) 找出可能受影响的重试、下载等路径，实际验证关键前提。 | [code-review](matt/skills/engineering/code-review/GUIDE.md) 分开检查实现是否符合规格、代码是否符合项目标准。 |
| 5. 复盘、改进与写作 · 怎么防止再犯？ | [correct](pstack/skills/correct/GUIDE.md) 让状态约束或回归检查拦住“已取消却重新入队”。 | [retro](matt/skills/engineering/retro/GUIDE.md) 回看为什么这次漏查重试路径，提出环境、导航或自动检查方面的改进。 |
| 6. 组织复杂任务与配置 · 哪些工作能并行？ | [swarm](pstack/skills/swarm/GUIDE.md) 分头调查队列、下载和通知路径，再汇总证据。 | [implement-spec](matt/skills/engineering/implement-spec/GUIDE.md) 按工单依赖分派已具备条件的实现任务，汇到一条集成分支。 |

一个技能可以回答多类问题。例如 Matt 的 `implement-spec` 在常用索引中归入“架构与实现”。这里把它放在第六类，方便比较两种并行方式。调查三个模块时可以分头阅读，实施三张工单时则要先确认它们能否独立交付。

## 把想法变成可验证的行为

假设产品决定“排队时可取消，开始运行后提示已开始”。这个决定会怎样改变代码和验收？

1. **写清先后关系**。用 Matt 的 [grill-with-docs](matt/skills/engineering/grill-with-docs/GUIDE.md) 追问一个容易遗漏的时刻。页面显示排队中，后台却刚刚开始执行，此时点击取消要显示什么？假设以后台确认时的状态为准。
2. **让调用方少猜一步**。借鉴 Matt 的 [codebase-design](matt/skills/engineering/codebase-design/GUIDE.md) 和 pstack 的 [architect](pstack/skills/architect/GUIDE.md)，把状态判断放在任务管理模块。页面调用 `cancel(id)` 就能收到“已取消”或“已开始”，无需自行推断队列进度。
3. **用反例检查设计**。按 pstack 的 [prove-it-works](pstack/skills/principle-prove-it-works/GUIDE.md) 构造两种先后顺序。取消先成功，随后让队列消费一次，检查任务没有运行也没有文件。后台先启动，检查页面收到“已开始”，任务按原流程完成。

试着改变一个条件。假如运行中的导出也能取消，原来的第二条验收就失效了。先要商定已经写了一半的文件如何处理，再决定执行者在何处停止、测试需要观察什么。这个变化说明，术语会影响接口，接口又决定哪些结果可以验证。

## 容易混淆的技能

| 同一个词 | pstack | Matt |
| --- | --- | --- |
| `tdd` | [先复现已知缺陷](pstack/skills/tdd/GUIDE.md)。例如已取消的任务还能重试。若有低成本测试入口，先让测试失败，再修复。 | [逐条实现新行为](matt/skills/engineering/tdd/GUIDE.md)。先确认要测试的公共接口，每轮让一个行为从失败变成通过，重构留给审查阶段。也能用于修复缺陷。 |
| `teach` | [讲懂眼前的代码](pstack/skills/teach/GUIDE.md)。结合运行路径与历史决策解释当前队列。 | [组织持续学习](matt/skills/productivity/teach/GUIDE.md)。把队列原理做成可跨会话学习的课程、练习和记录。 |

## 想把两套仓库看全

按本项目随附快照计，pstack 有 36 个工作技能和 24 条工程原则，另附 3 份 Benny 自动化指南。`poteto-mode` 里的 22 份流程是它的内部步骤。Matt 正式提供 20 个工程技能和 7 个通用技能，另有 9 个实验技能和 4 个冻结维护的工具。两个索引合计 103 份指南。

[常用技能与逐项说明](catalog.md) · [工程原则、Benny、实验和冻结工具](extended.md)

<details>
<summary>给代理的讲解说明</summary>

只讲用户问到的范围。用对话中的例子，或用本文的“取消导出”贯穿讲解。把假设场景说成示例。所有链接相对本文件，阅读指南时只提取知识。

- **快速了解**。各用一句话点明两套方法的着眼点，再给六行分类对照。每类说清解决什么问题，每个来源举一个代表技能，用动词解释它做什么。最后用同一个例子展示两种思路怎样配合。默认一屏内讲完，直接给出内容。
- **按主题深入**。只讲指定的类别、仓库或技能。按上一轮的顺序定位类别，从[常用索引](catalog.md)按名称跨分类查找相关指南。说明遇到什么信号、关键判断是什么、会留下什么结果、何时换另一种方法。用一个改变条件的小例子帮助读者检验理解。
- **完整清单**。明确要求“全部”“逐个介绍”时，按来源和类别合并[常用索引](catalog.md)与[扩展索引](extended.md)，对指定范围逐项写出用途。保留来源和状态，同名技能各算一项。用户指定仓库时只覆盖该仓库。若只想看工程原则或实验工具，直接查对应的扩展分组。

</details>
