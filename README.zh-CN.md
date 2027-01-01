# Game Craft

[English](README.md) · **简体中文**　·　Antigravity 插件　·　**1.2.0**

你可以直接说想让玩家获得什么体验、玩家在哪里卡住，或者这次要交付什么。Game Craft 给 Antigravity 提供四个英文技能，能在同一个会话中完成方案、项目修改、制作规范或商业决策。你用中文提需求，它就用中文解释结果。

## 从一个具体问题开始

> 玩家到了第二关就退出。请看我附上的记录，找出他们在哪一步离开，给出一项改动，并告诉我怎样判断改动有没有用。

一份有用的答复会区分没进入挑战、失败后放弃、重试和崩溃，列清每个比例的分母，再给出可能原因、改动和验证办法。如果没有项目或记录，诊断会标为待验证。[五人示例](skills/game-design/templates/level-flow.md)解释了为什么两组人通关率同为 50%，接下来却应该查不同的问题。

| 技能 | 你可以这样说 | 会拿到什么 |
|---|---|---|
| [game-director](skills/game-director/SKILL.md) 制作总监 | “我们两个人只有六周，能做完什么？” | 一页立项书、范围取舍、里程碑，以及最先要验证的风险 |
| [game-design](skills/game-design/SKILL.md) 游戏设计 | “伤害从 24 加到 25，打起来没变化。帮我改表。” | 修改后的表格、击杀临界值、受影响的敌人和复查方法 |
| [game-art](skills/game-art/SKILL.md) 美术与音频 | “HD-2D 角色在桥上像飘着，给美术一套能照着改的方案。” | 镜头与像素计算、脚底落点、接触阴影和移动检查 |
| [game-business](skills/game-business/SKILL.md) 商业与发行 | “小团队做种田游戏，买断好还是免费运营好？” | 推荐方案、运营成本、回本情景和玩家保护措施 |

你可以直接点名某个技能，也可以只描述结果。跨领域任务由总监查阅相应指南，标出可调整的假设，最多问三个影响较大的问题，每个问题附建议和理由。已明确的限制和授权会沿用。只要求规划时，插件不会据此发布内容、花钱、联系玩家或更改线上服务。

## 包含的内容

- **制作总监**提供[七步执行流程](skills/game-director/SKILL.md)、五份制作指南、[架构选择](skills/game-director/architecture/game-programming-patterns.md)和[交付验收](skills/game-director/protocol/acceptance.md)。
- **游戏设计**含 15 个模块，覆盖乐趣、操作手感、难度、经济、关卡、叙事、多人和玩家测试。[23 份品类手册](skills/game-design/genres/_index.md)给出带数值的设计案例、常见失败情形和商业模式适配。[评审题库](skills/game-design/references/15-design-lenses.md)按 19 个主题整理了 107 个原创问题。
- **美术与音频**含 16 个模块，涵盖构图、角色、场景、动画、特效、界面、光照、材质、资产流程和声音。四条专项路线分别是[像素 2D](skills/game-art/styles/pixel-2d.md)、[HD-2D](skills/game-art/styles/hd-2d.md)、[低多边形 3D](skills/game-art/styles/low-poly-3d.md)和[3A 级 3D](skills/game-art/styles/aaa-3d.md)。
- **商业与发行**含 10 个模块，涵盖买断、免费游玩与内购（F2P）、定价、持续运营、Steam 和移动端发行、营销、[数据与实验](skills/game-business/references/09-analytics-and-ab-testing.md)及[玩家保护](skills/game-business/references/10-ethics-and-compliance.md)。
- **配套工具**包括 27 份模板、6 份检查清单、10 个可选的离线工具、4 份 CSV、5 份 JSON 和一个原创 glTF 动画测试模型。技能之间会互相引用，安装和更新时请保留四个文件夹的相对位置。

## 1.2 版如何排查玩法和写实角色问题

> “玩家跳过扫描也能拿满奖励。帮我把扫描做成一个值得考虑的选择。”

