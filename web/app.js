(() => {
  const DOMAIN_PRESETS = {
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
      {
        tag: "高速广告 · 饮品",
        badgeClass: "badge-vid",
        taskType: "video",
        title: "冰爽气泡水高速水花凝固",
        desc: "1/4000s 高速水花定格 + 瓶身冰露微距 + 通透背光",
        prompt: "一瓶冰镇青柠气泡水在空中炸开水花，瓶身挂满水珠，特别清爽冰凉有广告大片感",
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
  };

  const state = {
    sessionId: null,
    history: [],
    selectedVersionIdx: -1,
    domain: "aigc",
    domainsMeta: [],
    currentLexicon: null,
    taskType: "auto",
    activeTab: "t2v",
    busy: false,
  };

  const $ = (id) => document.getElementById(id);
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

  async function apiFetch(path, options = {}) {
    const res = await fetch(path, {
      headers: { "Content-Type": "application/json" },
      ...options,
    });
    const data = await res.json();
    if (!res.ok) {
      throw new Error(data.error || `请求失败 (${res.status})`);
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
    pipelineTelemetry.textContent = "正在执行 5 阶段意图编译...";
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
    pipelineTelemetry.textContent = `v${turn.ir.version} 完成 · 命中 ${hits} 条领域词库 · ${elapsedMs}ms`;
  }

  function setStepperIdle() {
    clearInterval(stepAnimTimer);
    document.querySelectorAll("#pipelineStepper .step").forEach((s) => {
      s.classList.remove("active", "done");
    });
    pipelineTelemetry.textContent = "就绪 · 等待输入";
  }

  function renderPresetsForDomain(domainId) {
    const presets = DOMAIN_PRESETS[domainId] || DOMAIN_PRESETS.aigc;
    const domainObj = state.domainsMeta.find((d) => d.id === domainId);
    showcaseDomainHint.textContent = `当前领域：${domainObj ? domainObj.name : domainId}`;
    presetGrid.innerHTML = presets
      .map(
        (p, idx) => `
      <button class="preset-card" data-preset-idx="${idx}">
        <div class="preset-top">
          <span class="preset-badge ${p.badgeClass}">${escapeHtml(p.tag)}</span>
          <span style="font-size:11px;color:var(--text-dim);">试跑 →</span>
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
      modeBadge.textContent = "请运行 web_app.py";
      pipelineTelemetry.textContent = "提示：直接打开 index.html 无法连接本地后端，请运行 python web_app.py";
      renderPresetsForDomain("aigc");
      return;
    }
    try {
      const s = await apiFetch("/api/status");
      if (s.mode === "api") {
        modeBadge.textContent = `API · ${s.model}`;
        statusDot.className = "status-dot dot-api";
      } else {
        modeBadge.textContent = "离线 Demo";
        statusDot.className = "status-dot dot-demo";
      }
      cfgBaseUrl.value = s.base_url || "";
      cfgModel.value = s.mode === "api" ? s.model : cfgModel.value || "deepseek-chat";
      cfgUseDemo.checked = s.mode === "demo" && s.has_api_key;

      state.domainsMeta = s.domains || [];
      const totalTerms = state.domainsMeta.reduce((acc, d) => acc + (d.term_count || 0), 0);
      $("statDomains").textContent = String(state.domainsMeta.length);
      $("statTerms").textContent = `${totalTerms}+`;

      domainSelect.innerHTML = state.domainsMeta
        .map(
          (d) =>
            `<option value="${escapeHtml(d.id)}" ${d.id === state.domain ? "selected" : ""}>${escapeHtml(d.name)} (${d.term_count})</option>`
        )
        .join("");

      const activeDom = state.domainsMeta.find((d) => d.id === state.domain);
      lexiconCountPill.textContent = activeDom ? `${activeDom.term_count} 词` : "--";
      renderPresetsForDomain(state.domain);
    } catch {
      modeBadge.textContent = "离线";
    }
  }

  function setBusy(flag) {
    state.busy = flag;
    sendBtn.disabled = flag;
    promptInput.disabled = flag;
    sendBtnLabel.textContent = flag
      ? "编译中..."
      : state.sessionId
      ? "提交增量返修"
      : "开始编译";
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
    promptInput.placeholder = "输入你的口语化画面或任务需求（Enter 发送 · Shift+Enter 换行）...";
    composerHint.textContent = "首轮生成将建立 v1 基准 IR";
    sendBtnLabel.textContent = "开始编译";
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
          <span>${turn.is_revision ? `第 v${v} 轮返修意见` : "首轮输入需求"}</span>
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
            <span>已增量更新至 <strong>v${v}</strong>（未提及维度已锁定）</span>
            <span>质检 ${turn.drift_check.score}/100</span>
          </div>
          <div class="diff-stack">${diffsHtml}</div>
          ${hitsHtml ? `<div class="kb-hits">${hitsHtml}</div>` : ""}
          <div class="msg-followup">满意这一版（v${v}）吗？可点击右上角「定稿并导出」，或继续输入修改意见进行局部增量返修。</div>
        `;
      } else {
        sysDiv.innerHTML = `
          <div class="msg-label">
            <span>已生成 <strong>v${v}</strong> 编译方案</span>
            <span>质检 ${turn.drift_check.score}/100</span>
          </div>
          <div style="color:var(--text-muted);line-height:1.65;">${escapeHtml(turn.ir.plain_preview)}</div>
          ${hitsHtml ? `<div class="kb-hits">${hitsHtml}</div>` : ""}
          <div class="msg-followup">满意这一版（v${v}）吗？可点击右上角「定稿并导出」，或直接用大白话告诉我想调整哪里（未提及维度保持锁定）。</div>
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
          <button class="btn btn-xs btn-glass copy-btn" data-copy="${escapeHtml(text)}">复制</button>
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
      html = renderPromptBlock("端到端视频生成 · T2V（Veo / Sora / Kling / Runway）", c.t2v_prompt);
    } else if (state.activeTab === "dual") {
      primaryText = c.i2v_motion_prompt;
      html =
        renderPromptBlock("Step 1 · 首帧静态 Keyframe（Flux / Midjourney / 即梦）", c.i2v_keyframe_prompt) +
        renderPromptBlock("Step 2 · 图生视频动态 I2V Motion（仅描述变化量 Delta）", c.i2v_motion_prompt);
    } else if (state.activeTab === "t2i") {
      primaryText = c.t2i_prompt;
      html = renderPromptBlock("单帧视觉大片 / 概念设计 · T2I", c.t2i_prompt);
    } else {
      primaryText = JSON.stringify(turn.ir, null, 2);
      html = renderPromptBlock("模型无关结构化中间表示 · IntentIR JSON", primaryText);
    }

    promptOutputArea.innerHTML = html;
    wordCountBadge.textContent =
      state.activeTab === "ir" ? "IntentIR" : `${countWords(primaryText)} words`;

    promptOutputArea.querySelectorAll(".copy-btn").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const text = btn.getAttribute("data-copy");
        try {
          await navigator.clipboard.writeText(text);
          showToast("已复制到剪贴板");
        } catch {
          showToast("复制失败，请手动选中复制");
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
      <span class="meta-tag">${ir.meta.task_type === "image" ? "图片 T2I" : "视频 / 动画"}</span>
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
        (t) => `
      <div class="term-card">
        <div class="term-card-top">
          <div class="term-name">${escapeHtml(t.term)}</div>
          <button class="term-tweak-btn" data-term="${escapeHtml(t.term)}">调整</button>
        </div>
        <div class="term-explain">${escapeHtml(t.plain_explain)}</div>
      </div>
    `
      )
      .join("");

    termsGrid.querySelectorAll(".term-tweak-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const term = btn.dataset.term || "";
        promptInput.value = `我想调整「${term}」这个维度的效果，改成：`;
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
    const fallback = [
      "衣服的设计可以参考巴黎时装秀和名牌设计",
      "不要那么孤单，改成夕阳温暖治愈的感觉",
      "镜头改成缓慢推近看人物表情",
      "纯黑白不要彩色",
      "时长改成8秒，再加一点细雨",
    ];
    const items = suggestions.length ? suggestions.slice(0, 4) : fallback;
    quickChips.innerHTML =
      `<span class="chip-prefix">推荐微调</span>` +
      items
        .map((raw) => {
          const cleanPrompt = raw.includes("：") ? raw.split("：").slice(1).join("：").trim() : raw;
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
          }),
        });
        state.sessionId = data.session_id;
        state.activeTab = data.turn.ir.meta.task_type === "image" ? "t2i" : "t2v";
      } else {
        data = await apiFetch("/api/revise", {
          method: "POST",
          body: JSON.stringify({ session_id: state.sessionId, feedback: text }),
        });
      }
      const elapsed = Math.max(12, Math.round(performance.now() - t0));
      state.history = data.history;
      state.selectedVersionIdx = state.history.length - 1;
      promptInput.value = "";
      promptInput.placeholder = "不满意哪里？直接输入修改意见（未提及维度保持锁定）...";
      composerHint.textContent = `当前基准 v${data.turn.ir.version} · 继续输入触发增量返修`;
      renderDynamicQuickChips(data.turn);
      setStepperDone(data.turn, elapsed);
      renderFeed();
      renderVersionPills();
      renderRightPanel();
    } catch (err) {
      setStepperIdle();
      showToast(`编译失败：${err.message}`);
    } finally {
      setBusy(false);
    }
  }

  function renderLexiconItems(filterText = "") {
    if (!state.currentLexicon) return;
    const q = filterText.trim().toLowerCase();
    const groups = [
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
                <div class="lex-desc"><strong>禁区：</strong>${escapeHtml(item.rule)}</div>
                <div class="lex-desc" style="color:var(--emerald);margin-top:4px;"><strong>正解：</strong>${escapeHtml(item.fix)}</div>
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
                <button class="term-tweak-btn lex-inject-btn" data-inject="${escapeHtml(injectWord)}">＋ 注入</button>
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
      `<div style="color:var(--text-dim);text-align:center;padding:30px;">未匹配到「${escapeHtml(filterText)}」</div>`;

    drawerContent.querySelectorAll(".lex-inject-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const kw = btn.dataset.inject || "";
        promptInput.value = promptInput.value ? `${promptInput.value}，加入${kw}效果` : `我想要${kw}风格的作品`;
        lexiconDrawer.classList.add("hidden");
        promptInput.focus();
        showToast(`已将「${kw}」加入输入框`);
      });
    });
  }

  async function openLexiconDrawer() {
    try {
      const data = await apiFetch(`/api/domains/${encodeURIComponent(state.domain)}`);
      state.currentLexicon = data;
      drawerTitle.textContent = data.domain_name || state.domain;
      drawerSub.textContent = data.description || "";
      lexiconSearchInput.value = "";
      renderLexiconItems("");
      lexiconDrawer.classList.remove("hidden");
    } catch (err) {
      showToast(`加载词库失败：${err.message}`);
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
    const dom = state.domainsMeta.find((d) => d.id === state.domain);
    lexiconCountPill.textContent = dom ? `${dom.term_count} 词` : "--";
    resetSession();
    showToast(`已切换领域：${dom ? dom.name : state.domain}`);
  });

  $("openLexiconBtn").addEventListener("click", openLexiconDrawer);
  $("closeDrawerBtn").addEventListener("click", () => lexiconDrawer.classList.add("hidden"));
  $("drawerBackdrop").addEventListener("click", () => lexiconDrawer.classList.add("hidden"));
  lexiconSearchInput.addEventListener("input", () => renderLexiconItems(lexiconSearchInput.value));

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

  document.querySelectorAll(".chip").forEach((chip) => {
    chip.addEventListener("click", () => {
      promptInput.value = chip.dataset.text || "";
      promptInput.focus();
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
      showToast(`已回滚至 v${data.turn.ir.version}`);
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
      showToast(`v${data.version} 已导出至 outputs/`);
    } catch (err) {
      showToast(`导出失败：${err.message}`);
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
      showToast("模型 API 配置已更新");
    } catch (err) {
      showToast(`保存失败：${err.message}`);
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
  loadStatus();
})();
