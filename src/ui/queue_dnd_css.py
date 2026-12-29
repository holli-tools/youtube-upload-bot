"""Scoped Shadow DOM styles for the drag-and-drop queue card list."""

from __future__ import annotations

QUEUE_DND_CSS = """
:host {
    display: block;
    width: 100%;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: var(--ytq-text, #F8FAFC);
    box-sizing: border-box;
    container-type: inline-size;
}

*, *::before, *::after {
    box-sizing: border-box;
}

.ytq-root {
    display: flex;
    flex-direction: column;
    gap: 10px;
    width: 100%;
    position: relative;
}

.ytq-card {
    position: relative;
    display: grid;
    grid-template-columns: 28px 66px minmax(0, 1fr) auto;
    grid-template-rows: auto auto;
    grid-template-areas:
        "grip thumb info actions"
        "grip thumb sched actions";
    align-items: center;
    gap: 5px 14px;
    padding: 12px 14px 12px 10px;
    border-radius: 14px;
    background: var(--ytq-card-bg, rgba(17, 23, 38, 0.84));
    border: 1px solid var(--ytq-card-border, rgba(148, 163, 184, 0.14));
    box-shadow: var(--ytq-card-shadow, inset 0 1px 0 rgba(255, 255, 255, 0.04), 0 4px 16px rgba(0, 0, 0, 0.22));
    transition:
        transform 160ms cubic-bezier(0.22, 1, 0.36, 1),
        border-color 160ms cubic-bezier(0.22, 1, 0.36, 1),
        background 160ms cubic-bezier(0.22, 1, 0.36, 1),
        box-shadow 160ms cubic-bezier(0.22, 1, 0.36, 1),
        opacity 140ms ease;
    user-select: none;
    touch-action: pan-y;
    cursor: grab;
}

.ytq-card a,
.ytq-card button {
    cursor: pointer;
}

.ytq-card:hover {
    border-color: var(--ytq-card-hover-border, rgba(148, 163, 184, 0.28));
    background: var(--ytq-card-hover-bg, rgba(23, 31, 50, 0.92));
    box-shadow: var(--ytq-card-hover-shadow, inset 0 1px 0 rgba(255, 255, 255, 0.06), 0 8px 22px rgba(0, 0, 0, 0.32));
}

.ytq-card--next {
    border-left: 3px solid var(--ytq-next-accent, #FF2B4E);
    background:
        radial-gradient(ellipse at 0% 50%, var(--ytq-next-glow, rgba(255, 43, 78, 0.13)), transparent 58%),
        var(--ytq-next-bg, rgba(17, 23, 38, 0.92));
    border-color: var(--ytq-next-border, rgba(255, 43, 78, 0.28));
    border-left-color: var(--ytq-next-accent, #FF2B4E);
}

.ytq-card--next:hover {
    border-color: var(--ytq-next-hover-border, rgba(255, 43, 78, 0.45));
    border-left-color: var(--ytq-next-accent, #FF2B4E);
}

.ytq-card--placeholder {
    opacity: 0.28;
    border: 1.5px dashed var(--ytq-placeholder-border, rgba(255, 43, 78, 0.55));
    background: var(--ytq-placeholder-bg, rgba(255, 43, 78, 0.05));
    box-shadow: none;
    pointer-events: none;
}

.ytq-card--floating {
    box-shadow: var(
        --ytq-floating-shadow,
        0 20px 44px rgba(0, 0, 0, 0.55),
        0 0 0 1px rgba(255, 43, 78, 0.55)
    );
    background: var(--ytq-floating-bg, rgba(23, 31, 50, 0.98));
    transform: scale(1.015);
    will-change: transform;
    cursor: grabbing;
}

.ytq-grip {
    grid-area: grip;
    display: flex;
    align-items: center;
    justify-content: center;
    min-width: 28px;
    min-height: 44px;
    border-radius: 8px;
    color: var(--ytq-grip-color, rgba(148, 163, 184, 0.55));
    cursor: grab;
    touch-action: none;
    transition: color 140ms ease, background 140ms ease;
}

.ytq-grip:hover {
    color: var(--ytq-text, #F8FAFC);
    background: var(--ytq-grip-hover-bg, rgba(148, 163, 184, 0.12));
}

.ytq-grip:active {
    cursor: grabbing;
    color: var(--ytq-grip-active, #FF8FA3);
}

.ytq-thumb {
    grid-area: thumb;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    width: 66px;
    height: 82px;
    border-radius: 10px;
    overflow: hidden;
    flex-shrink: 0;
    background: var(--ytq-thumb-bg, rgba(10, 13, 20, 0.85));
    border: 1px solid var(--ytq-thumb-border, rgba(148, 163, 184, 0.18));
    text-decoration: none;
    transition: transform 160ms cubic-bezier(0.22, 1, 0.36, 1), border-color 160ms ease;
}

.ytq-thumb:hover {
    transform: scale(1.04);
    border-color: var(--ytq-next-accent, #FF2B4E);
}

.ytq-thumb:focus-visible {
    outline: 2px solid var(--ytq-next-accent, #FF2B4E);
    outline-offset: 2px;
}

.ytq-thumb img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center;
    display: block;
}

.ytq-thumb-empty {
    font-size: 1.4rem;
    opacity: 0.7;
}

.ytq-play {
    position: absolute;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(10, 13, 20, 0.38);
    opacity: 0;
    transition: opacity 150ms ease;
    pointer-events: none;
}

.ytq-play-dot {
    width: 28px;
    height: 28px;
    border-radius: 999px;
    background: rgba(255, 43, 78, 0.92);
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
}

.ytq-thumb:hover .ytq-play,
.ytq-thumb:focus-visible .ytq-play {
    opacity: 1;
}

.ytq-format-pill {
    position: absolute;
    left: 4px;
    bottom: 4px;
    padding: 1px 6px;
    border-radius: 5px;
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    text-transform: uppercase;
    color: #F8FAFC;
    background: rgba(10, 13, 20, 0.78);
    backdrop-filter: blur(4px);
    border: 1px solid rgba(255, 255, 255, 0.14);
    pointer-events: none;
}

.ytq-info {
    grid-area: info;
    display: flex;
    flex-direction: column;
    gap: 4px;
    min-width: 0;
}

.ytq-title-row {
    display: flex;
    align-items: center;
    gap: 8px;
    min-width: 0;
    flex-wrap: nowrap;
}

.ytq-badge {
    display: inline-flex;
    align-items: center;
    padding: 2px 8px;
    border-radius: 999px;
    font-size: 0.71rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
    flex-shrink: 0;
    background: var(--ytq-badge-bg, rgba(148, 163, 184, 0.14));
    border: 1px solid var(--ytq-badge-border, rgba(148, 163, 184, 0.25));
    color: var(--ytq-badge-text, #CBD5E1);
}

.ytq-badge--next {
    background: var(--ytq-badge-bg, rgba(148, 163, 184, 0.14));
    border-color: var(--ytq-badge-border, rgba(148, 163, 184, 0.25));
    color: var(--ytq-badge-text, #CBD5E1);
}

.ytq-filename {
    font-size: 0.94rem;
    font-weight: 600;
    color: var(--ytq-text, #F8FAFC);
    line-height: 1.25;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
    min-width: 0;
}

.ytq-meta-wrap {
    display: flex;
    align-items: center;
    min-width: 0;
    overflow: hidden;
    font-size: 0.78rem;
    line-height: 1.35;
    color: var(--ytq-muted, #94A3B8);
    font-variant-numeric: tabular-nums;
}

.ytq-meta-tech {
    display: flex;
    align-items: center;
    flex-shrink: 0;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.ytq-meta-item {
    white-space: nowrap;
}

.ytq-meta-item + .ytq-meta-item::before {
    content: "•";
    margin: 0 5px;
    opacity: 0.55;
}

.ytq-location {
    min-width: 0;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}

.ytq-location::before {
    content: "•";
    margin: 0 6px;
    opacity: 0.55;
}

.ytq-schedule {
    grid-area: sched;
    display: inline-flex;
    align-items: center;
    flex-wrap: nowrap;
    white-space: nowrap;
    gap: 6px;
    width: fit-content;
    max-width: 100%;
    overflow: hidden;
    padding: 3px 9px;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 600;
    font-variant-numeric: tabular-nums;
    color: var(--ytq-sched-text, #E2E8F0);
    background: var(--ytq-sched-bg, rgba(30, 41, 59, 0.72));
    border: 1px solid var(--ytq-sched-border, rgba(148, 163, 184, 0.18));
}

.ytq-schedule-label {
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
    min-width: 0;
}

.ytq-schedule--paused {
    color: var(--ytq-muted, #94A3B8);
    font-weight: 500;
}

.ytq-schedule--today {
    background: var(--ytq-today-bg, rgba(255, 43, 78, 0.14));
    border-color: var(--ytq-today-border, rgba(255, 43, 78, 0.34));
    color: var(--ytq-today-text, #FECDD3);
}

.ytq-schedule--tomorrow {
    background: var(--ytq-tomorrow-bg, rgba(250, 204, 21, 0.13));
    border-color: var(--ytq-tomorrow-border, rgba(250, 204, 21, 0.30));
    color: var(--ytq-tomorrow-text, #FEF08A);
}

.ytq-timer {
    color: var(--ytq-timer-warn, #FBBF24);
    font-weight: 700;
    white-space: nowrap;
    flex-shrink: 0;
}

.ytq-timer--due {
    color: var(--ytq-timer-due, #4ADE80);
}

.ytq-actions {
    grid-area: actions;
    display: flex;
    align-items: center;
    gap: 8px;
    flex-shrink: 0;
}

.ytq-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    min-height: 36px;
    padding: 0 11px;
    border-radius: 9px;
    font-family: inherit;
    font-size: 0.78rem;
    font-weight: 600;
    color: var(--ytq-btn-text, #CBD5E1);
    background: var(--ytq-btn-bg, rgba(30, 41, 59, 0.58));
    border: 1px solid var(--ytq-btn-border, rgba(148, 163, 184, 0.22));
    cursor: pointer;
    white-space: nowrap;
    transition: background 140ms ease, border-color 140ms ease, color 140ms ease, transform 120ms ease;
}

.ytq-btn:hover {
    background: var(--ytq-btn-hover-bg, rgba(51, 65, 85, 0.75));
    border-color: var(--ytq-btn-hover-border, rgba(148, 163, 184, 0.42));
    color: var(--ytq-btn-hover-text, #FFFFFF);
}

.ytq-btn:active {
    transform: translateY(1px);
}

.ytq-btn:focus-visible {
    outline: 2px solid var(--ytq-next-accent, #FF2B4E);
    outline-offset: 2px;
}

.ytq-btn--icon {
    width: 36px;
    padding: 0;
    color: var(--ytq-muted, #94A3B8);
}

.ytq-btn--danger:hover {
    background: var(--ytq-danger-hover-bg, rgba(255, 43, 78, 0.16));
    border-color: var(--ytq-danger-hover-border, rgba(255, 43, 78, 0.48));
    color: var(--ytq-danger-hover-text, #FF8FA3);
}

.ytq-confirm-group {
    display: inline-flex;
    align-items: center;
    gap: 6px;
}

.ytq-btn--danger-confirm {
    background: var(--ytq-confirm-bg, rgba(255, 43, 78, 0.22));
    border-color: var(--ytq-confirm-border, rgba(255, 43, 78, 0.55));
    color: var(--ytq-confirm-text, #FECDD3);
}

.ytq-btn--danger-confirm:hover {
    background: var(--ytq-confirm-hover-bg, rgba(255, 43, 78, 0.34));
    border-color: var(--ytq-confirm-hover-border, rgba(255, 43, 78, 0.78));
    color: var(--ytq-confirm-hover-text, #FFFFFF);
}

@media (hover: none) and (pointer: coarse) {
    .ytq-play {
        opacity: 1;
        background: transparent;
        align-items: flex-start;
        justify-content: flex-end;
        padding: 4px;
    }
    .ytq-play-dot {
        width: 22px;
        height: 22px;
        background: rgba(10, 13, 20, 0.74);
        border: 1px solid rgba(255, 255, 255, 0.25);
    }
}

@container (max-width: 640px) {
    .ytq-card {
        grid-template-columns: 24px 50px minmax(0, 1fr);
        grid-template-rows: auto auto auto;
        grid-template-areas:
            "grip thumb info"
            "grip sched sched"
            "grip actions actions";
        gap: 7px 9px;
        padding: 9px 10px 9px 4px;
    }
    .ytq-grip {
        min-width: 24px;
    }
    .ytq-thumb {
        width: 50px;
        height: 62px;
        border-radius: 9px;
    }
    .ytq-filename {
        font-size: 0.88rem;
    }
    .ytq-badge {
        font-size: 0.68rem;
        padding: 1px 7px;
    }
    .ytq-meta-wrap {
        flex-direction: column;
        align-items: flex-start;
        gap: 2px;
        font-size: 0.72rem;
        line-height: 1.3;
    }
    .ytq-meta-tech {
        max-width: 100%;
    }
    .ytq-meta-res {
        display: none;
    }
    .ytq-location {
        max-width: 100%;
    }
    .ytq-location::before {
        content: none;
        margin: 0;
    }
    .ytq-schedule {
        font-size: 0.72rem;
        padding: 3px 9px;
        gap: 5px;
    }
    .ytq-actions {
        justify-content: space-between;
        padding-top: 7px;
        border-top: 1px solid var(--ytq-divider, rgba(148, 163, 184, 0.12));
    }
    .ytq-btn {
        min-height: 36px;
        font-size: 0.75rem;
        padding: 0 10px;
    }
    .ytq-btn--skip {
        flex: 1 1 auto;
    }
    .ytq-btn--icon {
        width: 36px;
        padding: 0;
    }
    .ytq-confirm-group {
        width: 100%;
        justify-content: flex-end;
    }
}

@media (max-width: 640px) {
    .ytq-card {
        grid-template-columns: 24px 50px minmax(0, 1fr);
        grid-template-rows: auto auto auto;
        grid-template-areas:
            "grip thumb info"
            "grip sched sched"
            "grip actions actions";
        gap: 7px 9px;
        padding: 9px 10px 9px 4px;
    }
    .ytq-grip {
        min-width: 24px;
    }
    .ytq-thumb {
        width: 50px;
        height: 62px;
        border-radius: 9px;
    }
    .ytq-filename {
        font-size: 0.88rem;
    }
    .ytq-badge {
        font-size: 0.68rem;
        padding: 1px 7px;
    }
    .ytq-meta-wrap {
        flex-direction: column;
        align-items: flex-start;
        gap: 2px;
        font-size: 0.72rem;
        line-height: 1.3;
    }
    .ytq-meta-tech {
        max-width: 100%;
    }
    .ytq-meta-res {
        display: none;
    }
    .ytq-location {
        max-width: 100%;
    }
    .ytq-location::before {
        content: none;
        margin: 0;
    }
    .ytq-schedule {
        font-size: 0.72rem;
        padding: 3px 9px;
        gap: 5px;
    }
    .ytq-actions {
        justify-content: space-between;
        padding-top: 7px;
        border-top: 1px solid var(--ytq-divider, rgba(148, 163, 184, 0.12));
    }
    .ytq-btn {
        min-height: 36px;
        font-size: 0.75rem;
        padding: 0 10px;
    }
    .ytq-btn--skip {
        flex: 1 1 auto;
    }
    .ytq-btn--icon {
        width: 36px;
        padding: 0;
    }
    .ytq-confirm-group {
        width: 100%;
        justify-content: flex-end;
    }
}

@media (prefers-reduced-motion: reduce) {
    .ytq-card,
    .ytq-thumb,
    .ytq-play,
    .ytq-btn {
        transition-duration: 0.01ms !important;
    }
}
"""
