# 扩展索引

## pstack 工程原则，按需作为约束

- [pstack / principle-attack-the-premise](pstack/skills/principle-attack-the-premise/GUIDE.md)　多次修复依赖相同假设，先直接验证该假设
- [pstack / principle-boundary-discipline](pstack/skills/principle-boundary-discipline/GUIDE.md)　在输入和外部系统边界集中做校验
- [pstack / principle-build-the-lever](pstack/skills/principle-build-the-lever/GUIDE.md)　用可复跑的工具完成批量改动或核验
- [pstack / principle-encode-lessons-in-structure](pstack/skills/principle-encode-lessons-in-structure/GUIDE.md)　把反复提醒的规则落实成结构化检查
- [pstack / principle-exhaust-the-design-space](pstack/skills/principle-exhaust-the-design-space/GUIDE.md)　陌生设计先做候选原型再比较
- [pstack / principle-experience-first](pstack/skills/principle-experience-first/GUIDE.md)　依据用户体验进行功能取舍
- [pstack / principle-explain-the-number](pstack/skills/principle-explain-the-number/GUIDE.md)　解释测量值的成因与限制
- [pstack / principle-fix-root-causes](pstack/skills/principle-fix-root-causes/GUIDE.md)　回溯最早出错的位置
- [pstack / principle-foundational-thinking](pstack/skills/principle-foundational-thinking/GUIDE.md)　逻辑实现前选择核心数据结构
- [pstack / principle-guard-the-context-window](pstack/skills/principle-guard-the-context-window/GUIDE.md)　减少主对话中的原始材料
- [pstack / principle-laziness-protocol](pstack/skills/principle-laziness-protocol/GUIDE.md)　减少不必要的工作和复杂度
- [pstack / principle-make-operations-idempotent](pstack/skills/principle-make-operations-idempotent/GUIDE.md)　使重跑和部分失败后重试安全
- [pstack / principle-migrate-callers-then-delete-legacy-apis](pstack/skills/principle-migrate-callers-then-delete-legacy-apis/GUIDE.md)　迁移内部调用方后移除旧接口
- [pstack / principle-minimize-reader-load](pstack/skills/principle-minimize-reader-load/GUIDE.md)　降低追踪逻辑需要记忆的状态
- [pstack / principle-model-the-domain](pstack/skills/principle-model-the-domain/GUIDE.md)　用结构表达业务规则
- [pstack / principle-never-block-on-the-human](pstack/skills/principle-never-block-on-the-human/GUIDE.md)　在授权范围内推进可逆步骤
- [pstack / principle-outcome-oriented-execution](pstack/skills/principle-outcome-oriented-execution/GUIDE.md)　以目标架构指导迁移顺序
- [pstack / principle-prove-it-works](pstack/skills/principle-prove-it-works/GUIDE.md)　用最终产物和运行行为验收
- [pstack / principle-redesign-from-first-principles](pstack/skills/principle-redesign-from-first-principles/GUIDE.md)　从新增需求重新推演设计
- [pstack / principle-separate-before-serializing-shared-state](pstack/skills/principle-separate-before-serializing-shared-state/GUIDE.md)　消除不必要的共享写入
- [pstack / principle-sequence-verifiable-units](pstack/skills/principle-sequence-verifiable-units/GUIDE.md)　分解出独立可验证的提交
- [pstack / principle-subtract-before-you-add](pstack/skills/principle-subtract-before-you-add/GUIDE.md)　扩展前清理冗余
- [pstack / principle-test-behavior-not-implementation](pstack/skills/principle-test-behavior-not-implementation/GUIDE.md)　测试可观察行为
- [pstack / principle-type-system-discipline](pstack/skills/principle-type-system-discipline/GUIDE.md)　在类型层避免非法状态

## pstack Benny，依赖 Cursor Automations 与集成配置

- [pstack / setup-benny](pstack/automations/benny/skills/setup-benny/GUIDE.md)　配置 Slack、工单和应用控制适配器
- [pstack / triage-issue-reports](pstack/automations/benny/skills/triage-issue-reports/GUIDE.md)　自动化中的报告分类和去重
- [pstack / reproduce-and-fix-issues](pstack/automations/benny/skills/reproduce-and-fix-issues/GUIDE.md)　在自动化中复现已确认的问题并准备修复

## Matt 实验技能，明确需要时注明状态

- [Matt / chief-of-staff](matt/skills/in-progress/chief-of-staff/GUIDE.md)　委派任务并用带时间的 Wiki 积累经验
- [Matt / claude-handoff](matt/skills/in-progress/claude-handoff/GUIDE.md)　交接到新的 Claude 后台会话
- [Matt / loop-me](matt/skills/in-progress/loop-me/GUIDE.md)　访谈形成自动化流程规格
- [Matt / perfect-docs](matt/skills/in-progress/perfect-docs/GUIDE.md)　组织和审计库文档网站
- [Matt / setup-ts-deep-modules](matt/skills/in-progress/setup-ts-deep-modules/GUIDE.md)　用依赖规则保护 TypeScript 包入口
- [Matt / software-factory](matt/skills/in-progress/software-factory/GUIDE.md)　统一自动化交付系统的设计词汇
- [Matt / writing-fragments](matt/skills/in-progress/writing-fragments/GUIDE.md)　访谈收集写作素材
- [Matt / writing-beats](matt/skills/in-progress/writing-beats/GUIDE.md)　根据读者已有知识选择叙述顺序
- [Matt / writing-shape](matt/skills/in-progress/writing-shape/GUIDE.md)　从素材逐段形成文章

## Matt 冻结维护的工具，注明维护状态

- [Matt / git-guardrails-claude-code](matt/skills/misc/git-guardrails-claude-code/GUIDE.md)　配置 Claude Code 的 Git 操作拦截
- [Matt / migrate-to-shoehorn](matt/skills/misc/migrate-to-shoehorn/GUIDE.md)　替换 TypeScript 测试里的类型断言
- [Matt / scaffold-exercises](matt/skills/misc/scaffold-exercises/GUIDE.md)　搭建课程练习目录和讲解文件
- [Matt / setup-pre-commit](matt/skills/misc/setup-pre-commit/GUIDE.md)　配置 Husky 提交前检查
