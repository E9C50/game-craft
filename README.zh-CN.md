# Game Craft

[English](README.md) · **简体中文**　·　**1.4.0**　·　Antigravity · Codex · Claude Code · DeepSeek Harness

你可以直接说想让玩家获得什么体验、玩家在哪里卡住，或者这次要交付什么。Game Craft 提供四个英文技能，能在同一个会话中完成方案、项目修改、制作规范或商业决策。你用中文提需求，它就用中文解释结果。

## 专业能力思维导图

[在线阅读中文大纲](assets/maps/1.4.0/outline.zh-CN.md)，查看 1.4.0 的 93 个专业主题和 81 个配套条目。每项列出要解决的问题、专业方法、交付物与验收重点。还可以沿 12 条任务路线查看多个技能怎样配合。

[高清全景图](assets/maps/1.4.0/overview.zh-CN.png) · [离线交互导图](assets/maps/1.4.0/game-craft.zh-CN.html) · [可编辑 XMind](assets/maps/1.4.0/game-craft.zh-CN.xmind) · [127 页 PDF 图册](assets/maps/1.4.0/game-craft.zh-CN.pdf)

下载 HTML 文件后用浏览器打开，即可离线搜索。想看具体例子，可以从图册第 6 页的雨站倒影和数字人表演入手。第 70–78 页讲人物建模、物理与表演，第 79–85 页讲写实渲染、反射与大气。导图可独立使用，无需安装技能。

## 从一个具体问题开始

> 玩家到了第二关就退出。请看我附上的记录，找出他们在哪一步离开，给出一项改动，并告诉我怎样判断改动有没有用。

一份有用的答复会区分没进入挑战、失败后放弃、重试和崩溃，列清每个比例的分母，再给出可能原因、改动和验证办法。如果没有项目或记录，诊断会标为待验证。[五人示例](skills/game-design/templates/level-flow.md)解释了为什么两组人通关率同为 50%，接下来却应该查不同的问题。

| 技能 | 你可以这样说 | 会拿到什么 |
|---|---|---|
| [game-director](skills/game-director/SKILL.md) 制作总监 | “我们两个人只有六周，能做完什么？” | 一页立项书、范围取舍、里程碑，以及最先要验证的风险 |
| [game-design](skills/game-design/SKILL.md) 游戏设计 | “伤害从 24 加到 25，打起来没变化。帮我改表。” | 修改后的表格、击杀临界值、受影响的敌人和复查方法 |
| [game-art](skills/game-art/SKILL.md) 美术与音频 | “HD-2D 角色在桥上像飘着，给美术一套能照着改的方案。” | 镜头与像素计算、脚底落点、接触阴影和移动检查 |
| [game-business](skills/game-business/SKILL.md) 商业与发行 | “小团队做种田游戏，买断好还是免费运营好？” | 推荐方案、运营成本、回本情景和玩家保护措施 |

你可以直接点名某个技能，也可以只描述结果。跨领域任务由总监查阅相应指南，标出可调整的假设，最多问三个影响较大的问题，每个问题附建议和理由。已明确的限制和授权会沿用。只要求规划时，技能不会据此发布内容、花钱、联系玩家或更改线上服务。

## 在四个工具中使用同一套技能

