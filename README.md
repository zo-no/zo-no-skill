# zo-no-skill

Claude Code 写作相关 Skill 合集。

## 写作 Skills

| Skill | 描述 | 目录 |
|-------|------|------|
| `writing-pipeline` | 文章写作流水线，四阶段系统优化草稿 | `writing-skills/writing-pipeline/` |
| `article-optimizer` | 专业文章优化，7维度深度分析 | `writing-skills/article-optimizer/` |
| `tech-share-writing` | 技术分享写作风格指南，去AI味 | `writing-skills/tech-share-writing/` |
| `text-organizer` | 智能文本整理，播客/会议记录结构化 | `writing-skills/text-organizer/` |
| `diary-builder` | 柳比歇夫日志格式化，补全时间线 | `writing-skills/diary-builder/` |
| `deep-research` | 深度调研，结构化访谈产出报告 | `writing-skills/deep-research/` |

## 使用方式

每个 skill 目录包含：
- `SKILL.md` — skill 的描述、用途和能力说明
- `prompt.md` — skill 的完整 prompt（部分 skill 有）

将 skill 目录复制到你的项目 `.claude/skills/` 下即可使用。

## Skill 说明

### writing-pipeline
文章写作四阶段流水线：
1. **Phase 1** 风格定调（诊断）
2. **Phase 2** 结构诊断（分析）
3. **Phase 3** 按诊断改写
4. **Phase 4** 收尾润色

每步完成后暂停确认，利用编辑器 diff 追踪改动。

### article-optimizer
从 7 个维度分析文章：结构、可读性、连贯性、受众适配、视觉元素、参与度、SEO。提供具体可执行的改进建议，不直接重写。

### tech-share-writing
基于真实写作习惯沉淀的风格指南。核心：叙事性段落、大段落连贯表达、具体场景细节、层次递进、口语化但专业。适合公司内部技术分享。

### text-organizer
将零散文本（播客转录、会议记录、阅读笔记）转化为结构化大纲。支持 URL、YouTube、本地文件输入，自动保存到 Obsidian 收集箱。

### diary-builder
柳比歇夫日志格式化中间件。识别 GetSeed 录音笔输出或手动记录，通过交互式追问补全时间线，生成标准化时间日志。

### deep-research
通过结构化访谈和多维度分析（SWOT、5Why、利益相关方分析）产出 3000-5000 字深度调研报告。
