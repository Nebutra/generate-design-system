<div align="center">

# generate-design-system

**输入真实证据，输出可生产的系统。**

根据产品上下文、用户意图、技术约束和现有视觉证据，交付一套人和 Agent 都能真正使用的完整专业 Design System。

[![Agent Skill](https://img.shields.io/badge/agent%20skill-Codex%20%7C%20Claude%20Code-176F70?style=flat-square)](#安装)
[![Tokens](https://img.shields.io/badge/tokens-DTCG%20compatible-E8A85F?style=flat-square)](references/delivery-contract.md)
[![Python](https://img.shields.io/badge/tools-Python%203%20stdlib-344144?style=flat-square)](scripts/)
[![License](https://img.shields.io/badge/license-MIT-68D2A3?style=flat-square)](LICENSE)

[English](README.md) · **简体中文** · [日本語](README.ja.md)

</div>

---

![使用该技能交付的 Carina Design System Explorer](docs/assets/carina-design-system.png)

## 为什么需要它

多数“做一套 Design System”的任务会停在两个不完整的结果之一：

- 有漂亮展示稿，却没有可靠 Token、组件状态、工程适配和测试；
- 有一份 JSON Token，却没有产品实证、交互行为和视觉判断。

这个技能要求 Agent 像真正的设计系统团队一样工作：先读项目，声明交付契约，建立唯一 Token 数据源，设计组件行为，生产可交互 Explorer 和产品 Demo，接入目标技术栈，并验证真正交付的内容。

它不携带固定配色、偏爱字体、默认 SaaS 布局或上一个项目的品牌身份。每套系统必须适配自己的用户、工作流、平台、语言和工程现实。

## 通常交付什么

交付物按项目选择，典型的便携式 Web Design System 包括：

| 层级 | 交付物 |
| --- | --- |
| 系统规范 | `DESIGN.md`、设计原则、语调、证据边界、禁止事项 |
| 色彩证据 | `COLOR-SCIENCE.md`、感知色彩方法、语义角色、对比度 |
| 唯一数据源 | DTCG 兼容的 `design-tokens.json` |
| Web 消费格式 | `variables.css`、Tailwind v4 `@theme`、类型化主题对象 |
| 产品实证 | 可交互 `design-system.html` 和代表性 `demo.html` |
| Agent 契约 | 真实精简的 Compact 与完整的 Extended 版本 |
| 生态适配 | Astryx、React、SwiftUI、Android、Flutter 或原生资源，按需选择 |
| 资产 | 字体、许可证、图片和生成数据 |
| 质量证据 | JSON、Token、无障碍、浏览器、响应式、字体和适配器验证 |

完整不等于机械堆文件。每项必须标记为 `required`、`optional`、`not applicable` 或 `external handoff`，所有省略都要说明理由。

## 工作流

```mermaid
flowchart LR
    A[项目证据<br/>与用户意图] --> B[交付契约]
    B --> C[设计论点<br/>与 Foundations]
    C --> D[唯一 Token 数据源]
    D --> E[组件、状态<br/>与行为]
    E --> F[Explorer<br/>与产品 Demo]
    F --> G[框架和平台适配]
    G --> H[代码、浏览器<br/>与无障碍验证]
    H -->|发现问题| C
    H --> I[如实交付]
```

## 安装

### Codex

```bash
git clone https://github.com/Nebutra/generate-design-system.git ~/.codex/skills/generate-design-system
```

### Claude Code

```bash
git clone https://github.com/Nebutra/generate-design-system.git ~/.claude/skills/generate-design-system
```

### 跨 Agent 共享

```bash
git clone https://github.com/Nebutra/generate-design-system.git ~/workspace/share/skills/generate-design-system
ln -s ~/workspace/share/skills/generate-design-system ~/.agents/skills/generate-design-system
```

## 快速开始

在 Agent 会话中输入：

```text
使用 $generate-design-system 研究这个仓库，并针对产品和用户交付一套
完整、专业、可生产的 Design System。
```

重构现有系统：

```text
使用 $generate-design-system 审计当前 UI，保留有效部分，替换不合理部分，
并完成工程迁移，确保 Tokens、代码、文档和 Demo 不发生漂移。
```

## 内置工具

扫描陌生项目：

```bash
python3 scripts/scan_design_context.py /path/to/project
```

验证便携式交付：

```bash
python3 scripts/validate_delivery.py ./design-system \
  --require-tailwind \
  --require-demo \
  --require-compact-extended \
  --require-adapter astryx
```

验证器会检查必需物料、JSON、DTCG Token、HTML 本地引用、Compact/Extended 配对、复制/下载/焦点交互、占位内容、字体和许可证。

## 质量底线

技能明确禁止：

- 从无关项目复制配色、字体、隐喻和布局；
- 默认使用紫蓝渐变、玻璃拟态、装饰光球或卡片堆砌；
- JSON、CSS、Tailwind、框架适配和文档中的 Token 静默漂移；
- 在多语言产品中忽略 CJK 和混排策略；
- 伪造用户研究、合规结论、字体授权或兼容性验证；
- 留下 TODO、假交互、失效下载、缺失许可证、旧资产或不完整状态；
- 用户要求文件交付时只给计划，不完成实现、渲染和测试。

## 实证

上方截图来自使用本技能契约生产的真实 Carina Design System。该便携式交付已通过内置验证器，包括 Compact/Extended、交互 Explorer、产品 Demo、CSS Variables、Tailwind v4、Astryx、三套本地字体及许可证。

目标不是让所有项目都长得像 Carina，而是让每个项目都拥有同等完整、可检查、可实现的设计证据。

## License

MIT，详见 [LICENSE](LICENSE)。