[下载公开 ZIP](https://github.com/E9C50/game-craft/archive/refs/heads/main.zip)，或执行 `git clone https://github.com/E9C50/game-craft.git`。下载无需登录 GitHub。解压后，在能看到 `plugin.json` 的目录打开终端。四个工具共用同一套 [Agent Skills](https://agentskills.io/specification) 文件夹，也可以保留 Antigravity 插件形式。

| 本地工具 | 默认项目目录 | 默认个人目录 | 怎么试用 |
|---|---|---|---|
| [Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills` | 共享 `~/.agents/skills` 或专用 `~/.gemini/config/skills` | 在技能列表里选 `game-art`，请它检查材质 |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills` | `~/.agents/skills` | 输入 `$game-art`，或用 `/skills` 查看 |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills` | `~/.claude/skills` | 新会话输入 `/game-art` |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md) | 共享 `.agents/skills` 或专用 `.dsh/skills` | 共享 `~/.agents/skills` 或专用 `~/.dsh/skills` | 请它用 `game-art` 处理需求，并说出读到的指南名 |

**手动安装不需要 Python。** 把包内 `skills/` 下的四个 `game-*` 文件夹并排放进选定目录。最终路径末尾应为 `skills/game-art/SKILL.md`，避免多套一层文件夹。`~` 代表个人主目录，项目路径从项目根目录算起。请装在实际运行助手的机器上，本机安装不会自动同步到远程环境。

**可选安装器只需要 Python 3.10 或以上版本的标准库。** 下面三条命令仅选择 Antigravity、Codex 和 DeepSeek Harness 可共用的个人目录。先运行第一条预览，核对路径后再执行安装和校验。Windows 可以将 `python` 换为 `py -3`，macOS 和 Linux 可用 `python3`。

```sh
python tools/install.py --target shared
python tools/install.py --target shared --apply
python tools/install.py --target shared --check
```

- 只装到某个项目时，三条命令都加上 `--project "已有项目的根目录"`。需要自定位置时，用 `--dest "完整的技能目录"` 替换目标和项目选项。
- 只装 Claude Code 用 `--target claude`。`codex` 指向共享目录，`antigravity` 使用专用个人目录或共享项目目录，`deepseek` 使用专用目录。共享目录可能被多个工具读取。
- **未指定目标时默认使用 `--target all`，会同时选择共享目录和 Claude Code 目录。** 自定了 `DSH_AGENTS_HOME` 时会多检查相应共享目录。个人专用目录可受 `DSH_HOME` 和 [`CLAUDE_CONFIG_DIR`](https://code.claude.com/docs/en/settings) 影响。这些变量请填绝对路径。
- [安装器](tools/install.py)显示每个文件夹在操作**之前**的状态。预览不写文件，`--apply` 只新增缺少的目录或升级完整且无改动的已知版本，`--check` 逐文件校验。退出码 0 表示成功，1 表示冲突或校验未通过，2 表示参数或文件系统错误。发现手动修改、多余文件或链接时请先核对，保留自定义内容。更新时用新版包按原目标和范围再做一遍。
- 新开会话，确认加载路径。Antigravity 个人专用目录优先于共享目录，DeepSeek Harness 在同一范围内优先读取专用目录，Codex 可能列出多个同名技能。并存副本应保持同版本。已有插件的 Antigravity 无需另装一份专用技能。

## 包含的内容

- **制作总监**提供[七步执行流程](skills/game-director/SKILL.md)、五份制作指南、[架构选择](skills/game-director/architecture/game-programming-patterns.md)和[交付验收](skills/game-director/protocol/acceptance.md)。
- **游戏设计**含 15 个模块，覆盖乐趣、操作手感、难度、经济、关卡、叙事、多人和玩家测试。[29 份品类手册](skills/game-design/genres/_index.md)给出带数值的设计案例、常见失败情形和商业模式适配。品类包括三消与合成、角色收集 RPG、自走棋、MMO 与长线运营 RPG、格斗、潜行与沉浸模拟。[评审题库](skills/game-design/references/15-design-lenses.md)按 19 个主题整理了 107 个原创问题。
- **美术与音频**含 19 个模块，涵盖构图、角色、场景、动画、特效、界面、光照、材质、资产流程和声音。四条专项路线分别是[像素 2D](skills/game-art/styles/pixel-2d.md)、[HD-2D](skills/game-art/styles/hd-2d.md)、[低多边形 3D](skills/game-art/styles/low-poly-3d.md)和[3A 级 3D](skills/game-art/styles/aaa-3d.md)。
- **商业与发行**含 10 个模块，涵盖买断、免费游玩与内购（F2P）、定价、持续运营、Steam 和移动端发行、营销、[数据与实验](skills/game-business/references/09-analytics-and-ab-testing.md)及[玩家保护](skills/game-business/references/10-ethics-and-compliance.md)。
- **配套工具**包括 33 份模板、6 份检查清单、18 个可选的离线工具、5 份 CSV、8 份 JSON 和两个原创 glTF 测试模型。技能之间会互相引用，安装和更新时请保留四个文件夹的相对位置。

## 1.4.0 新增七个项目检查工具

把相关文件交给助手，说清你想改变的结果即可。[雨站交付示例](skills/game-director/templates/project-evidence.md)展示四个技能怎样一起工作。工具可用 Python 3.10 或以上版本在本地运行，不需要第三方依赖。实际项目按自己的规则、授权数据和引擎版本复核。

| 你想决定什么 | 工具能查到什么 |
|---|---|
| [两个人能按时做完四站吗？](skills/game-director/templates/delivery-calendar.md) | 扣除预留时间后，每人各有 24 小时。四站按最快估算仍缺最后一小时验收，两站按较慢估算也排得下。 |
| [把五击改成四击，别破坏重甲免疫](skills/game-design/templates/balance-sheet.md#change-the-smallest-shared-value-that-works) | 最小改动是把伤害调到 29。若重甲敌人共用这个值，就会失去免疫。指定要保留免疫时，工具会指出冲突，停止写表。 |
| [玩几次能拿到想要的角色？](skills/game-design/templates/balance-sheet.md#check-the-time-to-a-reward-and-the-actual-remaining-pool) | 每次玩两份免费合约，前五份每份概率 20%，第六份保底，平均需要玩 2.0496 次。还可按对手实际拿走的卡牌重算共享卡池。 |
| [湿地砖为什么像塑料？](skills/game-art/templates/material-import.md) | 检查 PBR 材质的通道、颜色与数据采样、贴图坐标和显存估算。样件四个贴图槽实际共用三张图。 |
| [低画质角色弯手会偏多远？](skills/game-art/templates/character-acceptance.md#measure-the-effect-of-pruning) | 样件每个顶点只保留一根骨骼时，静止误差为零，弯曲时最大偏移约 32.23 毫米。 |
| [环境反射、体积雾都要开吗？](skills/game-art/templates/render-choice.md) | 四组对照中，只有局部反射既保住站牌倒影，又满足给定的帧时间与内存限制。缺少画面确认的选项会列为待验证。 |
| [到底有多少人回来玩？](skills/game-business/templates/cohort-return.md) | 两组次日打开率同为 2/3，实际回玩分别为 1/3 和 2/3。一条迟到记录会改变第七天的统计。 |

以下命令从完整包根目录运行，只读取示例。所有样例数据均为合成数据，实际画质、设备表现和玩家反应需要在项目中验证。

```sh
python skills/game-director/scripts/schedule.py skills/game-director/examples/stations.json
python skills/game-design/scripts/combat_tune.py skills/game-design/examples/combat.csv --row baseline --hits 4
python skills/game-design/scripts/reward_odds.py guarantee 0.2 --guarantee-on 6 --per-session 2
python skills/game-art/scripts/material_audit.py skills/game-art/examples/tile.gltf --mips
python skills/game-art/scripts/skin_motion.py skills/game-art/examples/strip.gltf --keep 1 --hz 4
python skills/game-art/scripts/render_compare.py skills/game-art/examples/reflection.json
python skills/game-business/scripts/cohort_audit.py skills/game-business/examples/returns.csv --as-of 2026-01-10T12:00:00Z --lag-hours 2
```

## 怎样选写实管线、制作数字人

> 低配手持设备要跑 60 帧。雨后站台的积水能看到站牌，远处要有空气感。各种光照效果都要开吗？

先确定玩家必须看清什么，再选成本合适的实现。[渲染管线与性能](skills/game-art/references/17-rendering-pipeline-and-performance.md)涵盖实时与离线制作、镜头、曝光、材质导入、光照、重建和显示。60 帧对应每帧约 16.67 毫秒，必须在目标机上跑同一段转身路线，分别测冷启动和热机。

- **材质和反射**。用同一盏灯对照干砖和湿砖。漫反射和镜面反射属于材质响应。先用反射探针表现大块环境。若转头后站牌出画，倒影消失或滑动，再测试局部平面反射或带遮挡的简化镜像。
- **间接光和空气**。固定站台可以烘焙反弹光，移动人物采样光照探针。环境大幅变化时再比较动态全局光照。远处发淡涉及大气消光和散射，水中映出天空属于表面反射。需要可见光柱或局部雾层变化时，再测试体积雾的收益和成本。详见[光照传输与大气](skills/game-art/references/19-light-transport-and-atmosphere.md)。
- **栩栩如生的人物**。[数字人制作指南](skills/game-art/references/18-digital-human-performance.md)用五秒表演拆解看灯、握杆、说话与松手。先查颅骨结构、眼口布线、皮肤次表面散射、双眼注视、组合表情、重心和手掌接触，再按镜头决定发丝、布料和软组织模拟。回到实际游玩距离重测。

在[镜头与表演验收表](skills/game-art/templates/shot-and-performance.md)记录要看的部位和误差上限。以下命令在完整包根目录运行。

```sh
python skills/game-art/scripts/art_budget.py light 1000 0.18 --incidence 60 --view 75
python skills/game-art/scripts/art_budget.py air 30 0.04 --signal 10 --background 2 --veiling 3
python skills/game-art/scripts/shot_audit.py skills/game-art/examples/shot.json
```

按示例输入，理想漫反射面的亮度约为 28.65 cd/m²，均匀空气中传播 30 米后的透过率约为 30.12%。镜头样例允许一次超预算，峰值不得超过 20 毫秒。原始的 18 毫秒合格，在副本中改为 45 毫秒后就能定位到第 143 帧。合成数据只能验证计算和排查方法，真实画质与帧率需要实机检验。

## 如何排查玩法和写实角色问题

> “玩家跳过扫描也能拿满奖励。帮我把扫描做成一个值得考虑的选择。”

从[乐趣与动机](skills/game-design/references/01-fun-and-motivation.md)和[核心选择](skills/game-design/references/02-core-loops-and-mechanics.md)入手，分别走一遍成功和失败路线，检查补救规则是否让信息失去价值。遇到其他问题，可按症状查[操作窗口与难度](skills/game-design/references/04-difficulty-and-pacing.md)、[伤害与反制](skills/game-design/references/05-numbers-and-balance.md)、[资源收支](skills/game-design/references/06-economy-design.md)和[自愿回玩](skills/game-design/references/11-retention-and-long-term-engagement.md)。

> “检修员上台阶、拉下制动杆再转身。手套打滑，外套穿腿，开低画质时还看不清动作提示。”

[雨站写实管线](skills/game-art/styles/aaa-3d.md)从灰盒尺寸、扫描、材质与灯光一直写到拥挤场景的真机验收。先用[人体建模与拓扑](skills/game-art/references/14-character-modeling-and-anatomy.md)核对手能否够到，再用[绑定、蒙皮与物理动画](skills/game-art/references/15-rigging-skinning-and-physics-animation.md)检查抓握、受击和倒地起身。衣物问题单独按[版型、布料模拟和碰撞](skills/game-art/references/16-garment-modeling-and-cloth-simulation.md)排查。用[角色验收表](skills/game-art/templates/character-acceptance.md)记录第一处出错的姿势，修复后换一个动作复测。

在完整包根目录使用 Python 3.10 或更新版本，即可运行以下三项检查。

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

## 可选的 Antigravity 插件安装与更新

如果希望在 Antigravity 中使用插件管理功能，在已安装 Git 的 PowerShell 或其他常用终端中运行下方命令。这个仓库公开可读，下载无需登录 GitHub。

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

阅读和使用指南无需安装 Python。如果想运行示例，在完整包根目录使用 Python 3.10 或更新版本即可，无需额外安装第三方库。Windows 上也可以按本机情况将 `python` 换为 `py -3`。下方命令使用模拟数据，结果显示在终端里。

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

处理 **Unreal Engine、Unity 或 Godot** 的具体实现时，[引擎工作流程](skills/game-director/engine/engine-protocol.md)要求现场查询最新官方文档，同时核对项目实际使用的引擎、插件和目标平台版本。交付时应附上文档链接、查阅日期、本地验证结果以及未确认的部分。技能包不附带引擎手册、编辑器扩展或在线服务。平台政策和地区要求也要现场核实，检查清单无法替代法律审查。

[设计](skills/game-design/SOURCES.md)、[美术](skills/game-art/SOURCES.md)、[商业](skills/game-business/SOURCES.md)和[制作](skills/game-director/SOURCES.md)四份索引合计收录 51 部核心书籍与论文，另有一份编程参考和[专题技术资料](skills/game-art/SOURCES.md#specialist-references-beyond-the-book-shelf)。索引注明了版本差异、扫描版选页范围和补充的官方资料。技能包收录重新组织的知识与原创应用案例，不包含电子书、书籍提取文本或私人读书笔记。

## 验证安装包

```sh
python -B tests/verify.py
```

这条命令会检查文件结构、示例计算和边界情况，也包含 [156 个需求场景](tests/scenarios.md)的指南可达性及内容覆盖静态检查。场景表还列出了后续评审回答质量时可用的人工验收标准。检查不会另起模型会话、生成试玩项目或测试真实玩家。是否试做游戏可以另行决定。
