# 常用技能

## 理清想法与决策

- [pstack / in-your-own-words](pstack/skills/in-your-own-words/GUIDE.md)　开始前复述真实目标，快速暴露理解偏差
- [pstack / reframe](pstack/skills/reframe/GUIDE.md)　描述含混，借用相关领域的术语和已有方案重新定义问题
- [pstack / sharpen](pstack/skills/sharpen/GUIDE.md)　目标大致已定，重写提示，补充证据、验证标准和方法
- [Matt / grill-me](matt/skills/productivity/grill-me/GUIDE.md)　方案有多处未决，需要分轮追问并给建议
- [Matt / grill-with-docs](matt/skills/engineering/grill-with-docs/GUIDE.md)　设计讨论需要留下项目术语表与架构决策
- [Matt / grilling](matt/skills/productivity/grilling/GUIDE.md)　需要在其他流程里复用按前置决策分轮提问的规则
- [Matt / to-questionnaire](matt/skills/productivity/to-questionnaire/GUIDE.md)　决定依赖另一个人的信息，产出给对方的问卷
- [Matt / research](matt/skills/engineering/research/GUIDE.md)　分歧可由一手资料查证，整理有出处的研究笔记
- [Matt / prototype](matt/skills/engineering/prototype/GUIDE.md)　产品或交互选择需要实际试用，构建可抛弃的原型

## 理解、学习与恢复

- [pstack / how](pstack/skills/how/GUIDE.md)　沿当前代码讲清运行过程、职责与改动落点
- [pstack / why](pstack/skills/why/GUIDE.md)　从提交和讨论追溯设计缘由，依赖历史证据
- [pstack / teach](pstack/skills/teach/GUIDE.md)　结合工作机制与设计历史讲解眼前的代码
- [Matt / teach](matt/skills/productivity/teach/GUIDE.md)　分多次学习一个主题，建立带课程、练习与进度的工作区
- [pstack / recall](pstack/skills/recall/GUIDE.md)　从可用的历史会话和项目记录重建近期工作状态
- [pstack / ketchup](pstack/skills/ketchup/GUIDE.md)　汇总本轮对话自上次发言以来的变化和待决定事项
- [pstack / ketchup-video](pstack/skills/ketchup-video/GUIDE.md)　将进展制成带字幕的幻灯片视频，需渲染工具
- [Matt / handoff](matt/skills/productivity/handoff/GUIDE.md)　将当前进展、资料位置和下一步写给新会话
- [pstack / bro](pstack/skills/bro/GUIDE.md)　用大白话重述上一条消息
- [Matt / wait-what](matt/skills/productivity/wait-what/GUIDE.md)　补前置背景并使用项目词汇重新解释上一条消息

## 架构与实现

- [pstack / architect](pstack/skills/architect/GUIDE.md)　动手前比较接口、类型和状态归属，决定模块形状
- [Matt / domain-modeling](matt/skills/engineering/domain-modeling/GUIDE.md)　用业务场景厘清概念边界，更新术语表与决策
- [Matt / codebase-design](matt/skills/engineering/codebase-design/GUIDE.md)　设计承载复杂行为的小接口，选择模块与测试边界
- [Matt / improve-codebase-architecture](matt/skills/engineering/improve-codebase-architecture/GUIDE.md)　需在现有代码库寻找改进机会，生成候选报告后讨论
- [pstack / typescript-best-practices](pstack/skills/typescript-best-practices/GUIDE.md)　具体审视 TypeScript 类型建模、收窄和边界
- [Matt / wayfinder](matt/skills/engineering/wayfinder/GUIDE.md)　跨会话大项目尚有互相依赖的决策，建立决策工单地图
- [Matt / to-spec](matt/skills/engineering/to-spec/GUIDE.md)　已有共识，整理问题、范围、实现和验证决定，写入规格工单
- [Matt / to-tickets](matt/skills/engineering/to-tickets/GUIDE.md)　已有规格或计划，拆成端到端可验证的工单并标出依赖
- [Matt / triage](matt/skills/engineering/triage/GUIDE.md)　核查外来 issue 或 PR，分类并产出执行简报
- [Matt / implement](matt/skills/engineering/implement/GUIDE.md)　按已明确的规格或工单实现，含测试、提交和审查
- [Matt / implement-spec](matt/skills/engineering/implement-spec/GUIDE.md)　按整组工单的依赖关系调度并行实现，汇集到集成分支
- [Matt / tdd](matt/skills/engineering/tdd/GUIDE.md)　确认公共测试接口，每轮让一个行为从失败到通过，重构留给审查阶段

## 诊断、审查与验证

