# Game Craft

[English](README.md) | **简体中文**

一个包含四个 Agent Skill 的插件，像一支小而资深的游戏开发团队一样工作。
你用大白话描述需求，团队补全专业细节、把活干完，再用简单的话向你汇报。

> 状态：**v0.1，开发中。** 插件骨架和总监的执行协议已经完成，各领域的知识模块正在提炼中。

## 团队成员

| Skill | 角色 | 负责内容 |
|---|---|---|
| `game-director` | 制作人 / 创意总监 | 把需求变成方案；只问关键问题，而且每个问题都附推荐答案；负责规划、分派、自检，用大白话汇报。遇到引擎问题时，现场查阅 Unreal、Unity 或 Godot 的**最新官方文档**。 |
| `game-design` | 资深游戏策划 | 乐趣与动机、核心循环、玩家心理、难度与节奏、数值平衡、经济系统、手感、关卡、叙事、新手引导、留存、多人、原型、玩家测试、品类手册 |
| `game-art` | 美术总监 | 视觉基础、构图、美术指导与风格指南、可读性、角色、场景、动画、特效、UI 美术、光照、3D 管线、PBR 与技术美术、音频。四种风格：**像素 2D、HD-2D、低多边形 3D、3A 级 3D** |
| `game-business` | 商业与发行负责人 | 买断制与 F2P、定价、付费设计、Live Ops、核心指标、Steam 与移动端发行、营销、数据分析、伦理与合规 |

## 工作方式

```
你："做一个手感很爽的小型肉鸽游戏，上 Steam。"
        │
        ▼
game-director ── 解析 → 补全默认值 → 最多 3 个关键问题 → 规划 → 执行 → 自检 → 汇报
        │
        ├── game-design    （循环、难度、数值、关卡）
        ├── game-art       （风格指南、资产规格、可读性）
        ├── game-business  （商业模式、定价、发行计划）
        └── 引擎官方文档    （现场查阅）
```

设计原则：

- **执行者，不是讲师。** 交付的是文档、表格、代码和规范，而不只是建议。
- **少提问，每个问题都附推荐答案。** 其他内容都用标注清楚的默认值，你可以随时改。
- **按需加载。** 每个 `SKILL.md` 只是简短的路由，详细知识在需要时才读取。
- **知识与引擎无关。** 不内置任何引擎 API，因为引擎更新太快。
- **伦理底线。** 不做欺骗性付费，不做针对未成年人的机制。

## 安装

### Antigravity

克隆到全局插件目录：

```bash
git clone https://github.com/E9C50/game-craft.git ~/.gemini/config/plugins/game-craft
```

Windows 路径为 `%USERPROFILE%\.gemini\config\plugins\game-craft`。安装后，Agent 下一轮对话就会自动加载这些 skill。

### 其他 Agent

`skills/` 下的每个文件夹都是标准格式的 skill（带 YAML 头信息的 `SKILL.md`，加上它链接的参考文件），可以直接复制到支持这种格式的其他 Agent 中使用。

## 仓库结构

```
game-craft/
├── plugin.json
└── skills/
    ├── game-director/   SKILL.md · protocol/ · production/ · engine/ · architecture/ · templates/
    ├── game-design/     SKILL.md · references/ · genres/ · templates/ · checklists/ · SOURCES.md
    ├── game-art/        SKILL.md · references/ · styles/ · templates/ · checklists/ · SOURCES.md
    └── game-business/   SKILL.md · references/ · templates/ · checklists/ · SOURCES.md
```

## 资料来源与版权

知识提炼自约五十本游戏设计、美术、动画、渲染、制作管理和商业领域的经典书籍和论文，每个 skill 的 `SOURCES.md` 里都列出了具体书目。所有内容都**用我们自己的话重新撰写**，注明参考的书名和章节，不包含任何原文摘录。本仓库不包含任何书籍文件或从书中提取的文本。请购买正版，这些书都值得。

## 路线图

- [x] 插件骨架、总监执行协议、引擎协议
- [ ] game-design 与 game-director 知识模块
- [ ] game-art 模块与四种风格专项
- [ ] game-business 模块
- [ ] 品类手册
- [ ] 端到端测试项目与回归测试场景
