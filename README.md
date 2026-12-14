# Only One Skill

> All You Need Is One Skill.

在当前对话里输入 `$only-one-skill`。它会根据你已经做的事、正在考虑的方案和下一步的阻碍，从 Lauren Tan 的 pstack 和 Matt Pocock 的 skills 中挑出通常 2～3 个选项。回复「按首选继续」，它就会读取对应的本地指南，接着处理原任务。

整套内容随仓库下载。只注册一个技能，挑选和读取内置指南都可以离线完成。

## 先了解两套技能

输入 `$only-one-skill 学习模式`，就能看到六类开发问题的对照表。它会用同一个例子讲解两套方法，比如给导出任务加取消按钮时，怎样问清“什么时候还可以取消”，又怎样验证后台真的停了。[直接阅读技能导读](references/learn.md)

| 想了解什么 | 可以这样问 |
| --- | --- |
| 快速入门 | `$only-one-skill 这两个仓库有哪些技能？按类别介绍一下核心思路。` |
| 深入某一类 | `展开第四类，用一个 bug 讲讲两个 tdd 的区别。` |
| 学习一个仓库 | `$only-one-skill 只讲 Matt，拿一个功能串起从想法到交付的过程。` |
| 查完整清单 | `$only-one-skill 按类别逐个介绍 pstack 的全部技能和工程原则。` |

学习时只读内置资料。随时可以说「结合我的项目，帮我选下一步」。直接输入 `$only-one-skill` 仍会根据当前进度推荐技能。

## 安装

在要使用的项目目录运行下面的命令，安装到当前项目的 Codex 技能目录。加 `-g` 可改为个人全局安装。

```sh
npx skills add Fucheng-Wu/only-one-skill --skill only-one-skill --agent codex --copy
```

也可以直接 [下载 ZIP](https://github.com/Fucheng-Wu/only-one-skill/archive/refs/heads/main.zip)。解压后将包含 `SKILL.md`、`agents/` 和 `references/` 的整个文件夹放到 `~/.agents/skills/only-one-skill/`。使用 Git 时可以直接克隆到同一位置。

```sh
git clone https://github.com/Fucheng-Wu/only-one-skill.git "$HOME/.agents/skills/only-one-skill"
```

以上方式任选一种。回到工作项目，在技能菜单中查找「技能推荐 · Only One Skill」。如果会话还没刷新技能列表，打开新会话。其他能读本地文件的 agent 也可以直接读取根目录的 [SKILL.md](SKILL.md)。

## 一次对话示例

> **你**　重试队列已经写好了。超时测试能通过，但有用户说同一笔订单偶尔扣款两次。我想重写队列。`$only-one-skill` 先帮我选，别改代码。

> **Only One Skill**　首选 **Matt / diagnosing-bugs**。你验证了超时后会重试，仍要确认一次付款能否产生两笔成功扣款。并发只是待验证的假设。
>
> 1. **Matt / diagnosing-bugs**　用脱敏交易时间线区分重复通知和真实重复扣款，再设计隔离复现。代价是需要事件记录，偶发问题可能要反复回放。
> 2. **pstack / tdd**　如果已有稳定的本地复现，用回归测试固定「同一笔付款最多成功一次」。现在直接写测试可能只覆盖重试次数。

> **你**　按首选继续，只在对话里帮我设计复现步骤。

下一轮会沿用刚才的上下文和限制，读取 [diagnosing-bugs](references/matt/skills/engineering/diagnosing-bugs/GUIDE.md) 并开始设计复现。也可以直接点名，例如「`$only-one-skill` 用 pstack 的 how 带我看懂当前项目的取消流程」。

## 它能看到什么

当前对话是主要依据。涉及项目时，它会按需查看工作区中的变更、相关提交、计划或测试记录。换到新会话后，只能依据当时可见的资料恢复进度。推荐阶段只读，明确选择或要求直接执行后才进入相应流程。

## 内置内容

| 范围 | 数量 | 内容 |
| --- | ---: | --- |
| [常用技能](references/catalog.md) | 63 | pstack 的工作技能，Matt 的工程和通用技能 |
| [扩展索引](references/extended.md) | 40 | 工程原则、Benny 自动化指南、实验技能和冻结维护的工具 |

两套同名技能按来源区分。比如 pstack 的 `teach` 解释当前代码的运行机制和设计历史，Matt 的 `teach` 用课程和学习记录支持跨会话学习。

仓库打包了说明、引用资料、模板和配套脚本。具体执行仍取决于宿主能力和项目环境。例如 Benny 依赖 Cursor Automations，形式验证需要相应检查器，多模型审查需要可用的模型和委派能力。遇到缺失的依赖，入口会说明可完成的部分和限制。

## 跟随上游更新

[同步工作流](https://github.com/Fucheng-Wu/only-one-skill/actions/workflows/sync-upstreams.yml) 每天北京时间 09:23 检查两个上游的 `main`。也可在 Actions 页面选择 **Run workflow** 手动检查。只要打包内容有变化，校验通过后就会创建更新 PR。已有待审的同步 PR 时，先处理该 PR，下一轮再同步后续变更。

同步会保留本项目的单一入口、学习导读及已有分类。新增技能先使用上游描述，按来源进入对应索引。审查时核对变更的指令和脚本，按需补充中文说明、调整分类。上游删除了导读引用的技能或改变了目录结构时，检查会指出需要适配的位置。

合并后，新安装会取得更新。已通过 skills CLI 安装的用户可运行 `npx skills update only-one-skill`，直接克隆的用户在本仓库运行 `git pull --ff-only`。

## 来源与许可

这是独立整合项目。下面的链接指向两套内置资料各自采用的提交。原有技能入口在包内命名为 `GUIDE.md`，内部路径相应调整，插件注册信息由顶层入口统一处理。

- Lauren Tan 的 [pstack](https://github.com/cursor/plugins/tree/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack) · [MIT 许可](references/pstack/LICENSE)
- Matt Pocock 的 [skills](https://github.com/mattpocock/skills/tree/7dd7987c1ed67ba8703b93955830fc755546ec21/skills) · [MIT 许可](references/matt/LICENSE)
- Only One Skill 的入口与索引采用 [MIT 许可](LICENSE)。