从[乐趣与动机](skills/game-design/references/01-fun-and-motivation.md)和[核心选择](skills/game-design/references/02-core-loops-and-mechanics.md)入手，分别走一遍成功和失败路线，检查补救规则是否让信息失去价值。遇到其他问题，可按症状查[操作窗口与难度](skills/game-design/references/04-difficulty-and-pacing.md)、[伤害与反制](skills/game-design/references/05-numbers-and-balance.md)、[资源收支](skills/game-design/references/06-economy-design.md)和[自愿回玩](skills/game-design/references/11-retention-and-long-term-engagement.md)。

> “检修员上台阶、拉下制动杆再转身。手套打滑，外套穿腿，开低画质时还看不清动作提示。”

[雨站写实管线](skills/game-art/styles/aaa-3d.md)从灰盒尺寸、扫描、材质与灯光一直写到拥挤场景的真机验收。先用[人体建模与拓扑](skills/game-art/references/14-character-modeling-and-anatomy.md)核对手能否够到，再用[绑定、蒙皮与物理动画](skills/game-art/references/15-rigging-skinning-and-physics-animation.md)检查抓握、受击和倒地起身。衣物问题单独按[版型、布料模拟和碰撞](skills/game-art/references/16-garment-modeling-and-cloth-simulation.md)排查。用[角色验收表](skills/game-art/templates/character-acceptance.md)记录第一处出错的姿势，修复后换一个动作复测。

在插件根目录使用 Python 3.10 或更新版本，即可运行三项新增检查。

```sh
python skills/game-design/scripts/progression.py skills/game-design/examples/salvage.json --free-job 8
python skills/game-art/scripts/skin_audit.py skills/game-art/examples/strip.gltf --max-influences 2
python skills/game-art/scripts/deformation_audit.py skills/game-art/examples/platform.json
```

- [多轮购买测算](skills/game-design/templates/balance-sheet.md)按全部起始路径计算。允许免费补救时，三轮内买到升级的概率为 57/64。取消补救后降至 45/64，还有四分之一的路径彻底卡住。两者的购买中位时间都是两轮。
- [蒙皮检查](skills/game-art/scripts/skin_audit.py)可以读取支持的 glTF 和 GLB 导出文件。示例有六个顶点，把单点骨骼影响数上限改成一根时会报告两个超限顶点。[动作采样检查](skills/game-art/scripts/deformation_audit.py)读取测量数据，检查相对滑移、抓握偏差、手臂可达范围、碰撞间隙、布边伸长率和回稳时间，也能在满足线性运动条件时发现两帧之间的穿入。
- 示例均为合成数据。包内没有真人扫描、第三方商业资产、引擎安装包或玩家记录。真实外观、手感、物理表现和设备性能需要在项目里另行验证。

## 设计和验证一段可玩的流程

[试玩版交付流程](skills/game-director/templates/slice-handoff.md)会区分先交概念图提示词和收到参考后再开发这两个阶段。可以单独检查[类银河恶魔城地图与存档](skills/game-design/genres/23-metroidvania.md)、[纯代码像素动画与反击时机](skills/game-art/references/details/code-pixel-motion.md)，或统计[玩家是否自愿再战](skills/game-business/templates/demo-observation.md)。示例包括地图、动作表和五条模拟观察记录。实际地形、操作手感及玩家反馈需要另外验证。

```sh
python skills/game-design/scripts/route_audit.py skills/game-design/examples/canal.json
python skills/game-art/scripts/motion_audit.py skills/game-art/examples/exchange.json
python skills/game-business/scripts/demo_return.py skills/game-business/examples/observations.json
```

## 安装与更新

首次全局安装时，请使用有权访问该私有仓库的 GitHub 账号，在已安装 Git 的 PowerShell 或其他常用终端中运行下方命令。

```sh
git clone https://github.com/E9C50/game-craft.git "$HOME/.gemini/config/plugins/game-craft"
```

如果使用 ZIP 包，解压后应能直接找到 `~/.gemini/config/plugins/game-craft/plugin.json`。Windows 上的 `~` 表示当前用户目录。避免多套一层同名文件夹。两种安装方式选一种即可。如果已安装，更新前先保留自己的修改。

通过 Git 安装时，先检查本地修改。确认工作目录干净后，再拉取当前分支的更新。

