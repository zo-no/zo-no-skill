# text-organizer

智能文本整理助手 - 将零散的文本内容（播客转录、会议记录、阅读笔记、个人想法）转化为结构化的大纲和要点。

## 功能

- 📝 支持多种输入源：URL、YouTube、本地文件、剪贴板
- 🎯 输出格式：大纲 + 要点（层级化、易扫读）
- 📥 自动保存到收集箱：`1-收集箱📥/`
- 🏷️ 智能分类和标签建议
- ⏱️ 记录整理时间（可选集成 day-reflection）

## 使用方式

```bash
# 方式1：直接提供 URL
/text-organizer https://example.com/podcast-transcript

# 方式2：指定本地文件
/text-organizer path/to/file.md

# 方式3：YouTube 视频
/text-organizer https://youtube.com/watch?v=xxxxx

# 方式4：交互模式（推荐）
/text-organizer
```

## 输出示例

```markdown
---
title: OpenClaw 实验手记
source: https://shishufeng.com/episode/openclaw/transcript
type: 播客转录
tags: [AI, Agent, 具身智能]
organized_at: 2026-03-02 15:30
---

# OpenClaw 实验手记

## 核心观点

1. **具身智能是 AI 的下一阶段**
   - 本地 AI 需要文件系统控制权
   - 真实世界约束下的学习更有价值
   - 商业 AI vs 野生 AI 的权衡

2. **当前技术成熟度**
   - 安装复杂度高（类似早期 Stable Diffusion）
   - 幻觉问题严重
   - 自我修改导致不稳定

## 关键细节

### 硬件投资
- Mac mini 4000+ 元（16GB + SSD）
- 目的：本地运行 AI Agent

### 主要问题
- [ ] 安装失败 20+ 次
- [ ] AI 编造不存在的命令
- [ ] 自我修改导致系统崩溃

### 突破时刻
> 当 OpenClaw 遇到权限限制时，它自主发现了命令行替代方案，并记录下来供未来使用。

## 行动项

- [ ] 关注 OpenClaw 社区更新
- [ ] 学习基础 CLI 知识（npm, brew, curl）
- [ ] 定期备份配置文件

## 相关资源

- 播客原文：https://shishufeng.com/episode/openclaw/transcript
- OpenClaw GitHub：[待补充]
- 相关笔记：[[AI Agent 发展史]]

---
*整理耗时：约 5 分钟*
```

## 配置选项

可以在使用时指定：

- `--style`: 输出风格（学术/科普/技术/叙事）
- `--depth`: 详细程度（简要/标准/深度）
- `--no-save`: 不保存到收集箱，仅输出
- `--lang`: 语言（中文/英文）

## 工作流程

1. **输入识别**：判断输入类型（URL/文件/YouTube）
2. **内容提取**：获取原始文本内容
3. **结构分析**：
   - 识别主题和论点
   - 提取关键信息
   - 发现逻辑关系
4. **大纲生成**：
   - 多层级结构
   - 核心观点 + 支撑细节
   - 行动项提取
5. **元数据补充**：
   - 来源标注
   - 标签建议
   - 时间记录
6. **保存到收集箱**：
   - 文件命名：`{date}-{title}.md`
   - 自动添加 frontmatter
   - 可选：记录到时间日志

## 与其他 skill 的集成

- `obsidian-markdown`: 生成 Obsidian 友好的格式
- `day-reflection`: 记录学习/整理时间
- `diary-builder`: 可作为日志素材来源

## 技术实现

- 使用 WebFetch 获取网页内容
- 使用 YouTube MCP 工具获取视频字幕
- 使用 Claude 的长文本理解能力进行结构化分析
- 智能生成 frontmatter 和标签

## 未来增强

- [ ] 支持批量处理（多个 URL 一次性整理）
- [ ] 自动识别重复内容并合并
- [ ] 与 Obsidian Dataview 集成（自动更新索引）
- [ ] 支持自定义模板
- [ ] 多语言内容自动翻译
