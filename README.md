# LexiPrism

**面向创作者与 Agent 的领域意图编译器（Domain-Aware Intent Compiler）。**

LexiPrism 将口语化、模糊的自然语言想法，折射编译为**模型无关的领域中间表示（Domain IR）**，输出**多引擎可执行专业指令（T2V / 双段 Keyframe+I2V / T2I）**与**通俗画面预告及术语对照表**，并支持**锁定未提及维度的多轮精准增量返修**。

[English](./README_EN.md) | 简体中文

---

## 核心设计

| 维度 | 传统提示词润色 | LexiPrism |
| :--- | :--- | :--- |
| **架构解耦** | 原文直接改写为单一模型文本 | 引入 `IntentIR` 中间表示，后端一键编译为 `T2V`、`Keyframe + I2V` 双段流与 `T2I` 方言 |
| **多轮可控性** | 二次修改易导致整体画风与角色漂移 | 槽位级锁定式增量返修，仅修改受影响维度并输出变更 Diff，支持版本切换与一键回滚 |
| **双向可读性** | 仅输出外行难以核对的英文长文本 | 同步呈现“给 AI 的专业指令”与“给用户的通俗预告 + 行话对照表 + 默认补全说明” |
| **物理化转译** | 易堆砌 `8k`、`masterpiece`、`epic` 等低效标签 | 将抽象情绪转化为摄影机与渲染引擎可执行的物理/光学参数，自动清洗旧式无效标签 |
| **防崩坏护栏** | 缺乏单镜头动态预算与冲突校验 | `DriftGuardValidator` 校验意图覆盖、运镜冲突、动作预算与主体一致性锚点 |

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
- 内置 **浅色 / 暗黑** 双主题切换；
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
