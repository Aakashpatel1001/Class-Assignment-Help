document.addEventListener("DOMContentLoaded", () => {
  initMobileNav();
  initNavAnimation();
  initHeroTabs();
  initCustomSelects();
  initFaqAccordion();
  initEstimatePreview();
  initSubjectPrefill();
  initSubjectFilter();
  initInquiryForm();
  initScrollTopButton();
});

function initMobileNav() {
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.getElementById("primary-navigation");
  if (!toggle || !nav) return;

  toggle.addEventListener("click", () => {
    const isOpen = nav.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", String(isOpen));
  });

  nav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      nav.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
    });
  });
}

function initNavAnimation() {
  const navList = document.querySelector(".nav-list");
  const indicator = document.querySelector(".nav-indicator");
  const links = Array.from(document.querySelectorAll(".nav-link"));
  if (!navList || !indicator || links.length === 0) return;

  const moveIndicatorTo = (targetLink) => {
    if (!targetLink || window.innerWidth <= 1040) {
      indicator.classList.remove("is-visible");
      return;
    }
    const label = targetLink.querySelector(".nav-label") || targetLink;
    const navRect = navList.getBoundingClientRect();
    const labelRect = label.getBoundingClientRect();
    const left = labelRect.left - navRect.left;
    indicator.style.width = `${labelRect.width}px`;
    indicator.style.transform = `translateX(${left}px)`;
    indicator.classList.add("is-visible");
  };

  const getActiveLink = () =>
    links.find((link) => link.classList.contains("is-active")) || links[0];

  const setActiveLink = (activeLink) => {
    links.forEach((link) => {
      link.classList.toggle("is-active", link === activeLink);
    });
    moveIndicatorTo(activeLink);
  };

  links.forEach((link) => {
    link.addEventListener("mouseenter", () => moveIndicatorTo(link));
    link.addEventListener("focus", () => moveIndicatorTo(link));
    link.addEventListener("click", () => setActiveLink(link));
  });

  navList.addEventListener("mouseleave", () => moveIndicatorTo(getActiveLink()));
  window.addEventListener("resize", () => moveIndicatorTo(getActiveLink()));

  // Scroll-spy to glide the active indicator on the homepage
  const isHomePage = window.location.pathname === "/";
  const sectionMap = isHomePage
    ? links
        .map((link) => {
          const href = link.getAttribute("href") || "";
          const hashIndex = href.indexOf("#");
          const hash = hashIndex >= 0 ? href.slice(hashIndex) : "";
          const section = hash ? document.querySelector(hash) : null;
          return section ? { link, section } : null;
        })
        .filter(Boolean)
    : [];

  if ("IntersectionObserver" in window && sectionMap.length > 0) {
    const observer = new IntersectionObserver(
      (entries) => {
        const visible = entries
          .filter((entry) => entry.isIntersecting)
          .sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
        if (!visible) return;
        const match = sectionMap.find((item) => item.section === visible.target);
        if (match) setActiveLink(match.link);
      },
      {
        rootMargin: "-30% 0px -55% 0px",
        threshold: [0.1, 0.35, 0.6],
      }
    );

    sectionMap.forEach(({ section }) => observer.observe(section));
  }

  requestAnimationFrame(() => moveIndicatorTo(getActiveLink()));
}

function initHeroTabs() {
  const tabs = Array.from(document.querySelectorAll(".dossier-tab"));
  const panels = Array.from(document.querySelectorAll(".dossier-panel"));
  if (tabs.length === 0 || panels.length === 0) return;

  tabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      const targetId = tab.getAttribute("aria-controls");
      tabs.forEach((btn) => {
        const active = btn === tab;
        btn.classList.toggle("is-active", active);
        btn.setAttribute("aria-selected", String(active));
      });
      panels.forEach((panel) => {
        const match = panel.id === targetId;
        panel.hidden = !match;
        panel.classList.toggle("is-active", match);
      });
    });
  });
}

