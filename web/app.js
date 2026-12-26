(() => {
  const I18N = {
    en: {
      brandSub: "Intent Compiler · Plain Ideas → Domain IR → Engine-Ready Prompts",
      domainLabel: "Domain",
      lexiconBtn: "Lexicon",
      themeLight: "Light",
      themeDark: "Dark",
      modAuto: "Auto",
      modVideo: "Video",
      modImage: "Image",
      newBtn: "+ New",
      step1: "Intent Diagnosis",
      step2: "Lexicon Recall",
      step3: "Domain IR",
      step4: "Dialect Compile",
      step5: "Drift Guard",
      leftHead: "Session & Incremental Revisions",
      undoBtn: "↶ Undo",
      heroTitle: "Refract rough ideas into<br/>engine-ready precision prompts",
      heroDesc:
        "Describe your vision in plain language. LexiPrism compiles it into a structured <strong>Domain IR</strong>, outputs <strong>multi-engine professional prompts</strong> alongside a <strong>plain-language preview &amp; jargon glossary</strong>, and locks untouched dimensions across multi-round revisions.",
      presetsLabel: "Try a showcase prompt",
      rightHead: "Compiled Prompts & Plain Explanation",
      exportBtn: "✓ Finalize & Export",
      emptyTitle: "Ready to compile your first Domain IR",
      emptyDesc:
        "Enter a rough description on the left or pick a showcase preset to inspect engine-specific prompts, plain previews, interactive glossary cards, and Drift Guard scores.",
      statDomainsLabel: "Domain Packs",
      statTermsLabel: "Curated Terms",
      statDialectsLabel: "Target Dialects",
      part1Tag: "PART 01 · AI-READY PROMPTS",
      part2Tag: "PART 02 · PLAIN EXPLANATION & GLOSSARY",
      tabT2V: "T2V Video",
      tabDual: "Keyframe + I2V",
      tabT2I: "T2I Still",
      tweakTip: 'Click "Tweak" on any term card to revise that slot',
      previewKicker: "Visual Preview (Plain Language)",
      termsKicker: "High-Leverage Terminology Glossary (Jargon ↔ Plain)",
      assumptionsKicker: "Auto-Filled Defaults (Revise Anytime on the Left)",
      warningsKicker: "Guardrail & Motion Budget Notices",
      closeBtn: "✕ Close",
      modalTitle: "LLM API Configuration",
      modalSub: "Works with any OpenAI-compatible endpoint. Changes apply immediately.",
      modelField: "Model Name",
      keyField: "API Key (kept in local process memory only)",
      demoCheck: "Use built-in offline Demo engine (zero token cost)",
      saveBtn: "Save & Apply",
      placeholderInit: "Describe your idea in plain language (Enter to compile · Shift+Enter for newline)...",
      placeholderRevise: "What would you like to adjust? Untouched dimensions stay locked...",
      hintInit: "Initial pass creates baseline v1 IntentIR",
      btnCompile: "Compile",
      btnRevise: "Apply Revision",
      btnBusy: "Compiling...",
      offlineDemo: "Offline Demo",
      readyTelemetry: "Ready · Waiting for input",
      runningTelemetry: "Running 5-stage intent compilation...",
      termsUnit: "terms",
      tryArrow: "Try →",
      copyBtn: "Copy",
      copiedToast: "Copied to clipboard",
      tweakBtn: "Tweak",
      injectBtn: "+ Inject",
      quickPrefix: "Suggested Tweaks",
      firstTurnLabel: "Initial Plain Input",
      revTurnLabel: (v) => `Round v${v} Revision`,
      revBanner: (v) => `Incrementally updated to <strong>v${v}</strong> (untouched dimensions locked)`,
      initBanner: (v) => `Compiled <strong>v${v}</strong> specification`,
      followupInit: (v) =>
        `Happy with v${v}? Click "Finalize & Export" above, or describe what to adjust in plain language (other dimensions stay locked).`,
      followupRev: (v) =>
        `Happy with v${v}? Click "Finalize & Export", or continue refining any specific dimension.`,
      scoreLabel: (s) => `Score ${s}/100`,
      t2vBlockLabel: "End-to-End Video Generation · T2V (Veo / Sora / Kling / Runway)",
      kfBlockLabel: "Step 1 · Static Opening Keyframe (Flux / Midjourney)",
      i2vBlockLabel: "Step 2 · Image-to-Video Motion Delta (Prevents Character Drift)",
      t2iBlockLabel: "Still Visual / Character Concept · T2I",
      irBlockLabel: "Model-Agnostic Structured Intermediate Representation · IntentIR JSON",
      tweakDraft: (term) => `Adjust "${term}" to: `,
      lexSearchPlaceholder: "Search keywords or expert terms (e.g., couture, ink, foreshortening, throttle)...",
      fileModeTelemetry: "Note: Opening index.html directly cannot reach the Python backend. Run python web_app.py.",
      domainHint: (name) => `Domain: ${name}`,
      doneTelemetry: (v, hits, ms) => `v${v} compiled · ${hits} lexicon hits · ${ms}ms`,
      hintBaseline: (v) => `Baseline v${v} · Send feedback for locked incremental patch`,
    },
    zh: {
      brandSub: "意图编译器 · 口语需求 → Domain IR → 多引擎专业指令",
      domainLabel: "领域",
      lexiconBtn: "专业词库",
      themeLight: "浅色",
      themeDark: "暗黑",
      modAuto: "自动",
      modVideo: "视频",
      modImage: "图片",
      newBtn: "＋ 新创作",
      step1: "意图诊断",
      step2: "词库召回",
      step3: "Domain IR",
      step4: "方言编译",
      step5: "保真质检",
      leftHead: "创作对话与多轮增量返修",
      undoBtn: "↶ 撤销回滚",
      heroTitle: "把口语化的灵感，<br/>折射编译为精准的专业指令",
      heroDesc:
        "输入自然口语需求，自动补齐垂直行业正交维度并映射为可执行专业术语，同步输出<strong>多引擎专业指令</strong>与<strong>通俗效果预告及术语对照表</strong>；后续返修仅增量更新受影响维度，其余设定锁定不变。",
      presetsLabel: "快速试跑示例",
      rightHead: "编译产物与通俗解释",
      exportBtn: "✓ 定稿并导出",
      emptyTitle: "等待生成第一份 Domain IR",
      emptyDesc:
        "在左侧输入需求或点击示例，这里将同步展示多引擎专业指令、通俗预告、可交互术语卡片与保真质检评分。",
      statDomainsLabel: "垂直行业领域包",
      statTermsLabel: "精选专业词条",
      statDialectsLabel: "目标模型编译方言",
      part1Tag: "PART 01 · 给 AI 的专业指令",
      part2Tag: "PART 02 · 通俗解释与术语对照",
      tabT2V: "T2V 视频",
      tabDual: "双段 Keyframe + I2V",
      tabT2I: "T2I 单帧",
      tweakTip: "点击术语卡片上的「调整」可定点返修",
      previewKicker: "画面成片预告（大白话）",
      termsKicker: "核心高杠杆专业术语对照（行话 ↔ 大白话）",
      assumptionsKicker: "自动补全的默认设定（随时可在左侧修改）",
      warningsKicker: "防崩坏与动态预算提示",
      closeBtn: "✕ 关闭",
      modalTitle: "模型 API 配置",
      modalSub: "兼容任意 OpenAI-Compatible 接口，保存后立即生效",
      modelField: "Model 名称",
      keyField: "API Key（仅存本机进程内存，不写入磁盘）",
      demoCheck: "使用内置离线 Demo 引擎（零 Token 消耗）",
      saveBtn: "保存并生效",
      placeholderInit: "输入你的口语化画面或任务需求（Enter 发送 · Shift+Enter 换行）...",
      placeholderRevise: "不满意哪里？直接输入修改意见（未提及维度保持锁定）...",
      hintInit: "首轮生成将建立 v1 基准 IR",
      btnCompile: "开始编译",
      btnRevise: "提交增量返修",
      btnBusy: "编译中...",
      offlineDemo: "离线 Demo",
      readyTelemetry: "就绪 · 等待输入",
      runningTelemetry: "正在执行 5 阶段意图编译...",
      termsUnit: "词",
      tryArrow: "试跑 →",
      copyBtn: "复制",
      copiedToast: "已复制到剪贴板",
      tweakBtn: "调整",
      injectBtn: "＋ 注入",
      quickPrefix: "推荐微调",
      firstTurnLabel: "首轮输入需求",
      revTurnLabel: (v) => `第 v${v} 轮返修意见`,
      revBanner: (v) => `已增量更新至 <strong>v${v}</strong>（未提及维度已锁定）`,
      initBanner: (v) => `已生成 <strong>v${v}</strong> 编译方案`,
      followupInit: (v) =>
        `满意这一版（v${v}）吗？可点击右上角「定稿并导出」，或直接用大白话告诉我想调整哪里（未提及维度保持锁定）。`,
      followupRev: (v) =>
        `满意这一版（v${v}）吗？可点击右上角「定稿并导出」，或继续输入修改意见进行局部增量返修。`,
      scoreLabel: (s) => `质检 ${s}/100`,
      t2vBlockLabel: "端到端视频生成 · T2V（Veo / Sora / Kling / Runway）",
      kfBlockLabel: "Step 1 · 首帧静态 Keyframe（Flux / Midjourney / 即梦）",
      i2vBlockLabel: "Step 2 · 图生视频动态 I2V Motion（仅描述变化量 Delta）",
      t2iBlockLabel: "单帧视觉大片 / 概念设计 · T2I",
      irBlockLabel: "模型无关结构化中间表示 · IntentIR JSON",
      tweakDraft: (term) => `我想调整「${term}」这个维度的效果，改成：`,
      lexSearchPlaceholder: "搜索大白话关键词或英文术语（如：高定、水墨、透视、限流、侘寂）...",
      fileModeTelemetry: "提示：直接打开 index.html 无法连接本地后端，请运行 python web_app.py",
      domainHint: (name) => `当前领域：${name}`,
      doneTelemetry: (v, hits, ms) => `v${v} 完成 · 命中 ${hits} 条领域词库 · ${ms}ms`,
      hintBaseline: (v) => `当前基准 v${v} · 继续输入触发增量返修`,
    },
  };

  const DOMAIN_NAMES_EN = {
    aigc: "AIGC Video, Animation & Visual Design",
    ecommerce_photo: "Commercial & E-Commerce Photography",
    ui_design: "UI / UX & Design Systems",
    architecture: "Architecture & Interior Rendering",
    music_audio: "AI Music & Audio (Suno / Udio)",
    coding: "Software Engineering & Architecture",
  };

  const DOMAIN_PRESETS = {
    en: {
      aigc: [
        {
          tag: "T2I · Character Manga",
          badgeClass: "badge-img",
          taskType: "image",
          title: "Mythical Bai Ze · Japanese Manga Cover",
          desc: "Avant-garde modern styling × extreme low-angle foreshortening (try revising with Paris Haute Couture next)",
          prompt:
            "I want a Japanese manga-style female character based on the mythical Chinese beast Bai Ze, wearing modern avant-garde fashion, with dramatic perspective and strong visual impact, faithful to the original legend.",
        },
        {
          tag: "T2V / I2V · Ink Sakuga",
          badgeClass: "badge-vid",
          taskType: "video",
          title: "Water Margin · 2D Ink-Wash Action",
          desc: "One-line rough idea → dry-brush feibai strokes + sakuga impact frames + crimson spark shockwave",
          prompt: "Water Margin warrior, 2D Chinese ink-wash style, cool VFX fight",
        },
        {
          tag: "T2V / I2V · Cinematic",
          badgeClass: "badge-vid",
          taskType: "video",
          title: "Misty Bamboo Forest · Sudden Wind",
          desc: "Slow lateral tracking + foreground bokeh + layered secondary motion physics",
          prompt:
            "A 5-second Chinese anime shot of a girl walking with an oiled-paper umbrella in a misty bamboo forest when a sudden breeze lifts leaves into the air, poetic and slightly lonely cinema vibe.",
        },
      ],
      ecommerce_photo: [
        {
          tag: "Studio · Beauty",
          badgeClass: "badge-img",
          taskType: "image",
          title: "Luxury Glass Serum Hero Shot",
          desc: "Strip softbox edge rim + raw travertine pedestal + dancing water caustics",
          prompt: "Luxury glass skincare serum bottle on natural stone with water caustic reflections, clean commercial studio lighting",
        },
      ],
      ui_design: [
        {
          tag: "Design System · Editorial",
          badgeClass: "badge-dom",
          taskType: "image",
          title: "Swiss Minimalist Creative Workspace",
          desc: "Bento grid + 8pt spatial rhythm + spring micro-interactions without generic gradients",
          prompt: "Design a clean minimalist AI creative studio dashboard with crisp Swiss typography and airy spacing",
        },
      ],
      architecture: [
        {
          tag: "Interior · Wabi-Sabi",
          badgeClass: "badge-img",
          taskType: "image",
          title: "Wabi-Sabi Microcement Tea Room",
          desc: "24mm tilt-shift two-point perspective + 2700K indirect cove lighting + morning louvers",
          prompt: "Serene wabi-sabi living room with microcement walls, oak millwork, and morning sunlight through timber louvers",
        },
      ],
      music_audio: [
        {
          tag: "Audio · Epic Folk",
          badgeClass: "badge-dom",
          taskType: "video",
          title: "Melancholic to Epic Cinematic Score",
          desc: "Solo Erhu & GuZheng opening building into 96 BPM thunderous Taiko & sweeping strings",
          prompt: "Cinematic Chinese historical battle theme starting melancholic and building into an explosive heroic chorus",
        },
      ],
      coding: [
        {
          tag: "Systems · Concurrency",
          badgeClass: "badge-dom",
          taskType: "video",
          title: "Fast Scraper Without Rate-Limit Bans",
          desc: "AIMD closed-loop adaptive throttling + token bucket + Retry-After circuit breaker",
          prompt: "Build a concurrent scraper that runs as fast as possible without getting rate-limited or blocked, keeping architecture clean",
        },
      ],
    },
    zh: {
      aigc: [
        {
          tag: "图片 T2I · 角色漫改",
          badgeClass: "badge-img",
          taskType: "image",
          title: "山海经·白泽拟人日漫彩页",
          desc: "现代前卫穿搭 × 极限强透视视觉冲击（可接续返修「巴黎时装秀高定」）",
          prompt:
            "我想要一张以山海经生物-白泽为原型的拟人形象（女生），画风要像日系的漫画一样，但是人物的穿着很现代化很时尚前卫，画面要有张力和强透视感，要给人视觉冲击力，女生的形象设计要参考原著",
        },
        {
          tag: "视频 T2V / I2V · 水墨打斗",
          badgeClass: "badge-vid",
          taskType: "video",
          title: "水浒传 · 2D 水墨特效打斗",
          desc: "极简口语 → 飞白枯笔 + Sakuga 冲击帧 + 泼墨赤金火星爆发",
          prompt: "水浒传人物，2d水墨风，炫酷特效打斗",
        },
        {
          tag: "视频 T2V / I2V · 电影感",
          badgeClass: "badge-vid",
          taskType: "video",
          title: "国风竹林少女 · 起风落叶",
          desc: "缓慢横移跟拍 + 前景虚化框景 + 次级物理飘动（可返修夕阳暖调）",
          prompt:
            "我想做一段5秒的国风动画，一个小女孩在竹林里打伞走路，突然起风了，落叶飞起来，感觉很唯美、有点孤单，像电影一样高级。",
        },
      ],
      ecommerce_photo: [
        {
          tag: "商业棚拍 · 护肤",
          badgeClass: "badge-img",
          taskType: "image",
          title: "高奢精华玻璃瓶广告大片",
          desc: "条形柔光箱轮廓勾边 + 天然洞石展台 + 水波焦散光影",
          prompt: "帮我拍一张大牌护肤品精华玻璃瓶的高级感广告主图，放在石头上，有水波光影，非常奢华干净",
        },
      ],
      ui_design: [
        {
          tag: "设计系统 · 极简",
          badgeClass: "badge-dom",
          taskType: "image",
          title: "瑞士极简风格创意工作台界面",
          desc: "Bento 网格 + 8pt 呼吸留白 + 弹簧物理微动效规范",
          prompt: "帮我设计一个高级干净的创意工作室界面，不要烂大街的蓝紫渐变，要像瑞士排版和苹果一样有呼吸感",
        },
      ],
      architecture: [
        {
          tag: "空间渲染 · 侘寂",
          badgeClass: "badge-img",
          taskType: "image",
          title: "侘寂风微水泥茶室客厅",
          desc: "24mm 移轴两点矫正透视 + 2700K 暗藏洗墙灯带 + 晨光树影",
          prompt: "一间高级侘寂风客厅，微水泥墙面配原木家具，清晨阳光透过百叶窗洒进来，安静空灵像建筑杂志照片",
        },
      ],
      music_audio: [
        {
          tag: "编曲 · 古风燃向",
          badgeClass: "badge-dom",
          taskType: "video",
          title: "悲伤带点燃的古风史诗配乐",
          desc: "二胡古筝五声部前奏 → 96 BPM 史诗战鼓与宏大弦乐爆发",
          prompt: "来一首开头悲伤苍凉、高潮特别燃的古风侠客史诗配乐，适合水浒打斗视频",
        },
      ],
      coding: [
        {
          tag: "架构 · 高并发",
          badgeClass: "badge-dom",
          taskType: "video",
          title: "高并发抓取跑得快又不被限流封禁",
          desc: "AIMD 闭环自适应节流 + 令牌桶 + 熔断退避架构术语重构",
          prompt: "我想写一个并发抓取工具，要求跑得尽量快但别被对方服务器限流封禁，而且代码结构不乱好维护",
        },
      ],
    },
  };

  const state = {
    lang: "en",
    sessionId: null,
    history: [],
    selectedVersionIdx: -1,
    domain: "aigc",
    domainsMeta: [],
    currentLexicon: null,
    taskType: "auto",
    activeTab: "t2v",
    busy: false,
    apiMode: "demo",
    apiModel: "",
  };

  const $ = (id) => document.getElementById(id);
  const t = (key) => I18N[state.lang][key];

  const domainSelect = $("domainSelect");
  const lexiconCountPill = $("lexiconCountPill");
  const modeBadge = $("modeBadge");
  const statusDot = $("statusDot");
  const pipelineTelemetry = $("pipelineTelemetry");
  const feedEl = $("conversationFeed");
  const welcomeHero = $("welcomeHero");
  const presetGrid = $("presetGrid");
  const showcaseDomainHint = $("showcaseDomainHint");
  const promptInput = $("promptInput");
  const sendBtn = $("sendBtn");
  const sendBtnLabel = $("sendBtnLabel");
  const composerHint = $("composerHint");
  const quickChips = $("quickChips");
  const undoBtn = $("undoBtn");
  const exportBtn = $("exportBtn");
  const newSessionBtn = $("newSessionBtn");
  const emptyRightState = $("emptyRightState");
  const resultContainer = $("resultContainer");
  const versionPills = $("versionPills");
  const gaugeArc = $("gaugeArc");
  const gaugeScore = $("gaugeScore");
  const driftStatusTag = $("driftStatusTag");
  const metaPills = $("metaPills");
  const driftCoverageText = $("driftCoverageText");
  const promptOutputArea = $("promptOutputArea");
  const wordCountBadge = $("wordCountBadge");
  const plainPreviewText = $("plainPreviewText");
  const termsGrid = $("termsGrid");
  const assumptionsBox = $("assumptionsBox");
  const assumptionsList = $("assumptionsList");
  const warningsBox = $("warningsBox");
  const warningsList = $("warningsList");
  const toastEl = $("toast");

  const lexiconDrawer = $("lexiconDrawer");
  const drawerTitle = $("drawerTitle");
  const drawerSub = $("drawerSub");
  const drawerContent = $("drawerContent");
  const lexiconSearchInput = $("lexiconSearchInput");

  const settingsModal = $("settingsModal");
  const cfgBaseUrl = $("cfgBaseUrl");
  const cfgModel = $("cfgModel");
  const cfgApiKey = $("cfgApiKey");
  const cfgUseDemo = $("cfgUseDemo");

  let toastTimer = null;
  function showToast(msg) {
    toastEl.textContent = msg;
    toastEl.classList.remove("hidden");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.add("hidden"), 2600);
  }

  function escapeHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function countWords(text) {
    const m = String(text || "").match(/[A-Za-z0-9'-]+/g);
    return m ? m.length : 0;
  }

  function getDomainDisplayName(dom) {
    if (!dom) return state.domain;
    if (state.lang === "en") {
      return DOMAIN_NAMES_EN[dom.id] || dom.name;
    }
    return dom.name;
  }

  function applyLanguage(lang) {
    state.lang = lang === "zh" ? "zh" : "en";
    localStorage.setItem("lexiprism_lang", state.lang);
    document.documentElement.lang = state.lang === "zh" ? "zh-CN" : "en";

    document.querySelectorAll("#langSelector .seg-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.lang === state.lang);
    });

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const val = t(el.dataset.i18n);
      if (typeof val === "string") el.textContent = val;
    });

    document.querySelectorAll("[data-i18n-html]").forEach((el) => {
      const val = t(el.dataset.i18nHtml);
      if (typeof val === "string") el.innerHTML = val;
    });

    lexiconSearchInput.placeholder = t("lexSearchPlaceholder");
    promptInput.placeholder = state.sessionId ? t("placeholderRevise") : t("placeholderInit");
    sendBtnLabel.textContent = state.busy
      ? t("btnBusy")
      : state.sessionId
      ? t("btnRevise")
      : t("btnCompile");

    if (state.apiMode === "api") {
      modeBadge.textContent = `API · ${state.apiModel}`;
    } else {
      modeBadge.textContent = t("offlineDemo");
    }

    if (!state.sessionId) {
      composerHint.textContent = t("hintInit");
      pipelineTelemetry.textContent =
        window.location.protocol === "file:" ? t("fileModeTelemetry") : t("readyTelemetry");
    } else if (state.history.length) {
      const latest = state.history[state.history.length - 1];
      composerHint.textContent = t("hintBaseline")(latest.ir.version);
      renderFeed();
      renderRightPanel();
      renderDynamicQuickChips(latest);
    }

    renderDomainOptions();
    renderPresetsForDomain(state.domain);
    if (!lexiconDrawer.classList.contains("hidden")) {
      renderLexiconItems(lexiconSearchInput.value);
    }
  }

  async function apiFetch(path, options = {}) {
    const res = await fetch(path, {
      headers: { "Content-Type": "application/json" },
      ...options,
    });
    const data = await res.json();
    if (!res.ok) {
      throw new Error(data.error || `Request failed (${res.status})`);
    }
    return data;
  }

  let stepAnimTimer = null;
  function setStepperRunning() {
    clearInterval(stepAnimTimer);
    const steps = Array.from(document.querySelectorAll("#pipelineStepper .step"));
    steps.forEach((s) => s.classList.remove("active", "done"));
    let idx = 0;
    steps[0].classList.add("active");
    pipelineTelemetry.textContent = t("runningTelemetry");
    stepAnimTimer = setInterval(() => {
      if (idx < steps.length - 1) {
        steps[idx].classList.remove("active");
        steps[idx].classList.add("done");
        idx += 1;
        steps[idx].classList.add("active");
      }
    }, 240);
  }

  function setStepperDone(turn, elapsedMs) {
    clearInterval(stepAnimTimer);
    document.querySelectorAll("#pipelineStepper .step").forEach((s) => {
      s.classList.remove("active");
      s.classList.add("done");
    });
    const hits = (turn.retrieved_knowledge_summary || []).length;
    pipelineTelemetry.textContent = t("doneTelemetry")(turn.ir.version, hits, elapsedMs);
  }

  function setStepperIdle() {
    clearInterval(stepAnimTimer);
    document.querySelectorAll("#pipelineStepper .step").forEach((s) => {
      s.classList.remove("active", "done");
    });
    pipelineTelemetry.textContent = t("readyTelemetry");
  }

  function renderDomainOptions() {
    if (!state.domainsMeta.length) return;
    domainSelect.innerHTML = state.domainsMeta
      .map(
        (d) =>
          `<option value="${escapeHtml(d.id)}" ${d.id === state.domain ? "selected" : ""}>${escapeHtml(
            getDomainDisplayName(d)
          )} (${d.term_count})</option>`
      )
      .join("");
    const activeDom = state.domainsMeta.find((d) => d.id === state.domain);
    lexiconCountPill.textContent = activeDom ? `${activeDom.term_count} ${t("termsUnit")}` : "--";
  }

  function renderPresetsForDomain(domainId) {
    const langMap = DOMAIN_PRESETS[state.lang] || DOMAIN_PRESETS.en;
    const presets = langMap[domainId] || langMap.aigc;
    const domainObj = state.domainsMeta.find((d) => d.id === domainId);
    showcaseDomainHint.textContent = t("domainHint")(
      domainObj ? getDomainDisplayName(domainObj) : domainId
    );
    presetGrid.innerHTML = presets
      .map(
        (p, idx) => `
      <button class="preset-card" data-preset-idx="${idx}">
        <div class="preset-top">
          <span class="preset-badge ${p.badgeClass}">${escapeHtml(p.tag)}</span>
          <span style="font-size:11px;color:var(--text-dim);">${escapeHtml(t("tryArrow"))}</span>
        </div>
        <strong>${escapeHtml(p.title)}</strong>
        <p>${escapeHtml(p.desc)}</p>
      </button>
    `
      )
      .join("");

    presetGrid.querySelectorAll(".preset-card").forEach((btn) => {
      btn.addEventListener("click", () => {
        const p = presets[Number(btn.dataset.presetIdx)];
        if (!p) return;
        state.taskType = p.taskType || "auto";
        document.querySelectorAll("#taskTypeSelector .seg-btn").forEach((b) => {
          b.classList.toggle("active", b.dataset.type === state.taskType);
        });
        promptInput.value = p.prompt;
        handleSubmit();
      });
    });
  }

  async function loadStatus() {
    if (window.location.protocol === "file:") {
      modeBadge.textContent = "Run web_app.py";
      pipelineTelemetry.textContent = t("fileModeTelemetry");
      renderPresetsForDomain("aigc");
      return;
    }
    try {
      const s = await apiFetch("/api/status");
      state.apiMode = s.mode;
      state.apiModel = s.model;
      if (s.mode === "api") {
        modeBadge.textContent = `API · ${s.model}`;
        statusDot.className = "status-dot dot-api";
      } else {
        modeBadge.textContent = t("offlineDemo");
        statusDot.className = "status-dot dot-demo";
      }
      cfgBaseUrl.value = s.base_url || "";
      cfgModel.value = s.mode === "api" ? s.model : cfgModel.value || "deepseek-chat";
      cfgUseDemo.checked = s.mode === "demo" && s.has_api_key;

      state.domainsMeta = s.domains || [];
      const totalTerms = state.domainsMeta.reduce((acc, d) => acc + (d.term_count || 0), 0);
      $("statDomains").textContent = String(state.domainsMeta.length);
      $("statTerms").textContent = `${totalTerms}+`;

      renderDomainOptions();
      renderPresetsForDomain(state.domain);
    } catch {
      modeBadge.textContent = "Offline";
    }
  }

  function setBusy(flag) {
    state.busy = flag;
    sendBtn.disabled = flag;
    promptInput.disabled = flag;
    sendBtnLabel.textContent = flag
      ? t("btnBusy")
      : state.sessionId
      ? t("btnRevise")
      : t("btnCompile");
  }

  function resetSession() {
    state.sessionId = null;
    state.history = [];
    state.selectedVersionIdx = -1;
    feedEl.innerHTML = "";
    feedEl.appendChild(welcomeHero);
    welcomeHero.classList.remove("hidden");
    quickChips.classList.add("hidden");
    emptyRightState.classList.remove("hidden");
    resultContainer.classList.add("hidden");
    versionPills.innerHTML = "";
    undoBtn.disabled = true;
    exportBtn.disabled = true;
    promptInput.value = "";
    promptInput.placeholder = t("placeholderInit");
    composerHint.textContent = t("hintInit");
    sendBtnLabel.textContent = t("btnCompile");
    setStepperIdle();
    renderPresetsForDomain(state.domain);
  }

  function renderFeed() {
    feedEl.innerHTML = "";
    state.history.forEach((turn) => {
      const v = turn.ir.version;
      const userDiv = document.createElement("div");
      userDiv.className = "msg-user";
      userDiv.innerHTML = `
        <div class="msg-label">
          <span>${turn.is_revision ? t("revTurnLabel")(v) : t("firstTurnLabel")}</span>
        </div>
        <div>${escapeHtml(turn.user_input)}</div>
      `;
      feedEl.appendChild(userDiv);

      const sysDiv = document.createElement("div");
      sysDiv.className = "msg-system";
      const hitsHtml = (turn.retrieved_knowledge_summary || [])
        .slice(0, 4)
        .map((h) => `<span class="kb-hit-pill">${escapeHtml(h)}</span>`)
        .join("");

      if (turn.is_revision && turn.revision_deltas && turn.revision_deltas.length > 0) {
        const diffsHtml = turn.revision_deltas
          .map(
            (d) => `
          <div class="diff-card">
            <div class="diff-head">Δ ${escapeHtml(d.dimension)}</div>
            <div class="diff-row diff-del">- ${escapeHtml(d.before)}</div>
            <div class="diff-row diff-add">+ ${escapeHtml(d.after)}</div>
            <div class="diff-why">${escapeHtml(d.reason)}</div>
          </div>
        `
          )
          .join("");
        sysDiv.innerHTML = `
          <div class="msg-label">
            <span>${t("revBanner")(v)}</span>
            <span>${t("scoreLabel")(turn.drift_check.score)}</span>
          </div>
          <div class="diff-stack">${diffsHtml}</div>
          ${hitsHtml ? `<div class="kb-hits">${hitsHtml}</div>` : ""}
          <div class="msg-followup">${t("followupRev")(v)}</div>
        `;
      } else {
        sysDiv.innerHTML = `
          <div class="msg-label">
            <span>${t("initBanner")(v)}</span>
            <span>${t("scoreLabel")(turn.drift_check.score)}</span>
          </div>
          <div style="color:var(--text-muted);line-height:1.65;">${escapeHtml(turn.ir.plain_preview)}</div>
          ${hitsHtml ? `<div class="kb-hits">${hitsHtml}</div>` : ""}
          <div class="msg-followup">${t("followupInit")(v)}</div>
        `;
      }
      feedEl.appendChild(sysDiv);
    });
    feedEl.scrollTop = feedEl.scrollHeight;
  }

  function renderVersionPills() {
    versionPills.innerHTML = "";
    state.history.forEach((turn, idx) => {
      const btn = document.createElement("button");
      btn.className = `ver-pill ${idx === state.selectedVersionIdx ? "active" : ""}`;
      btn.textContent = `v${turn.ir.version}`;
      btn.onclick = () => {
        state.selectedVersionIdx = idx;
        renderRightPanel();
        renderVersionPills();
      };
      versionPills.appendChild(btn);
    });
  }

  function renderPromptBlock(label, text) {
    return `
      <div class="prompt-block">
        <div class="prompt-block-head">
          <span class="prompt-block-label">${escapeHtml(label)}</span>
          <button class="btn btn-xs btn-glass copy-btn" data-copy="${escapeHtml(text)}">${escapeHtml(t("copyBtn"))}</button>
        </div>
        <div class="prompt-code">${escapeHtml(text)}</div>
      </div>
    `;
  }

  function renderPromptTab(turn) {
    const c = turn.compiled;
    let html = "";
    let primaryText = "";

    if (state.activeTab === "t2v") {
      primaryText = c.t2v_prompt;
      html = renderPromptBlock(t("t2vBlockLabel"), c.t2v_prompt);
    } else if (state.activeTab === "dual") {
      primaryText = c.i2v_motion_prompt;
      html =
        renderPromptBlock(t("kfBlockLabel"), c.i2v_keyframe_prompt) +
        renderPromptBlock(t("i2vBlockLabel"), c.i2v_motion_prompt);
    } else if (state.activeTab === "t2i") {
      primaryText = c.t2i_prompt;
      html = renderPromptBlock(t("t2iBlockLabel"), c.t2i_prompt);
    } else {
      primaryText = JSON.stringify(turn.ir, null, 2);
      html = renderPromptBlock(t("irBlockLabel"), primaryText);
    }

    promptOutputArea.innerHTML = html;
    wordCountBadge.textContent =
      state.activeTab === "ir" ? "IntentIR" : `${countWords(primaryText)} words`;

    promptOutputArea.querySelectorAll(".copy-btn").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const text = btn.getAttribute("data-copy");
        try {
          await navigator.clipboard.writeText(text);
          showToast(t("copiedToast"));
        } catch {
          showToast("Copy failed");
        }
      });
    });
  }

  function renderRightPanel() {
    if (state.selectedVersionIdx < 0 || !state.history[state.selectedVersionIdx]) return;
    const turn = state.history[state.selectedVersionIdx];
    const ir = turn.ir;
    const dc = turn.drift_check;

    emptyRightState.classList.add("hidden");
    resultContainer.classList.remove("hidden");

    const circumference = 2 * Math.PI * 18;
    const offset = circumference * (1 - Math.max(0, Math.min(100, dc.score)) / 100);
    gaugeArc.style.strokeDashoffset = String(offset);
    gaugeArc.style.stroke = dc.passed ? "var(--emerald)" : "var(--crimson)";
    gaugeScore.textContent = String(dc.score);

    driftStatusTag.textContent = dc.passed ? "DRIFT GUARD · PASS" : "DRIFT GUARD · WARN";
    driftStatusTag.className = `drift-pill ${dc.passed ? "drift-pass" : "drift-warn"}`;
    driftCoverageText.textContent = dc.intent_coverage_notes;

    metaPills.innerHTML = `
      <span class="meta-tag">v${ir.version}</span>
      <span class="meta-tag">${ir.meta.task_type === "image" ? "T2I" : "Video"}</span>
      <span class="meta-tag">${escapeHtml(ir.meta.medium)}</span>
      <span class="meta-tag">${escapeHtml(ir.meta.aspect_ratio)}</span>
      ${ir.meta.task_type === "video" ? `<span class="meta-tag">${ir.meta.duration_sec}s</span>` : ""}
    `;

    document.querySelectorAll("#dialectTabs .dtab").forEach((b) => {
      b.classList.toggle("active", b.dataset.tab === state.activeTab);
    });
    renderPromptTab(turn);

    plainPreviewText.textContent = ir.plain_preview;

    termsGrid.innerHTML = (ir.leverage_terms || [])
      .map(
        (item) => `
      <div class="term-card">
        <div class="term-card-top">
          <div class="term-name">${escapeHtml(item.term)}</div>
          <button class="term-tweak-btn" data-term="${escapeHtml(item.term)}">${escapeHtml(t("tweakBtn"))}</button>
        </div>
        <div class="term-explain">${escapeHtml(item.plain_explain)}</div>
      </div>
    `
      )
      .join("");

    termsGrid.querySelectorAll(".term-tweak-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const term = btn.dataset.term || "";
        promptInput.value = t("tweakDraft")(term);
        promptInput.focus();
      });
    });

    if (ir.auto_filled_assumptions && ir.auto_filled_assumptions.length) {
      assumptionsBox.classList.remove("hidden");
      assumptionsList.innerHTML = ir.auto_filled_assumptions
        .map((a) => `<li>${escapeHtml(a)}</li>`)
        .join("");
    } else {
      assumptionsBox.classList.add("hidden");
    }

    if (dc.warnings && dc.warnings.length) {
      warningsBox.classList.remove("hidden");
      warningsList.innerHTML = dc.warnings.map((w) => `<li>${escapeHtml(w)}</li>`).join("");
    } else {
      warningsBox.classList.add("hidden");
    }

    undoBtn.disabled = state.history.length <= 1;
    exportBtn.disabled = false;
  }

  function renderDynamicQuickChips(turn) {
    const suggestions = (turn && turn.ir && turn.ir.clarification_suggestions) || [];
    const fallback =
      state.lang === "en"
        ? [
            "Paris Haute Couture runway tailoring",
            "Warm golden hour lighting instead of cool mood",
            "Slow dolly push-in close-up",
            "Pure monochrome black and white",
          ]
        : [
            "衣服的设计可以参考巴黎时装秀和名牌设计",
            "不要那么孤单，改成夕阳温暖治愈的感觉",
            "镜头改成缓慢推近看人物表情",
            "纯黑白不要彩色",
          ];
    const items = suggestions.length ? suggestions.slice(0, 4) : fallback;
    quickChips.innerHTML =
      `<span class="chip-prefix">${escapeHtml(t("quickPrefix"))}</span>` +
      items
        .map((raw) => {
          const cleanPrompt = raw.includes("：")
            ? raw.split("：").slice(1).join("：").trim()
            : raw.includes(": ")
            ? raw.split(": ").slice(1).join(": ").trim()
            : raw;
          return `<button class="chip" data-text="${escapeHtml(cleanPrompt)}">${escapeHtml(raw)}</button>`;
        })
        .join("");

    quickChips.querySelectorAll(".chip").forEach((chip) => {
      chip.addEventListener("click", () => {
        promptInput.value = chip.dataset.text || "";
        promptInput.focus();
      });
    });
    quickChips.classList.remove("hidden");
  }

  async function handleSubmit() {
    const text = promptInput.value.trim();
    if (!text || state.busy) return;

    setBusy(true);
    setStepperRunning();
    const t0 = performance.now();
    try {
      let data;
      if (!state.sessionId) {
        data = await apiFetch("/api/generate", {
          method: "POST",
          body: JSON.stringify({
            prompt: text,
            task_type: state.taskType,
            domain: state.domain,
            lang: state.lang,
          }),
        });
        state.sessionId = data.session_id;
        state.activeTab = data.turn.ir.meta.task_type === "image" ? "t2i" : "t2v";
      } else {
        data = await apiFetch("/api/revise", {
          method: "POST",
          body: JSON.stringify({
            session_id: state.sessionId,
            feedback: text,
            lang: state.lang,
          }),
        });
      }
      const elapsed = Math.max(12, Math.round(performance.now() - t0));
      state.history = data.history;
      state.selectedVersionIdx = state.history.length - 1;
      promptInput.value = "";
      promptInput.placeholder = t("placeholderRevise");
      composerHint.textContent = t("hintBaseline")(data.turn.ir.version);
      renderDynamicQuickChips(data.turn);
      setStepperDone(data.turn, elapsed);
      renderFeed();
      renderVersionPills();
      renderRightPanel();
    } catch (err) {
      setStepperIdle();
      showToast(err.message);
    } finally {
      setBusy(false);
    }
  }

  function renderLexiconItems(filterText = "") {
    if (!state.currentLexicon) return;
    const q = filterText.trim().toLowerCase();
    const groups =
      state.lang === "en"
        ? [
            { key: "emotion_to_visual_physics", label: "Intent / Mood → Physical & Technical Mapping" },
            { key: "style_recipes", label: "Style & Medium Recipes" },
            { key: "fashion_and_wardrobe_lexicon", label: "Wardrobe & Styling Vocabulary" },
            { key: "camera_and_motion_lexicon", label: "Camera, Perspective & Motion Lexicon" },
            { key: "anti_patterns", label: "Anti-Pattern Guardrails" },
          ]
        : [
            { key: "emotion_to_visual_physics", label: "意图 / 情绪 → 物理与工程映射" },
            { key: "style_recipes", label: "风格与媒介配方" },
            { key: "fashion_and_wardrobe_lexicon", label: "服饰剪裁与造型词库" },
            { key: "camera_and_motion_lexicon", label: "运镜、透视与动作特效词典" },
            { key: "anti_patterns", label: "防崩坏反模式硬规则" },
          ];

    const htmlParts = [];
    groups.forEach((g) => {
      const items = state.currentLexicon[g.key] || [];
      const filtered = items.filter((item) =>
        !q ? true : JSON.stringify(item).toLowerCase().includes(q)
      );
      if (!filtered.length) return;

      const cards = filtered
        .map((item) => {
          if (g.key === "anti_patterns") {
            return `
              <div class="lex-item">
                <div class="lex-item-head">
                  <span class="lex-item-name">${escapeHtml(item.id)}</span>
                </div>
                <div class="lex-desc"><strong>Rule:</strong> ${escapeHtml(item.rule)}</div>
                <div class="lex-desc" style="color:var(--emerald);margin-top:4px;"><strong>Fix:</strong> ${escapeHtml(item.fix)}</div>
              </div>
            `;
          }
          const title = item.concept || item.name || item.term;
          const en = Array.isArray(item.english_terms)
            ? item.english_terms.join(", ")
            : item.english_spec || item.english_phrase || "";
          const kws = (item.keywords || [])
            .slice(0, 6)
            .map((k) => `<span class="lex-kw">${escapeHtml(k)}</span>`)
            .join("");
          const injectWord = (item.keywords && item.keywords[0]) || title;
          return `
            <div class="lex-item">
              <div class="lex-item-head">
                <span class="lex-item-name">${escapeHtml(title)}</span>
                <button class="term-tweak-btn lex-inject-btn" data-inject="${escapeHtml(injectWord)}">${escapeHtml(t("injectBtn"))}</button>
              </div>
              ${kws ? `<div class="lex-kw-row">${kws}</div>` : ""}
              ${en ? `<div class="lex-en">${escapeHtml(en)}</div>` : ""}
              <div class="lex-desc">${escapeHtml(item.plain_explanation)}</div>
            </div>
          `;
        })
        .join("");

      htmlParts.push(`
        <div>
          <div class="lex-group-title">
            <span>${g.label}</span>
            <span class="mini-pill">${filtered.length}</span>
          </div>
          ${cards}
        </div>
      `);
    });

    drawerContent.innerHTML =
      htmlParts.join("") ||
      `<div style="color:var(--text-dim);text-align:center;padding:30px;">No matches for "${escapeHtml(filterText)}"</div>`;

    drawerContent.querySelectorAll(".lex-inject-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const kw = btn.dataset.inject || "";
        promptInput.value = promptInput.value ? `${promptInput.value}, ${kw}` : kw;
        lexiconDrawer.classList.add("hidden");
        promptInput.focus();
      });
    });
  }

  async function openLexiconDrawer() {
    try {
      const data = await apiFetch(`/api/domains/${encodeURIComponent(state.domain)}`);
      state.currentLexicon = data;
      const dom = state.domainsMeta.find((d) => d.id === state.domain);
      drawerTitle.textContent = dom ? getDomainDisplayName(dom) : data.domain_name || state.domain;
      drawerSub.textContent = data.description || "";
      lexiconSearchInput.value = "";
      renderLexiconItems("");
      lexiconDrawer.classList.remove("hidden");
    } catch (err) {
      showToast(err.message);
    }
  }

  sendBtn.addEventListener("click", handleSubmit);
  promptInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSubmit();
    }
  });

  domainSelect.addEventListener("change", () => {
    state.domain = domainSelect.value;
    renderDomainOptions();
    resetSession();
  });

  $("openLexiconBtn").addEventListener("click", openLexiconDrawer);
  $("closeDrawerBtn").addEventListener("click", () => lexiconDrawer.classList.add("hidden"));
  $("drawerBackdrop").addEventListener("click", () => lexiconDrawer.classList.add("hidden"));
  lexiconSearchInput.addEventListener("input", () => renderLexiconItems(lexiconSearchInput.value));

  document.querySelectorAll("#langSelector .seg-btn").forEach((btn) => {
    btn.addEventListener("click", () => applyLanguage(btn.dataset.lang || "en"));
  });

  document.querySelectorAll("#taskTypeSelector .seg-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("#taskTypeSelector .seg-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      state.taskType = btn.dataset.type;
    });
  });

  document.querySelectorAll("#dialectTabs .dtab").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.activeTab = btn.dataset.tab;
      renderRightPanel();
    });
  });

  newSessionBtn.addEventListener("click", resetSession);

  undoBtn.addEventListener("click", async () => {
    if (!state.sessionId || state.busy) return;
    setBusy(true);
    try {
      const data = await apiFetch("/api/undo", {
        method: "POST",
        body: JSON.stringify({ session_id: state.sessionId }),
      });
      state.history = data.history;
      state.selectedVersionIdx = state.history.length - 1;
      renderFeed();
      renderVersionPills();
      renderRightPanel();
      showToast(`Reverted to v${data.turn.ir.version}`);
    } catch (err) {
      showToast(err.message);
    } finally {
      setBusy(false);
    }
  });

  exportBtn.addEventListener("click", async () => {
    if (!state.sessionId) return;
    try {
      const data = await apiFetch("/api/export", {
        method: "POST",
        body: JSON.stringify({ session_id: state.sessionId }),
      });
      const blob = new Blob([data.markdown_content], { type: "text/markdown;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `lexiprism_v${data.version}.md`;
      a.click();
      URL.revokeObjectURL(url);
      showToast(`Exported v${data.version} to outputs/`);
    } catch (err) {
      showToast(err.message);
    }
  });

  const openModal = () => settingsModal.classList.remove("hidden");
  const closeModal = () => settingsModal.classList.add("hidden");
  $("openSettingsBtn").addEventListener("click", openModal);
  $("closeSettingsBtn").addEventListener("click", closeModal);
  $("modalBackdrop").addEventListener("click", closeModal);

  document.querySelectorAll(".provider-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      cfgBaseUrl.value = btn.dataset.url || "";
      cfgModel.value = btn.dataset.model || "";
      if (btn.dataset.key) cfgApiKey.value = btn.dataset.key;
      cfgUseDemo.checked = false;
    });
  });

  $("saveSettingsBtn").addEventListener("click", async () => {
    try {
      await apiFetch("/api/config", {
        method: "POST",
        body: JSON.stringify({
          base_url: cfgBaseUrl.value,
          model: cfgModel.value,
          api_key: cfgApiKey.value,
          use_demo: cfgUseDemo.checked,
        }),
      });
      await loadStatus();
      closeModal();
      showToast("API settings saved");
    } catch (err) {
      showToast(err.message);
    }
  });

  function applyTheme(themeName) {
    const valid = themeName === "dark" ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", valid);
    localStorage.setItem("lexiprism_theme", valid);
    document.querySelectorAll("#themeSelector .seg-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.theme === valid);
    });
  }

  document.querySelectorAll("#themeSelector .seg-btn").forEach((btn) => {
    btn.addEventListener("click", () => applyTheme(btn.dataset.theme || "light"));
  });

  applyTheme(localStorage.getItem("lexiprism_theme") || "light");
  applyLanguage(localStorage.getItem("lexiprism_lang") || "en");
  loadStatus();
})();