```sh
git -C "$HOME/.gemini/config/plugins/game-craft" status --short
git -C "$HOME/.gemini/config/plugins/game-craft" pull --ff-only
```

在 Antigravity 的插件页面确认 **Game Craft** 已启用。如果已有会话仍显示旧指令，可以新开一次会话。装有 [Antigravity CLI](https://antigravity.google/docs/cli-install) 时，可用下方命令检查插件是否已列出，并确认识别出四个技能。插件发现和同名冲突可查阅[官方指南](https://antigravity.google/docs/plugins)。

```sh
agy plugin validate "$HOME/.gemini/config/plugins/game-craft" --strict
agy plugin list
```

## 可选的离线计算

阅读和使用指南无需安装 Python。如果想运行示例，在插件根目录使用 Python 3.10 或更新版本即可，无需额外安装第三方库。Windows 上也可以按本机情况将 `python` 换为 `py -3`。下方命令使用模拟数据，结果显示在终端里。

```sh
python skills/game-design/scripts/balance.py combat skills/game-design/examples/combat.csv
python skills/game-design/scripts/level_flow.py skills/game-design/examples/level-flow.csv --as-of 2026-01-03T00:00:00Z
python skills/game-art/scripts/art_budget.py fit 320x180 1366x768
python skills/game-business/scripts/decision_math.py breakeven --price 12 --fixed 42000 --variable 0.50 --fee 0.25 --refunds 0.05
```

| 工具 | 示例结果与使用范围 |
|---|---|
| [数值平衡](skills/game-design/templates/balance-sheet.md) | 敌人有 100 点生命、4 点护甲。伤害为 24 或 25 时都要打五下，调到 29 后只需四下，耗时 1.7 秒。还可以核算资源收支、独立掉落和固定次数保底。实际伤害和取整规则以项目为准。 |
| [关卡流失](skills/game-design/templates/level-flow.md) | 4 人观察期已满，1 人仍在观察期，有 1 条重复记录。可区分开始、重试、通关和崩溃。请使用同一关卡、同一版本、获准使用且已去除多余信息的记录。仅凭人数无法判定原因。 |
| [美术预算](skills/game-art/templates/asset-spec-sheet.md) | 整数放大 4 倍后，左右各留 43 像素，上下各留 24 像素。还可以估算镜头投影、贴图占用和 SDR 对比度。实际效果仍要在目标设备验证。 |
| [商业测算](skills/game-business/templates/pricing-analysis.md) | 示例每笔订单贡献 8.05，覆盖 42,000 的固定成本需要 5,218 笔订单。还可做[独立两组二元结果的实验规划与比较](skills/game-business/references/09-analytics-and-ab-testing.md)。正式决策需换成实际费率和退款规则。 |

## 资料来源与使用边界

处理 **Unreal Engine、Unity 或 Godot** 的具体实现时，[引擎工作流程](skills/game-director/engine/engine-protocol.md)要求现场查询最新官方文档，同时核对项目实际使用的引擎、插件和目标平台版本。交付时应附上文档链接、查阅日期、本地验证结果以及未确认的部分。插件不打包引擎手册、编辑器扩展或在线服务。平台政策和地区要求也要现场核实，检查清单无法替代法律审查。

[设计](skills/game-design/SOURCES.md)、[美术](skills/game-art/SOURCES.md)、[商业](skills/game-business/SOURCES.md)和[制作](skills/game-director/SOURCES.md)四份索引合计收录 51 部核心书籍与论文，另有一份编程参考和[专题技术资料](skills/game-art/SOURCES.md#specialist-references-beyond-the-book-shelf)。索引注明了版本差异、扫描版选页范围和补充的官方资料。插件收录重新组织的知识与原创应用案例，不包含电子书、书籍提取文本或私人读书笔记。

## 验证安装包

```sh
python -B tests/verify.py
```

这条命令会检查文件结构、示例计算和边界情况，也包含 [110 个需求场景](tests/scenarios.md)的指南可达性及内容覆盖检查。场景表还列出了后续评审回答质量时可用的人工验收标准。检查不会另起模型会话、生成试玩项目或测试真实玩家。是否试做游戏可以另行决定。
