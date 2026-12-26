# LexiPrism

> **不是又一个“Prompt 润色器”，而是一个「意图编译器（Intent Compiler）」——把外行的模糊灵感编译为可控的领域中间表示（Domain IR）与多引擎可执行指令，并用大白话 Diff 支撑多轮精准返修。**

LexiPrism 将口语化、模糊的自然语言想法，折射编译为**模型无关的领域中间表示（`IntentIR`）**，输出**多引擎可执行专业指令（T2V / 双段 Keyframe+I2V / T2I）**与**通俗画面预告及术语对照表**，并支持**锁定未提及维度的多轮精准增量返修**。

[English](./README.md) | 简体中文

---

## 核心创新与开源贡献

相较于“单轮调大模型润色文本”的传统提示词工具，LexiPrism 在架构、交互、语义转译、工程护栏与交付形态上提出了 5 项核心范式升级：

| 对比维度 | 现有主流工具的痛点 | LexiPrism 的核心创新与贡献 |
| :--- | :--- | :--- |
| **1. 架构范式**<br>*(核心壁垒)* | 大白话直接生成一整段英文，与单一模型强耦合；换一个引擎或切图生视频工作流即失效。 | **编译器解耦架构（`IntentIR` + `Target-Model Compiler`）**：前端将口语需求重构为模型无关的结构化 `IntentIR`，后端按目标引擎方言精准编译（特别是**双段动画流自动拆分**：Keyframe 剔除未来动作，I2V Motion 仅输出变化量 Delta，解决图生视频重绘变脸痛点）。 |
| **2. 交互范式**<br>*(产品体验)* | 单轮黑盒输出大量外行看不懂的英文；微调一处后整段重写，导致画风与角色漂移。 | **双栏可逆解释 + 槽位级“锁定式增量返修”**：同步输出“给 AI 的专业指令”与“给用户的通俗预告 + 行话对照表”；多轮返修仅 Patch 受影响维度、锁定未提及维度、显式输出 **Diff** 并支持一键回滚，把抽卡变成可控的“导演监制”。 |
| **3. 语义转译**<br>*(质量上限)* | 易堆砌 `8k`、`masterpiece`、`cinematic`、`epic` 等旧式无效标签或空洞情绪词，现代视频模型难以响应。 | **物理化转译（Physically Grounded Compilation）+ 咒语清洗**：强制将抽象情绪词翻译为“摄影机或渲染引擎可执行的视觉物理现象”（景别比例、负空间、次级运动、冲击帧、高定剪裁面料），并自动剥离旧式低信噪比标签。 |
| **4. 工程护栏**<br>*(降低废片率)* | 缺乏物理常识与动态预算校验，常在 5 秒单镜头内塞入互斥运镜或复杂多人缠斗导致畸变崩坏。 | **动态预算与保真度守门员（Motion Budget & Drift Guard）**：通过 `intent_lock` 防语义漂移，在输出前拦截互斥运镜、动作超载与缺少角色一致性锚点的问题。 |
| **5. 交付形态**<br>*(生态复用)* | 局限于零散聊天提示词片段，或重型闭源 SaaS。 | **零依赖三形态一体**：同一套方法论与 6 大可插拔行业词库，开箱即提供**本地可视化 Web 工作台**、**交互式 Python CLI/SDK**（兼容任意 OpenAI 接口及本地 Ollama）与**标准 Agent Skill (`SKILL.md`)**，可直接挂载至各类 Coding / Creative Agent。 |

### 编译管线

```mermaid
flowchart LR
    A["口语化需求"] --> B["01 意图诊断 & 双模态路由"]
    B --> C["02 领域词库召回<br/>domains/*/lexicon.json"]
    C --> D["03 Domain IR 重构<br/>IntentIR"]
    D --> E["04 多引擎方言编译<br/>T2V / Keyframe+I2V / T2I"]
    E --> F["05 保真与预算质检<br/>Drift Guard"]
    F --> G["专业指令 + 通俗解释"]
    G -- "锁定式增量返修 + Diff" --> D
```

---

## 样本展示（Showcase）

以下两段样本均为使用 **LexiPrism 仅经过一轮 Prompt 优化**后，通过 **Kling 4.5 Preview** 直接生成的 **5s · 480p** 实测样本视频：

