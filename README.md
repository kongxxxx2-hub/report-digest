# Report Digest

将冗长的研报/财报/产业分析，浓缩为一份极具洞察力的**投研备忘录**，并渲染为精美的深色主题图片。

![template](examples/template.png)

## 特点

- **Zero Fabrication** — 绝对忠于原文，零幻觉，零脑补
- **投研视角** — 不是机械摘要，而是像顶级基金经理一样拆解核心逻辑
- **Syntax Toolkit** — 用 `=` `→` `+` 构建极致骨感的推导链
- **降维打击引用框** — 把复杂行业逻辑一句话讲透
- **图片输出** — Markdown → HTML → PNG，深色主题，适合手机阅读和分享

## 快速开始

### 方式一：纯 Prompt（适用于任何 LLM）

1. 复制 [`prompt.md`](prompt.md) 的内容
2. 粘贴到 ChatGPT / Claude / Kimi / DeepSeek 等对话框中
3. 发送研报/文章/截图，即可获得格式化的投研备忘录

### 方式二：Prompt + 图片渲染

在方式一的基础上，将 LLM 输出的 Markdown 渲染为图片：

```bash
# 安装依赖
pip install markdown playwright
playwright install chromium

# 渲染
python render.py output.md result.png
```

### 方式三：ClawdBot Skill（全自动）

如果你使用 [ClawdBot](https://clawdbot.com)，可以将整个流程自动化：

1. 将 `prompt.md` 和 `render.py` 放入 `~/.clawdbot/skills/report-digest/` 目录
2. 发送研报给 ClawdBot → 自动生成备忘录 → 渲染为图片 → 发回 Telegram

## 输出格式

```
> [来源横幅：1-2 句来源上下文]

# 主题：来源名称

## 1. 核心定调 (The Bottom Line)
📌 研报溯源 + 💡 终极洞察

## 2. 深度推演 Q&A
### Q1-Q5: 直击灵魂的问题
- **核心词** = / → / + 推导链 + 解释
> 用大白话说就是 → 降维打击

---
文档生成时间 | 来源信息
```

## 渲染样式

| 元素 | 颜色 |
|------|------|
| 背景 | 深蓝渐变 `#1a1a2e` → `#0f3460` |
| 标题 | 暖红 `#e8564a` |
| 章节标题 | 青色 `#00d4aa` |
| 问题标题 / 加粗 | 金色 `#ffd700` |
| 引用框 | 暖橙边框 + 深色背景 |
| 正文 | 浅灰 `#e0e0e0` |

## 适用场景

- 券商/投行研报速读
- 财报电话会纪要提炼
- 产业链深度报告摘要
- 宏观策略报告浓缩
- 任何需要快速抓住核心逻辑的长文

## License

MIT
