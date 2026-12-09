# html-slides

> 面向组会汇报、技术分享与论文解读的 **零 CDN 离线 16:9 HTML 演示文稿 Agent Skill**。  
> Self-contained, offline-ready 16:9 browser HTML presentations with editorial inline SVG diagrams, PowerPoint-style step reveals, live visual overview, and natural spoken script sync.

---

## 核心特性 (Features)

- **完全离线、零外部依赖**：基于 `1280×720` 等比自适应舞台与跨平台系统字体栈（macOS / Windows / Linux），无需联网、不依赖 CDN，打开浏览器即可演示，支持 `Ctrl+P` / 一键导出精确分页保色 PDF。
- **编辑风内联 SVG 架构图**：融合 [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) 的绘图规范（≤ 9 节点、≤ 12 连线、1–2 个焦点强调色、正交圆角折线、标签底色遮罩与可读字号底线），用 `.svg-math` + `<tspan>` 替代模糊的 Unicode 上下标，保证公式与架构图在任意分辨率下清晰锐利。
- **SVG 与真实图像各司其职**：区分“参考架构图忠实重绘 / 实测图与论文图表裁剪直嵌 / 封面模板与 Logo 复用 / 红框批注精准修图”四类需求；本地资源统一存放在 `assets/` 下保持可移植。
- **PPT 级动态演播体验**：通过语义化的 `byId('slide-id')` 编排分步显现动画（对 SVG 分组采用安全的 `.anim-svg` 纯透明度动画，不破坏 `translate` 定位），底部进度条自动计算。
- **PPT 风格 16:9 实景缩略图总览 (`G`)**：实时克隆每页真实排版、图像与矢量图（自动隔离 `<defs>` ID 冲突），支持点击任意页面快速跳转。
- **可隐藏控制栏 (`H`)**：支持快捷键与按钮隐藏底部浮窗并自动放大画布，附带恢复提示浮窗与右下角唤醒按钮。
- **零依赖自动校验脚本**：内置 `scripts/validate_deck.py`，自动检查页数、SVG XML 合法性、重复/悬空 ID、Unicode 上下标残留、SVG `.anim-step` 误用、缺失 `viewBox`、本地图片断链及外部 CDN 泄漏。
- **配套口语化汇报稿**：可选生成与 `[点击]` 动画卡点一一对应的演讲逐字稿，页面文案与口播稿均去除模板化“AI 腔”。

---

## 快捷键一览 (Keyboard Shortcuts)

| 按键 / 操作 | 功能 |
| :--- | :--- |
| `→` / `Space` / `PageDown` / 点击画布 | 下一步（全部展开后自动翻到下一页） |
| `←` / `PageUp` | 上一步（退回本页开头后回到上一页） |
| `↑` / `↓`（或 `Shift + ←/→`） | 跳过单页内动画，直接切换上一页 / 下一页 |
| `A` | 立即展开当前页全部内容 |
| `M` | 开启 / 关闭逐步动画模式 |
| `G` | 打开 / 关闭 PPT 风格 **16:9 实景缩略图总览** |
| `F` | 切换全屏演示 |
| `H`（或点击底栏 `隐藏 [H]`） | 隐藏 / 显示底部控制栏并扩大画布空间 |
| `Home` / `End` / `Esc` | 跳到首页 / 末页 / 关闭总览 |
| `导出 PDF` / `Ctrl+P` | 以 `1280×720` 全展开保色模式打印或导出 PDF |

---

## 安装与使用 (Installation & Usage)

### 1. 安装到全局 Skills 目录

在 Claude Code / Antigravity / Codex 等支持 `SKILL.md` 的 Agent 工具中使用：

**Windows (PowerShell):**
```powershell
git clone https://github.com/Davidlaizz/html-slides.git "$env:USERPROFILE\.agents\skills\html-slides"
```

**macOS / Linux:**
```bash
git clone https://github.com/Davidlaizz/html-slides.git ~/.agents/skills/html-slides
```

*(可选)* 如需使用完整的 54 种专精图型规范，可同时安装 [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)。未安装时，`html-slides` 内置的 [`references/diagram-design-guide.md`](references/diagram-design-guide.md) 也可独立完成标准架构与流程绘图。

### 2. 在对话中触发

新开对话后直接提需求即可自动触发，例如：
- “帮我做一个介绍 XXX 的 HTML 组会汇报”
- “把这篇论文 / 这份笔记做成 16:9 交互式 PPT”
- “基于这几张架构图和实测对比图，整理一份技术分享幻灯片并配口播稿”

---

## 目录结构 (Repository Structure)

```text
html-slides/
├── SKILL.md                              # Skill 主规范：工作流、版式原型、图像与修改纪律
├── assets/
│   └── deck-shell-template.html          # 可直接复制使用的 16:9 舞台、样式与交互运行时外壳
├── references/
│   └── diagram-design-guide.md           # 集成 diagram-design 的 16:9 离线 SVG 绘图指南
├── scripts/
│   └── validate_deck.py                  # 零依赖 Python 幻灯片自检脚本
├── README.md
└── LICENSE
```

---

## 自动校验 (Validation)

生成或修改任意幻灯片 HTML 后，可运行内置校验器检查结构与离线合规性：

```bash
python scripts/validate_deck.py path/to/your_presentation.html
```

校验输出 `RESULT: PASS` 即表示：SVG XML 合法、无重复或悬空 ID、无 SVG Unicode 上下标残留、无本地资源断链、无外部 CDN 资源加载。

---

## 致谢 (Acknowledgments)

- 编辑风 SVG 架构图设计规范融合自 [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)。

## License

MIT © 2026 [Davidlaizz](https://github.com/Davidlaizz)