| 样本 | 原始口语输入 | 生成规格 | 视频文件 |
| :--- | :--- | :--- | :--- |
| **Demo 1 · 2D 水墨山崖激斗** | *“水浒传人物，2d水墨风，炫酷特效打斗”* | Kling 4.5 Preview · 5s · 480p（仅一轮优化） | [`assets/showcase/demo1.mp4`](./assets/showcase/demo1.mp4) |
| **Demo 2 · 风雪山神庙水墨长枪破空斩** | *“水浒传人物，2d水墨风，炫酷特效打斗”* | Kling 4.5 Preview · 5s · 480p（仅一轮优化） | [`assets/showcase/demo2.mp4`](./assets/showcase/demo2.mp4) |

<video src="https://github.com/C1ove-ai/LexiPrism/raw/main/assets/showcase/demo1.mp4" controls width="100%"></video>

<video src="https://github.com/C1ove-ai/LexiPrism/raw/main/assets/showcase/demo2.mp4" controls width="100%"></video>

---

## 快速开始

核心代码基于 **Python 3.10+ 标准库** 实现，无需安装第三方依赖。

### 1. 本地可视化 Web 工作台

```bash
python web_app.py
```

默认打开 `http://127.0.0.1:8765`：
- 默认英文界面与瑞士浅色主题，顶部支持一键切换 **EN / 中文** 与 **浅色 / 暗黑**；
- 无需 API Key 即可使用内置离线 Demo 引擎体验完整首轮编译、多轮 Diff 返修、版本回滚、词库检索与导出；
- 点击右上角 **⚙** 可热配置任意 OpenAI-Compatible 接口（DeepSeek、OpenAI、通义千问、本地 Ollama 等），仅保存在本地进程内存中。

### 2. 交互式命令行（CLI）

```bash
# 离线 Demo 模式
python cli.py --demo

# 接入外部大模型（复制 .env.example 为 .env 并填写 LLM_API_KEY）
python cli.py
```

常用交互命令：`/mode t2v | dual | t2i | all`、`/undo`、`/ir`、`/history`、`/export`、`满意`。

### 3. 作为 Agent Skill 使用

标准技能包位于 [`skills/lexiprism/`](./skills/lexiprism/)，可直接复制到对应 Agent 的 skills 目录加载使用。

---

## 内置领域包（Domain Packs）

支持通过 `domains/<domain_id>/lexicon.json` 扩展任意专业领域，并可在 Web 工作台内实时切换、搜索与注入：

| 领域包 | 路径 | 覆盖方向 |
| :--- | :--- | :--- |
| **AIGC 视频、动画与视觉概念** | [`domains/aigc/lexicon.json`](./domains/aigc/lexicon.json) | 情绪物理化、14 种画风配方、高定与服饰造型、运镜与动作特效、防崩坏反模式 |
| **商业电商与静物广告摄影** | [`domains/ecommerce_photo/lexicon.json`](./domains/ecommerce_photo/lexicon.json) | 柔光箱勾边、焦散光影、高速水花凝固、微距凝露、洞石展台、镜面反射 |
| **UI / UX 与前端设计系统** | [`domains/ui_design/lexicon.json`](./domains/ui_design/lexicon.json) | 黑曜石分层描边、Bento 网格与 8pt 留白、弹簧微动效、排版层级 |
| **建筑、室内空间与环境渲染** | [`domains/architecture/lexicon.json`](./domains/architecture/lexicon.json) | 侘寂微水泥、暗藏洗墙灯带、参数化表皮、24mm 移轴两点矫正透视 |
| **AI 音乐编曲（Suno / Udio）** | [`domains/music_audio/lexicon.json`](./domains/music_audio/lexicon.json) | 古风民乐与史诗打击乐、Lo-Fi 鼓点与电钢琴和弦、午夜爵士、侧链合成器波 |
| **软件工程与系统架构** | [`domains/coding/lexicon.json`](./domains/coding/lexicon.json) | 闭环自适应节流、令牌桶、虚拟滚动与乐观更新、六边形架构、幂等键、请求合并 |

更多扩展规范请参阅 [`CONTRIBUTING.md`](./CONTRIBUTING.md)。

---

## 运行测试

```bash
python -m unittest discover -s tests -v
```

## License

[MIT](./LICENSE)