function initFaqAccordion() {
  const triggers = document.querySelectorAll(".faq-trigger");
  triggers.forEach((trigger) => {
    trigger.addEventListener("click", () => {
      const expanded = trigger.getAttribute("aria-expanded") === "true";
      const panelId = trigger.getAttribute("aria-controls");
      const panel = panelId ? document.getElementById(panelId) : null;
      if (!panel) return;

      trigger.setAttribute("aria-expanded", String(!expanded));
      panel.hidden = expanded;
    });
  });
}

function initEstimatePreview() {
  const pagesInput = document.getElementById("calc-pages");
  const turnaroundSelect = document.getElementById("calc-turnaround");
  const levelSelect = document.getElementById("calc-level");
  const resultEl = document.getElementById("calc-result");
  const applyBtn = document.getElementById("apply-estimate-btn");

  if (!pagesInput || !turnaroundSelect || !levelSelect || !resultEl) return;

  const rates = { standard: 399, priority: 549, express: 749 };
  const multipliers = { high_school: 0.9, undergraduate: 1.0, graduate: 1.25 };
  const formatINR = (amount) => `\u20B9${Math.round(amount).toLocaleString("en-IN")}`;

  const updateEstimate = () => {
    const pages = Math.max(1, Math.min(100, Number.parseInt(pagesInput.value || "1", 10) || 1));
    const rate = rates[turnaroundSelect.value] || rates.priority;
    const multiplier = multipliers[levelSelect.value] || 1.0;
    const total = pages * rate * multiplier;
    resultEl.textContent = formatINR(total);

    if (applyBtn && !document.getElementById("inquiry-form")) {
      const params = new URLSearchParams({
        pages: String(pages),
        turnaround: turnaroundSelect.value,
        level: levelSelect.value,
      });
      applyBtn.href = `/contact/?${params.toString()}`;
    }
  };

  [pagesInput, turnaroundSelect, levelSelect].forEach((el) => {
    el.addEventListener("input", updateEstimate);
    el.addEventListener("change", updateEstimate);
  });

  if (applyBtn) {
    applyBtn.addEventListener("click", () => {
      const formPages = document.getElementById("inquiry-pages");
      const formTurnaround = document.getElementById("inquiry-turnaround");
      const formLevel = document.getElementById("inquiry-level");

      if (formPages) formPages.value = pagesInput.value;
      if (formTurnaround) {
        formTurnaround.value = turnaroundSelect.value;
        formTurnaround.dispatchEvent(new Event("change", { bubbles: true }));
      }
      if (formLevel) {
        formLevel.value = levelSelect.value;
        formLevel.dispatchEvent(new Event("change", { bubbles: true }));
      }
    });
  }

  updateEstimate();
}

