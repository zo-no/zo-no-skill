---
name: skill-manager
description: 整理和迭代项目中的 Skills，分析每个 Skill 的使用价值，给出保留或删除的推荐建议，并执行用户的删除决策
---

# skill-manager

## Description
技能管理器 - 整理和迭代项目中的 Skills，分析每个 Skill 的使用价值，给出保留或删除的推荐建议，并执行用户的删除决策。

## Key Principles
- **分析驱动**: 基于 Skill 的功能描述、使用频率、与其他 Skill 的重叠度给出客观建议
- **用户决策**: 最终删除权交给用户，不自动删除任何 Skill
- **安全第一**: 删除前确认 Skill 路径，避免误删重要文件
- **可追溯**: 记录删除操作，便于后续恢复

## Process

### 1. 扫描所有 Skills
搜索项目中的所有 Skill 位置：
- 项目根目录: `.claude/skills/`
- 子目录: `*/.claude/skills/`

### 2. 分析每个 Skill
对每个 Skill 进行分析：
- **功能**: Skill 的核心用途
- **唯一性**: 是否与其他 Skill 功能重叠
- **使用场景**: 适用频率和范围
- **维护状态**: 是否完整、可用

### 3. 给出推荐
推荐等级：
- **🔴 建议删除**: 功能重复、已废弃、无实际使用价值
- **🟡 考虑删除**: 使用频率低、功能可被其他 Skill 替代
- **🟢 建议保留**: 功能独特、使用频率高、核心价值 Skill

### 4. 用户决策
- 展示所有 Skill 及推荐
- 询问用户要删除哪些 Skill
- 支持批量选择和单个确认

### 5. 执行删除
- 列出要删除的 Skill 清单
- 用户最终确认
- 执行删除并记录日志

## Output Format

### Skill 分析表

| Skill | 位置 | 功能 | 推荐 | 理由 |
|-------|------|------|------|------|
| skill-name | 路径 | 简短描述 | 🟢/🟡/🔴 | 推荐理由 |

### 删除确认清单

```
即将删除以下 Skills:
1. [skill-name] - 理由
2. [skill-name] - 理由

确认删除? (yes/no)
```

## Example Analysis

### 分析示例

| Skill | 位置 | 功能 | 推荐 | 理由 |
|-------|------|------|------|------|
| deep-research | `.claude/skills/` | 深度调研 | 🟢 保留 | 功能独特，系统化调研流程 |
| text-polish | `.claude/skills/` | 文本润色 | 🟢 保留 | 与 deep-research 互补，专注基础修正 |
| json-canvas | `.claude/skills/` | Canvas 文件 | 🟢 保留 | Obsidian 生态核心工具 |
| obsidian-markdown | `.claude/skills/` | Markdown | 🟢 保留 | 高频使用，Obsidian 基础 |
| time-tracking | `日记/.claude/skills/` | 时间追踪 | 🟢 保留 | 日记工作流核心 |
| diary-organizer | `日记/.claude/skills/` | 日记整理 | 🟢 保留 | 与 time-tracking 配合 |
| quick-journal | `日记/.claude/skills/` | 快速记录 | 🟡 考虑 | 功能简单，可被 diary-organizer 替代 |
| video-study-notes | `.claude/skills/` | 视频笔记 | 🔴 删除 | 长期未使用，功能单一 |

## Usage

用户使用 `/skill-manager` 或说出"整理 skills"时激活。

### 交互流程

```
[User]: 整理 skills

[Claude]:
## Skill 分析报告

找到 8 个 Skills:

...分析表...

推荐删除: video-study-notes
考虑删除: quick-journal
建议保留: 其他 6 个

您想要删除哪些 Skills?
- 输入数字 (如: 1,3,5)
- 或输入 "all" 删除所有推荐删除的
- 或输入 "skip" 跳过删除

[User]: 1,3

[Claude]:
即将删除:
1. video-study-notes - 长期未使用，功能单一
2. quick-journal - 可被 diary-organizer 替代

确认删除? (yes/no)

[User]: yes

[Claude]:
✅ 已删除:
- video-study-notes
- quick-journal

当前剩余 6 个 Skills。
```

## Notes
- Skill 删除是永久性的，请谨慎决策
- 如果不确定，建议先保留，后续再评估
- 可考虑将不用的 Skill 移动到归档目录而非直接删除
