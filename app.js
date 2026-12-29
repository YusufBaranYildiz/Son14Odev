(function () {
    "use strict";

    const engine = window.AgentSmithEngine;
    if (!engine) {
        throw new Error("Agent Smith motoru (agent_smith.js) yüklenemedi.");
    }

    const { SCENE_CATALOG, OUTFIT_CATALOG, AgentSmith } = engine;

    const ASSISTANT_AVATAR = "🕶️";
    const USER_AVATAR = "🎮";

    const OUTFIT_ICONS = Object.freeze({
        classic: "🕶️",
        rock: "🎸",
        hiphop: "🎤",
        gala: "🎩",
        arcade: "🕹️",
        casual: "☕",
        pastel: "🌸",
        summer: "🍦",
        winter: "❄️",
        hero: "⚡",
    });

    const SCENE_ICONS = Object.freeze({
        exterior: "🌤️",
        city: "🏙️",
        sutcafe: "🥛",
        sutisletmesi: "🐄",
        salon: "💇",
        podyum: "👗",
        rock: "🎸",
        hiphop: "🎧",
        carsi: "🕹️",
        lobby: "🛎️",
        editorial: "📰",
    });

    const BEHAVIOR_LABELS = Object.freeze({
        follow: "Takip modu",
        wander: "Serbest dolaşıyor",
        dance: "Dans ediyor",
        stay: "Yerinde bekliyor",
    });

    const BEHAVIOR_ICONS = Object.freeze({
        follow: "🚶",
        wander: "🧭",
        dance: "🕺",
        stay: "🧍",
    });

    const ACTION_LABELS = Object.freeze({
        wave: "El salladı",
        follow: "Takibe geçti",
        wander: "Dolaşmaya başladı",
        come_here: "Yanına geldi",
        dance: "Dans etti",
        stay: "Yerinde bekledi",
    });

    const ENGINE_LABELS = Object.freeze({
        local: "⚙️ Yerel motor",
        gemini: "✨ Gemini API",
        system: "🔒 Sistem kuralı",
    });

    const sidebar = document.getElementById("sidebar");
    const sidebarOverlay = document.getElementById("sidebarOverlay");
    const sidebarOpen = document.getElementById("sidebarOpen");
    const sidebarClose = document.getElementById("sidebarClose");
    const statusPanel = document.getElementById("statusPanel");
    const resetButton = document.getElementById("resetButton");
    const quickList = document.getElementById("quickList");
    const heroBadge = document.getElementById("heroBadge");
    const heroBadgeText = document.getElementById("heroBadgeText");
    const emptyPanel = document.getElementById("emptyPanel");
    const chatPanel = document.getElementById("chatPanel");
    const chatForm = document.getElementById("chatForm");
    const messageInput = document.getElementById("messageInput");
    const sendButton = document.getElementById("sendButton");

    const mobileQuery = window.matchMedia("(max-width: 900px)");
    const reducedMotionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");

    let agent = createAgent();
    let turns = [];
    let isComposing = false;

    function createAgent() {
        return new AgentSmith({ scene: "lobby", playerName: "Gezgin", stars: 25 });
    }

    function createElement(tagName, className, text) {
        const node = document.createElement(tagName);
        if (className) {
            node.className = className;
        }
        if (text !== undefined && text !== null) {
            node.textContent = String(text);
        }
        return node;
    }

    function hasOwn(object, key) {
        return Object.prototype.hasOwnProperty.call(object, key);
    }

    function sceneLabel(sceneId) {
        return hasOwn(SCENE_CATALOG, sceneId) ? SCENE_CATALOG[sceneId] : sceneId;
    }

    function outfitLabel(outfitId) {
        return hasOwn(OUTFIT_CATALOG, outfitId) ? OUTFIT_CATALOG[outfitId] : outfitId;
    }

    function outfitShortName(outfitId) {
        return outfitLabel(outfitId).split(" (")[0];
    }

    function statusRow(key, value) {
        const row = createElement("div", "status-row");
        row.append(createElement("span", "status-key", key), createElement("span", "status-val", value));
        return row;
    }

    function renderHeroBadge() {
        const awake = agent.isAwake;
        heroBadge.className = "status-badge " + (awake ? "awake" : "asleep");
        heroBadgeText.textContent = awake ? "Uyanık" : "Uykuda";
    }

    function renderStatusPanel() {
        const awake = agent.isAwake;
        const head = createElement("div", "status-head");
        head.append(createElement("span", "status-title", "Ajan durumu"));

        const pill = createElement("span", "state-pill " + (awake ? "awake" : "asleep"));
        pill.append(createElement("span", "state-dot"), document.createTextNode(awake ? "Uyanık" : "Pasif"));
        head.append(pill);

        const sceneItem = SCENE_ICONS[agent.scene] ? SCENE_ICONS[agent.scene] : "📍";
        const outfitItem = OUTFIT_ICONS[agent.outfitId] ? OUTFIT_ICONS[agent.outfitId] : "👕";
        const behaviorItem = BEHAVIOR_ICONS[agent.behavior] ? BEHAVIOR_ICONS[agent.behavior] : "🚶";
        const behaviorText = hasOwn(BEHAVIOR_LABELS, agent.behavior) ? BEHAVIOR_LABELS[agent.behavior] : agent.behavior;

        statusPanel.replaceChildren(
            head,
            statusRow("Konum", sceneItem + " " + sceneLabel(agent.scene)),
            statusRow("Kıyafet", outfitItem + " " + outfitShortName(agent.outfitId)),
            statusRow("Davranış", behaviorItem + " " + behaviorText),
            statusRow("Oyuncu", USER_AVATAR + " " + agent.playerName + " · ⭐ " + Math.trunc(agent.stars))
        );
    }

    function updateAgentUI() {
        renderHeroBadge();
        renderStatusPanel();
    }

    function buildChips(result, engineName) {
        const chips = createElement("div", "chips");

        function addChip(text, extraClass) {
            chips.append(createElement("span", extraClass ? "chip " + extraClass : "chip", text));
        }

        if (result.emote) {
            addChip(result.emote + " İfade", "chip-gold");
        }
        if (result.action) {
            const actionLabel = hasOwn(ACTION_LABELS, result.action) ? ACTION_LABELS[result.action] : result.action;
            addChip("🎯 Aksiyon · " + actionLabel);
        }
        if (result.outfitId) {
            const icon = OUTFIT_ICONS[result.outfitId] || "👕";
            addChip("👕 Kıyafet · " + icon + " " + outfitShortName(result.outfitId));
        }
        if (result.targetScene) {
            const icon = SCENE_ICONS[result.targetScene] || "🚪";
            addChip("🚪 Oda · " + icon + " " + sceneLabel(result.targetScene));
        }
        if (engineName && hasOwn(ENGINE_LABELS, engineName)) {
            const chipClass = engineName === "gemini" ? "chip-gemini" : "chip-muted";
            addChip(ENGINE_LABELS[engineName], chipClass);
        }
        return chips;
    }

    function buildIgnoredNotice() {
        const notice = createElement("div", "ignored");
        notice.append(createElement("span", "ignored-icon", "🔒"));

        const text = createElement("span");
        text.append(
            document.createTextNode("Agent Smith şu an pasif, bu mesajı yok saydı. Uyandırmak için "),
            createElement("span", "kbd", "Smith"),
            document.createTextNode(", "),
            createElement("span", "kbd", "Agent"),
            document.createTextNode(" veya "),
            createElement("span", "kbd", "Ajan"),
            document.createTextNode(" yaz.")
        );
        notice.append(text);
        return notice;
    }

    function buildTurnNodes(turn) {
        const userRow = createElement("div", "turn turn-user");
        userRow.append(createElement("div", "avatar avatar-user", USER_AVATAR));

        const userWrap = createElement("div", "bubble-wrap");
        userWrap.append(createElement("div", "bubble user-bubble", turn.text));
        userRow.append(userWrap);

        const nodes = [userRow];

        if (turn.result === null) {
            nodes.push(buildIgnoredNotice());
            return nodes;
        }

        const agentRow = createElement("div", "turn turn-agent");
        agentRow.append(createElement("div", "avatar avatar-agent", ASSISTANT_AVATAR));

        const agentWrap = createElement("div", "bubble-wrap");
        agentWrap.append(createElement("div", "bubble agent-bubble", turn.result.reply));
        agentWrap.append(buildChips(turn.result, turn.engine));
        agentRow.append(agentWrap);
        nodes.push(agentRow);

        return nodes;
    }

    function appendTurn(turn) {
        chatPanel.append.apply(chatPanel, buildTurnNodes(turn));
        emptyPanel.hidden = true;
        chatPanel.hidden = false;
    }

    function scrollToLatest() {
        requestAnimationFrame(function () {
            window.scrollTo({
                top: document.documentElement.scrollHeight,
                behavior: reducedMotionQuery.matches ? "auto" : "smooth",
            });
        });
    }

    function scrollToTop() {
        window.scrollTo({
            top: 0,
            behavior: reducedMotionQuery.matches ? "auto" : "smooth",
        });
    }

    function sendMessage(rawText) {
        const text = String(rawText).trim();
        if (!text) {
            return;
        }

        const result = agent.handleChat(text);
        const turn = {
            text: text,
            result: result,
            engine: result === null ? null : agent.lastEngine,
        };
        turns.push(turn);
        appendTurn(turn);
        updateAgentUI();
        scrollToLatest();
    }

    function resizeComposer() {
        messageInput.style.maxHeight = "none";
        messageInput.style.height = "auto";
        const naturalHeight = messageInput.scrollHeight;
        const nextHeight = Math.min(naturalHeight, 132);
        messageInput.style.height = nextHeight + "px";
        messageInput.style.maxHeight = "";
        messageInput.style.overflowY = naturalHeight >= 132 ? "auto" : "hidden";
        sendButton.disabled = messageInput.value.trim().length === 0;
    }

    function clearComposer() {
        messageInput.value = "";
        resizeComposer();
    }

    function resetConversation() {
        agent = createAgent();
        turns = [];
        chatPanel.replaceChildren();
        chatPanel.hidden = true;
        emptyPanel.hidden = false;
        clearComposer();
        updateAgentUI();
        scrollToTop();
        if (!mobileQuery.matches) {
            messageInput.focus({ preventScroll: true });
        }
    }

    function syncSidebarAccessibility() {
        const isMobile = mobileQuery.matches;
        const isOpen = document.body.classList.contains("sidebar-open");
        if (!isMobile) {
            document.body.classList.remove("sidebar-open");
            sidebar.inert = false;
            sidebar.removeAttribute("aria-hidden");
            sidebarOpen.setAttribute("aria-expanded", "false");
            return;
        }

        sidebar.inert = !isOpen;
        sidebarOpen.setAttribute("aria-expanded", String(isOpen));
        if (isOpen) {
            sidebar.removeAttribute("aria-hidden");
        } else {
            sidebar.setAttribute("aria-hidden", "true");
        }
    }

    function openSidebar() {
        if (!mobileQuery.matches) {
            return;
        }
        document.body.classList.add("sidebar-open");
        sidebar.inert = false;
        sidebar.removeAttribute("aria-hidden");
        sidebarOpen.setAttribute("aria-expanded", "true");
        window.requestAnimationFrame(function () {
            if (document.body.classList.contains("sidebar-open")) {
                sidebarClose.focus({ preventScroll: true });
            }
        });
    }

    function closeSidebar(restoreFocus) {
        if (!document.body.classList.contains("sidebar-open")) {
            syncSidebarAccessibility();
            return;
        }
        document.body.classList.remove("sidebar-open");
        syncSidebarAccessibility();
        if (restoreFocus !== false && mobileQuery.matches) {
            sidebarOpen.focus({ preventScroll: true });
        }
    }

    chatForm.addEventListener("submit", function (event) {
        event.preventDefault();
        const text = messageInput.value;
        if (!text.trim()) {
            return;
        }
        sendMessage(text);
        clearComposer();
        messageInput.focus({ preventScroll: true });
    });

    messageInput.addEventListener("input", resizeComposer);
    messageInput.addEventListener("compositionstart", function () {
        isComposing = true;
    });
    messageInput.addEventListener("compositionend", function () {
        isComposing = false;
    });
    messageInput.addEventListener("keydown", function (event) {
        if (event.key === "Enter" && !event.shiftKey && !isComposing && !event.isComposing) {
            event.preventDefault();
            if (messageInput.value.trim()) {
                chatForm.requestSubmit();
            }
        }
    });

    quickList.addEventListener("click", function (event) {
        const button = event.target.closest("button[data-command]");
        if (!button) {
            return;
        }
        const command = button.dataset.command || "";
        if (mobileQuery.matches && document.body.classList.contains("sidebar-open")) {
            closeSidebar(true);
        }
        sendMessage(command);
        if (!mobileQuery.matches) {
            messageInput.focus({ preventScroll: true });
        }
    });

    resetButton.addEventListener("click", resetConversation);

    sidebarOpen.addEventListener("click", openSidebar);
    sidebarClose.addEventListener("click", function () {
        closeSidebar(true);
    });
    sidebarOverlay.addEventListener("click", function () {
        closeSidebar(true);
    });
    document.addEventListener("keydown", function (event) {
        if (event.key === "Escape" && document.body.classList.contains("sidebar-open")) {
            closeSidebar(true);
        }
    });

    if (typeof mobileQuery.addEventListener === "function") {
        mobileQuery.addEventListener("change", syncSidebarAccessibility);
    } else if (typeof mobileQuery.addListener === "function") {
        mobileQuery.addListener(syncSidebarAccessibility);
    }

    updateAgentUI();
    resizeComposer();
    syncSidebarAccessibility();
})();