function initCustomSelects() {
  const selects = Array.from(document.querySelectorAll("select[data-custom-select]"));
  if (selects.length === 0) return;

  const closeAll = (except = null) => {
    document.querySelectorAll(".custom-select.is-open").forEach((wrapper) => {
      if (wrapper !== except) {
        wrapper.classList.remove("is-open");
        const trigger = wrapper.querySelector(".custom-select-trigger");
        if (trigger) trigger.setAttribute("aria-expanded", "false");
      }
    });
  };

  selects.forEach((select) => {
    select.classList.add("custom-select-native-hidden");
    select.tabIndex = -1;

    const wrapper = document.createElement("div");
    wrapper.className = "custom-select";

    const trigger = document.createElement("button");
    trigger.type = "button";
    trigger.className = "custom-select-trigger";
    trigger.setAttribute("aria-haspopup", "listbox");
    trigger.setAttribute("aria-expanded", "false");

    const valueSpan = document.createElement("span");
    valueSpan.className = "custom-select-value";

    const chevron = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    chevron.setAttribute("class", "custom-select-chevron");
    chevron.setAttribute("width", "16");
    chevron.setAttribute("height", "16");
    chevron.setAttribute("viewBox", "0 0 24 24");
    chevron.setAttribute("fill", "none");
    chevron.setAttribute("stroke", "currentColor");
    chevron.setAttribute("stroke-width", "2");
    chevron.setAttribute("stroke-linecap", "round");
    chevron.setAttribute("stroke-linejoin", "round");
    chevron.setAttribute("aria-hidden", "true");
    const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
    path.setAttribute("d", "m6 9 6 6 6-6");
    chevron.appendChild(path);

    trigger.append(valueSpan, chevron);

    const menu = document.createElement("div");
    menu.className = "custom-select-menu";
    menu.setAttribute("role", "listbox");

    const optionButtons = [];

    Array.from(select.options).forEach((opt) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "custom-select-option";
      btn.setAttribute("role", "option");
      btn.dataset.value = opt.value;

      const textWrap = document.createElement("span");
      textWrap.className = "custom-option-text";

      const labelEl = document.createElement("span");
      labelEl.className = "custom-option-label";
      labelEl.textContent = opt.textContent;
      textWrap.appendChild(labelEl);

      if (opt.dataset.meta) {
        const metaEl = document.createElement("span");
        metaEl.className = "custom-option-meta";
        metaEl.textContent = opt.dataset.meta;
        textWrap.appendChild(metaEl);
      }

      const checkEl = document.createElement("span");
      checkEl.className = "custom-option-check";
      checkEl.setAttribute("aria-hidden", "true");
      checkEl.textContent = "\u2713";

      btn.append(textWrap, checkEl);

      btn.addEventListener("click", () => {
        select.value = opt.value;
        select.dispatchEvent(new Event("change", { bubbles: true }));
        closeAll();
        trigger.focus();
      });

      optionButtons.push(btn);
      menu.appendChild(btn);
    });

    const syncUI = () => {
      const activeOpt = select.options[select.selectedIndex] || select.options[0];
      valueSpan.textContent = activeOpt ? activeOpt.textContent : "";
      optionButtons.forEach((btn) => {
        const selected = btn.dataset.value === select.value;
        btn.classList.toggle("is-selected", selected);
        btn.setAttribute("aria-selected", String(selected));
      });
    };

    trigger.addEventListener("click", (event) => {
      event.stopPropagation();
      const willOpen = !wrapper.classList.contains("is-open");
      closeAll(wrapper);
      wrapper.classList.toggle("is-open", willOpen);
      trigger.setAttribute("aria-expanded", String(willOpen));
    });

    trigger.addEventListener("keydown", (event) => {
      if (event.key === "ArrowDown" || event.key === "ArrowUp") {
        event.preventDefault();
        wrapper.classList.add("is-open");
        trigger.setAttribute("aria-expanded", "true");
        const selectedBtn = optionButtons.find((b) => b.classList.contains("is-selected")) || optionButtons[0];
        if (selectedBtn) selectedBtn.focus();
      } else if (event.key === "Escape") {
        closeAll();
      }
    });

    menu.addEventListener("keydown", (event) => {
      const idx = optionButtons.indexOf(document.activeElement);
      if (event.key === "ArrowDown") {
        event.preventDefault();
        const next = optionButtons[(idx + 1) % optionButtons.length];
        if (next) next.focus();
      } else if (event.key === "ArrowUp") {
        event.preventDefault();
        const prev = optionButtons[(idx - 1 + optionButtons.length) % optionButtons.length];
        if (prev) prev.focus();
      } else if (event.key === "Escape") {
        closeAll();
        trigger.focus();
      }
    });

    select.addEventListener("change", syncUI);
    if (select.form) {
      select.form.addEventListener("reset", () => requestAnimationFrame(syncUI));
    }

    select.parentNode.insertBefore(wrapper, select.nextSibling);
    wrapper.append(trigger, menu);
    syncUI();
  });

  document.addEventListener("click", (event) => {
    if (!event.target.closest(".custom-select")) {
      closeAll();
    }
  });
}

