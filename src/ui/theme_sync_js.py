"""Client-side Components v2 observer that mirrors Streamlit's active theme."""

from __future__ import annotations

THEME_SYNC_HTML = '<div class="ytbot-theme-sync-bridge" aria-hidden="true"></div>'
THEME_SYNC_CSS = (
    ".ytbot-theme-sync-bridge { display: none !important; height: 0 !important; }"
)

THEME_SYNC_JS = """
const FALLBACK_STORAGE_KEY = "ytbot_theme_fallback";
const ACTIVE_THEME_KEY_RE = /^stActiveTheme-.*-v2$/;
const SWITCHING_CLASS = "ytbot-theme-switching";
const SWITCHING_SAFETY_MS = 250;

function hideMountContainer(parentElement) {
  try {
    const c = parentElement?.closest?.('[data-testid="stElementContainer"]');
    if (c) {
      c.style.display = "none";
      c.style.margin = "0";
      c.style.padding = "0";
      c.style.height = "0";
    }
  } catch (_) {}
}

function normalizeTheme(raw) {
  if (typeof raw !== "string") return null;
  const val = raw.trim().toLowerCase();
  if (val === "light" || val === "dark") return val;
  return null;
}

function parseRgbLuminance(colorStr) {
  if (typeof colorStr !== "string") return null;
  const match = colorStr.match(
    /^rgba?\\(\\s*(\\d+(?:\\.\\d+)?)\\s*,\\s*(\\d+(?:\\.\\d+)?)\\s*,\\s*(\\d+(?:\\.\\d+)?)(?:\\s*,\\s*(\\d+(?:\\.\\d+)?))?\\s*\\)$/i
  );
  if (!match) return null;
  const alpha = match[4] !== undefined ? Number(match[4]) : 1;
  if (!Number.isFinite(alpha) || alpha <= 0) return null;
  const r = Number(match[1]);
  const g = Number(match[2]);
  const b = Number(match[3]);
  if (!Number.isFinite(r) || !Number.isFinite(g) || !Number.isFinite(b)) return null;
  return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255;
}

function parseStoredThemeEntry(rawJson) {
  if (!rawJson) return null;
  try {
    const parsed = JSON.parse(rawJson);
    if (!parsed || typeof parsed !== "object") return null;
    const byName = normalizeTheme(parsed.name);
    if (byName) return byName;
    const lowerName = typeof parsed.name === "string" ? parsed.name.trim().toLowerCase() : "";
    if (lowerName === "auto" || lowerName === "system" || lowerName === "use system setting") {
      return null;
    }
    const baseCandidate =
      parsed.themeInput && typeof parsed.themeInput === "object"
        ? parsed.themeInput.base
        : parsed.base;
    if (baseCandidate === 0 || baseCandidate === "0") return "light";
    if (baseCandidate === 1 || baseCandidate === "1") return "dark";
    return normalizeTheme(String(baseCandidate || ""));
  } catch (_) {
    return null;
  }
}

function detectFromLocalStorage() {
  try {
    const exactKey = "stActiveTheme-" + window.location.pathname + "-v2";
    const exactVal = window.localStorage.getItem(exactKey);
    if (exactVal) {
      const parsed = parseStoredThemeEntry(exactVal);
      if (parsed) return parsed;
    }
    for (let i = 0; i < window.localStorage.length; i += 1) {
      const key = window.localStorage.key(i);
      if (!key || key === exactKey || !ACTIVE_THEME_KEY_RE.test(key)) continue;
      const parsed = parseStoredThemeEntry(window.localStorage.getItem(key));
      if (parsed) return parsed;
    }
  } catch (_) {}
  return null;
}

function detectFromFallbackKey() {
  try {
    return normalizeTheme(window.localStorage.getItem(FALLBACK_STORAGE_KEY));
  } catch (_) {
    return null;
  }
}

function detectFromPrefersColorScheme() {
  try {
    if (window.matchMedia && window.matchMedia("(prefers-color-scheme: light)").matches) {
      return "light";
    }
  } catch (_) {}
  return "dark";
}

function detectTheme() {
  const stApp = document.querySelector('[data-testid="stApp"]');
  if (stApp) {
    try {
      const cs = window.getComputedStyle(stApp);
      const scheme = normalizeTheme(cs.colorScheme);
      if (scheme) return scheme;
      const lum = parseRgbLuminance(cs.backgroundColor);
      if (lum !== null) return lum >= 0.5 ? "light" : "dark";
    } catch (_) {}
  }
  const stored = detectFromLocalStorage();
  if (stored) return stored;
  const fallback = detectFromFallbackKey();
  if (fallback) return fallback;
  return detectFromPrefersColorScheme();
}

function applyTheme(theme) {
  const next = normalizeTheme(theme);
  if (!next) return;
  const root = document.documentElement;
  if (!root) return;
  const prev = normalizeTheme(root.dataset.appTheme);
  if (prev && prev !== next) {
    root.classList.add(SWITCHING_CLASS);
    const clearSwitching = () => root.classList.remove(SWITCHING_CLASS);
    const safetyTimer = window.setTimeout(clearSwitching, SWITCHING_SAFETY_MS);
    window.requestAnimationFrame(() => {
      window.requestAnimationFrame(() => {
        window.clearTimeout(safetyTimer);
        clearSwitching();
      });
    });
  }
  if (root.dataset.appTheme !== next) {
    root.dataset.appTheme = next;
  }
  if (root.style.colorScheme !== next) {
    root.style.colorScheme = next;
  }
}

export default function(component) {
  hideMountContainer(component && component.parentElement);
  applyTheme(detectTheme());
  window.requestAnimationFrame(() => applyTheme(detectTheme()));

  if (window.__ytbotThemeSyncBound) return;
  window.__ytbotThemeSyncBound = true;

  let rafPending = false;
  let observedApp = null;
  let appObserver = null;
  let bodyObserver = null;

  const scheduleSync = () => {
    if (rafPending) return;
    rafPending = true;
    window.requestAnimationFrame(() => {
      rafPending = false;
      attachAppObserver();
      applyTheme(detectTheme());
    });
  };

  function attachAppObserver() {
    const stApp = document.querySelector('[data-testid="stApp"]');
    if (!stApp || stApp === observedApp) return;
    observedApp = stApp;
    if (appObserver) appObserver.disconnect();
    appObserver = new MutationObserver(scheduleSync);
    appObserver.observe(stApp, {
      attributes: true,
      attributeFilter: ["class", "style", "data-theme"],
    });
    if (bodyObserver) {
      bodyObserver.disconnect();
      bodyObserver = null;
    }
  }

  if (document.head) {
    const headObserver = new MutationObserver(scheduleSync);
    headObserver.observe(document.head, {
      childList: true,
      subtree: true,
      characterData: true,
    });
  }

  if (document.documentElement) {
    const rootObserver = new MutationObserver(scheduleSync);
    rootObserver.observe(document.documentElement, {
      attributes: true,
      attributeFilter: ["class", "style"],
    });
  }

  attachAppObserver();
  if (!observedApp && document.body) {
    bodyObserver = new MutationObserver(scheduleSync);
    bodyObserver.observe(document.body, { childList: true });
  }

  try {
    const mq = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)");
    if (mq) {
      if (typeof mq.addEventListener === "function") {
        mq.addEventListener("change", scheduleSync);
      } else if (typeof mq.addListener === "function") {
        mq.addListener(scheduleSync);
      }
    }
  } catch (_) {}

  window.addEventListener("storage", scheduleSync);
}
"""