- [Matt / diagnosing-bugs](matt/skills/engineering/diagnosing-bugs/GUIDE.md)　难复现或原因不明，先建反馈循环，定位缺陷或性能回归
- [pstack / tdd](pstack/skills/tdd/GUIDE.md)　缺陷可在本地低成本复现，先写失败回归测试再修复
- [pstack / benchmark-checklist](pstack/skills/benchmark-checklist/GUIDE.md)　测得性能差异，核实瓶颈、工作量、波动和可重复性
- [pstack / blast-radius](pstack/skills/blast-radius/GUIDE.md)　小改动可能波及其他调用者，运行代码验证安全前提
- [pstack / interrogate](pstack/skills/interrogate/GUIDE.md)　多角度主动寻找反例，用运行证据筛选发现
- [Matt / code-review](matt/skills/engineering/code-review/GUIDE.md)　从基线分别审查代码规范与原始需求，适合已有 diff
- [pstack / no-comments](pstack/skills/no-comments/GUIDE.md)　专项审查注释，把被接受的约束尽量编入代码
- [pstack / create-verification-skill](pstack/skills/create-verification-skill/GUIDE.md)　项目缺可重复操作的验证入口，生成项目专用技能与功能地图
- [pstack / maintain-verification-skill](pstack/skills/maintain-verification-skill/GUIDE.md)　已有行为验证流程，检查其与真实应用是否同步
- [pstack / create-formal-verification-skill](pstack/skills/create-formal-verification-skill/GUIDE.md)　竞态或不变量难以用测试穷尽，建立专用形式验证
- [pstack / maintain-formal-verification-skill](pstack/skills/maintain-formal-verification-skill/GUIDE.md)　实现变化后同步已有模型、检查程序和性质
- [pstack / statechart](pstack/skills/statechart/GUIDE.md)　检查 TLA+ 模型或 Lean 证明并可视化反例或缺口

## 复盘、改进与写作

- [Matt / retro](matt/skills/engineering/retro/GUIDE.md)　回顾本次编码会话，按影响列出环境、工具和检查的改进建议
- [pstack / reflect](pstack/skills/reflect/GUIDE.md)　把本轮有效经验落实到已有技能的具体修改
- [pstack / correct](pstack/skills/correct/GUIDE.md)　同类失误反复出现，用类型、检查或测试阻止复发
- [pstack / no-prose](pstack/skills/no-prose/GUIDE.md)　评估冗长的代理指令，迁移可执行约束并做删减对照实验
- [pstack / automate-me](pstack/skills/automate-me/GUIDE.md)　从工作习惯和偏好生成或改进个人工作模式
- [Matt / writing-for-agents](matt/skills/productivity/writing-for-agents/GUIDE.md)　写给代理的技能、规则和上下文指针，明确触发条件与产出
- [pstack / technical-writing](pstack/skills/technical-writing/GUIDE.md)　为人撰写技术文档、指南或 RFC，调整结构与措辞
- [pstack / unslop](pstack/skills/unslop/GUIDE.md)　清理套话和含混表达，保留事实
- [Matt / pr](matt/skills/engineering/pr/GUIDE.md)　写 PR 正文，呈现变更、验证证据和合并风险

## 组织复杂任务与配置

- [pstack / poteto-mode](pstack/skills/poteto-mode/GUIDE.md)　需要端到端执行多阶段任务，按内置工作流程组织与复验
- [pstack / figure-it-out](pstack/skills/figure-it-out/GUIDE.md)　特殊任务缺少现成流程，制定可审查的试验与执行步骤
- [pstack / arena](pstack/skills/arena/GUIDE.md)　同一道题并行尝试多个方案，比较后融合
- [pstack / swarm](pstack/skills/swarm/GUIDE.md)　不同切片分头探索或检查，汇总结果
- [pstack / show-me-your-work](pstack/skills/show-me-your-work/GUIDE.md)　长任务需要可追溯的决策、证据和结果日志
- [Matt / wizard](matt/skills/engineering/wizard/GUIDE.md)　需要人工处理的外部步骤，生成可交互 Bash 向导
- [pstack / make-bot-ui](pstack/skills/make-bot-ui/GUIDE.md)　制作通过 webhook 触发 Grok Bot 的界面
- [pstack / setup-pstack](pstack/skills/setup-pstack/GUIDE.md)　配置原生 pstack 的可用模型与角色预算
- [Matt / setup-matt-pocock-skills](matt/skills/engineering/setup-matt-pocock-skills/GUIDE.md)　配置当前项目的工单、分诊和领域文档位置
- [pstack / poteto-help](pstack/skills/poteto-help/GUIDE.md)　了解 pstack 独有的配置、流程和操作方式
- [Matt / ask-matt](matt/skills/engineering/ask-matt/GUIDE.md)　专门咨询 Matt 的工作流、阶段划分与切换方式