function initInquiryForm() {
  const form = document.getElementById("inquiry-form");
  const statusEl = document.getElementById("inquiry-status");
  if (!form || !statusEl) return;

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    statusEl.className = "form-status";
    statusEl.textContent = "Scoping your request...";

    const csrfInput = form.querySelector("input[name='csrfmiddlewaretoken']");
    const payload = {
      name: document.getElementById("inquiry-name")?.value || "",
      email: document.getElementById("inquiry-email")?.value || "",
      subject: document.getElementById("inquiry-subject")?.value || "",
      pages: document.getElementById("inquiry-pages")?.value || 4,
      turnaround: document.getElementById("inquiry-turnaround")?.value || "priority",
      level: document.getElementById("inquiry-level")?.value || "undergraduate",
    };

    try {
      const response = await fetch("/api/resources/inquiry/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": csrfInput ? csrfInput.value : "",
        },
        body: JSON.stringify(payload),
      });

      const data = await response.json();
      if (!response.ok || !data.ok) {
        statusEl.className = "form-status is-error";
        statusEl.textContent = data.error || "Unable to submit request. Please review your details.";
        return;
      }

      statusEl.className = "form-status is-success";
      const est = data.estimate
        ? ` Estimated starting total: \u20B9${Number(data.estimate.estimated_inr).toLocaleString("en-IN")}.`
        : "";
      statusEl.textContent = `${data.message}${est}`;
      form.reset();
    } catch (err) {
      statusEl.className = "form-status is-error";
      statusEl.textContent = "Network error while sending your inquiry. Please try again.";
    }
  });
}

function initScrollTopButton() {
  const btn = document.getElementById("scroll-top-btn");
  if (!btn) return;

  const toggleVisibility = () => {
    btn.classList.toggle("is-visible", window.scrollY > 420);
  };

  btn.addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  window.addEventListener("scroll", toggleVisibility, { passive: true });
  toggleVisibility();
}

function initSubjectPrefill() {
  const params = new URLSearchParams(window.location.search);

  const subjectInput = document.getElementById("inquiry-subject");
  const prefillSubject = params.get("subject");
  if (subjectInput && prefillSubject && !subjectInput.value.trim()) {
    subjectInput.value = prefillSubject;
  }

  const pagesInput = document.getElementById("inquiry-pages");
  const prefillPages = params.get("pages");
  if (pagesInput && prefillPages) {
    pagesInput.value = prefillPages;
  }

  const turnaroundSelect = document.getElementById("inquiry-turnaround");
  const prefillTurnaround = params.get("turnaround");
  if (turnaroundSelect && prefillTurnaround && turnaroundSelect.querySelector(`option[value="${prefillTurnaround}"]`)) {
    turnaroundSelect.value = prefillTurnaround;
    turnaroundSelect.dispatchEvent(new Event("change", { bubbles: true }));
  }

  const levelSelect = document.getElementById("inquiry-level");
  const prefillLevel = params.get("level");
  if (levelSelect && prefillLevel && levelSelect.querySelector(`option[value="${prefillLevel}"]`)) {
    levelSelect.value = prefillLevel;
    levelSelect.dispatchEvent(new Event("change", { bubbles: true }));
  }
}

function initSubjectFilter() {
  const input = document.getElementById("subject-filter-input");
  const grid = document.getElementById("subjects-grid");
  const emptyMsg = document.getElementById("subjects-empty-msg");
  if (!input || !grid) return;

  const cards = Array.from(grid.querySelectorAll(".subject-card"));

  const applyFilter = () => {
    const query = input.value.trim().toLowerCase();
    let visibleCount = 0;

    cards.forEach((card) => {
      const haystack = card.dataset.search || "";
      const match = !query || haystack.includes(query);
      card.hidden = !match;
      if (match) visibleCount += 1;
    });

    if (emptyMsg) {
      emptyMsg.hidden = visibleCount > 0;
    }
  };

  input.addEventListener("input", applyFilter);
}
