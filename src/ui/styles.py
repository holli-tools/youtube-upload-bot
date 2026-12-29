"""Central desktop and mobile CSS styles with native Dark and Light theme tokens."""

from __future__ import annotations

import streamlit as st

_APP_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    :root {
        --ytbot-font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        --ytbot-radius: 14px;
        --ytbot-ease: cubic-bezier(0.22, 1, 0.36, 1);
        --ytbot-text-heading: 1.0625rem;
        --ytbot-text-body: 0.92rem;
        --ytbot-text-sm: 0.8rem;

        /* Dark theme (default) */
        --ytbot-bg: #0A0D14;
        --ytbot-bg-glow-1: rgba(255, 43, 78, 0.085);
        --ytbot-bg-glow-2: rgba(56, 189, 248, 0.05);
        --ytbot-header-bg: rgba(10, 13, 20, 0.78);
        --ytbot-surface: rgba(17, 23, 38, 0.78);
        --ytbot-surface-elevated: rgba(24, 32, 52, 0.82);
        --ytbot-border: rgba(148, 163, 184, 0.14);
        --ytbot-border-strong: rgba(148, 163, 184, 0.28);
        --ytbot-divider: rgba(148, 163, 184, 0.12);
        --ytbot-card-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04), 0 8px 24px rgba(0, 0, 0, 0.22);

        --ytbot-text: #F8FAFC;
        --ytbot-text-secondary: #E2E8F0;
        --ytbot-text-subtle: #CBD5E1;
        --ytbot-muted: #94A3B8;
        --ytbot-placeholder: #94A3B8;
        --ytbot-link: #60A5FA;
        --ytbot-link-hover: #93C5FD;
        --ytbot-title-hover: #FF8FA3;

        --ytbot-accent: #FF2B4E;
        --ytbot-accent-hover: #E11D48;
        --ytbot-accent-soft: rgba(255, 43, 78, 0.16);
        --ytbot-accent-border: rgba(255, 43, 78, 0.45);
        --ytbot-accent-glow: rgba(255, 43, 78, 0.35);
        --ytbot-primary-border: rgba(255, 143, 163, 0.28);
        --ytbot-primary-shadow: 0 6px 18px rgba(255, 43, 78, 0.24);
        --ytbot-primary-shadow-hover: 0 8px 24px rgba(255, 43, 78, 0.36);

        --ytbot-btn-sec-bg: rgba(30, 41, 59, 0.56);
        --ytbot-btn-sec-border: rgba(148, 163, 184, 0.22);
        --ytbot-btn-sec-text: #E2E8F0;
        --ytbot-btn-sec-hover-bg: rgba(51, 65, 85, 0.72);
        --ytbot-btn-sec-hover-border: rgba(148, 163, 184, 0.38);
        --ytbot-btn-sec-hover-text: #FFFFFF;

        --ytbot-seg-track-bg: rgba(10, 13, 20, 0.62);
        --ytbot-seg-text: #CBD5E1;
        --ytbot-seg-active-bg: rgba(255, 43, 78, 0.16);
        --ytbot-seg-active-border: rgba(255, 43, 78, 0.45);
        --ytbot-seg-active-text: #FFFFFF;
        --ytbot-seg-active-shadow: 0 2px 10px rgba(255, 43, 78, 0.14);

        --ytbot-input-bg: rgba(10, 13, 20, 0.68);
        --ytbot-input-border: rgba(148, 163, 184, 0.22);
        --ytbot-input-border-hover: rgba(148, 163, 184, 0.42);
        --ytbot-dropzone-bg: rgba(10, 13, 20, 0.52);
        --ytbot-dropzone-border: rgba(148, 163, 184, 0.26);
        --ytbot-dropzone-hover-bg: rgba(255, 43, 78, 0.05);

        --ytbot-ver-bg: rgba(148, 163, 184, 0.10);
        --ytbot-ver-border: rgba(148, 163, 184, 0.24);
        --ytbot-ver-text: #CBD5E1;

        --ytbot-pill-bg: rgba(30, 41, 59, 0.68);
        --ytbot-pill-border: rgba(148, 163, 184, 0.20);
        --ytbot-pill-text: #E2E8F0;
        --ytbot-pill-done-bg: rgba(20, 83, 45, 0.28);
        --ytbot-pill-done-border: rgba(74, 222, 128, 0.38);
        --ytbot-pill-done-text: #BBF7D0;

        --ytbot-cross-bg: rgba(56, 189, 248, 0.12);
        --ytbot-cross-border: rgba(56, 189, 248, 0.35);
        --ytbot-cross-text: #BAE6FD;

        --ytbot-thumb-bg: rgba(10, 13, 20, 0.85);
        --ytbot-thumb-border: rgba(148, 163, 184, 0.20);
        --ytbot-thumb-empty-bg: rgba(255, 255, 255, 0.04);

        --ytbot-fab-bg: rgba(17, 23, 38, 0.86);
        --ytbot-fab-border: rgba(148, 163, 184, 0.28);
        --ytbot-fab-text: #F8FAFC;
        --ytbot-fab-shadow: 0 10px 28px rgba(0, 0, 0, 0.45);

        --ytbot-overlay-bg: rgba(10, 13, 20, 0.58);
        --ytbot-overlay-card-bg: rgba(17, 23, 38, 0.94);
        --ytbot-overlay-card-shadow: 0 12px 32px rgba(0, 0, 0, 0.5);
        --ytbot-spinner-track: rgba(148, 163, 184, 0.35);

        --ytbot-timer-warn: #FBBF24;
        --ytbot-timer-due: #4ADE80;
        --ytbot-danger-text: rgba(248, 113, 113, 0.9);
        --ytbot-alert-bg: rgba(127, 29, 29, 0.96);
        --ytbot-alert-border: rgba(248, 113, 113, 0.7);
        --ytbot-alert-text: #FEF2F2;
        --ytbot-alert-close: #FECACA;
        --ytbot-alert-shadow: 0 10px 28px rgba(0, 0, 0, 0.5);

        --ytbot-sk-base: #1E293B;
        --ytbot-sk-hi-mix: #F8FAFC;
        --ytbot-views-sk-1: rgba(148, 163, 184, 0.10);
        --ytbot-views-sk-2: rgba(148, 163, 184, 0.24);

        /* Shadow DOM queue DnD tokens (inherited across Shadow boundary) */
        --ytq-text: #F8FAFC;
        --ytq-text-secondary: #E2E8F0;
        --ytq-text-subtle: #CBD5E1;
        --ytq-muted: #94A3B8;
        --ytq-card-bg: rgba(17, 23, 38, 0.84);
        --ytq-card-hover-bg: rgba(23, 31, 50, 0.92);
        --ytq-card-border: rgba(148, 163, 184, 0.14);
        --ytq-card-hover-border: rgba(148, 163, 184, 0.28);
        --ytq-card-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04), 0 4px 16px rgba(0, 0, 0, 0.22);
        --ytq-card-hover-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06), 0 8px 22px rgba(0, 0, 0, 0.32);
        --ytq-next-accent: #FF2B4E;
        --ytq-next-bg: rgba(17, 23, 38, 0.92);
        --ytq-next-glow: rgba(255, 43, 78, 0.13);
        --ytq-next-border: rgba(255, 43, 78, 0.28);
        --ytq-next-hover-border: rgba(255, 43, 78, 0.45);
        --ytq-placeholder-bg: rgba(255, 43, 78, 0.05);
        --ytq-placeholder-border: rgba(255, 43, 78, 0.55);
        --ytq-floating-bg: rgba(23, 31, 50, 0.98);
        --ytq-floating-shadow: 0 20px 44px rgba(0, 0, 0, 0.55), 0 0 0 1px rgba(255, 43, 78, 0.55);
        --ytq-grip-color: rgba(148, 163, 184, 0.55);
        --ytq-grip-hover-bg: rgba(148, 163, 184, 0.12);
        --ytq-grip-active: #FF8FA3;
        --ytq-thumb-bg: rgba(10, 13, 20, 0.85);
        --ytq-thumb-border: rgba(148, 163, 184, 0.18);
        --ytq-badge-bg: rgba(148, 163, 184, 0.14);
        --ytq-badge-border: rgba(148, 163, 184, 0.25);
        --ytq-badge-text: #CBD5E1;
        --ytq-sched-bg: rgba(30, 41, 59, 0.72);
        --ytq-sched-border: rgba(148, 163, 184, 0.18);
        --ytq-sched-text: #E2E8F0;
        --ytq-today-bg: rgba(255, 43, 78, 0.14);
        --ytq-today-border: rgba(255, 43, 78, 0.34);
        --ytq-today-text: #FECDD3;
        --ytq-tomorrow-bg: rgba(250, 204, 21, 0.13);
        --ytq-tomorrow-border: rgba(250, 204, 21, 0.30);
        --ytq-tomorrow-text: #FEF08A;
        --ytq-timer-warn: #FBBF24;
        --ytq-timer-due: #4ADE80;
        --ytq-btn-bg: rgba(30, 41, 59, 0.58);
        --ytq-btn-border: rgba(148, 163, 184, 0.22);
        --ytq-btn-text: #CBD5E1;
        --ytq-btn-hover-bg: rgba(51, 65, 85, 0.75);
        --ytq-btn-hover-border: rgba(148, 163, 184, 0.42);
        --ytq-btn-hover-text: #FFFFFF;
        --ytq-danger-hover-bg: rgba(255, 43, 78, 0.16);
        --ytq-danger-hover-border: rgba(255, 43, 78, 0.48);
        --ytq-danger-hover-text: #FF8FA3;
        --ytq-confirm-bg: rgba(255, 43, 78, 0.22);
        --ytq-confirm-border: rgba(255, 43, 78, 0.55);
        --ytq-confirm-text: #FECDD3;
        --ytq-confirm-hover-bg: rgba(255, 43, 78, 0.34);
        --ytq-confirm-hover-border: rgba(255, 43, 78, 0.78);
        --ytq-confirm-hover-text: #FFFFFF;
        --ytq-divider: rgba(148, 163, 184, 0.12);
    }

    :root[data-app-theme="light"] {
        --ytbot-bg: #F8FAFC;
        --ytbot-bg-glow-1: rgba(225, 29, 72, 0.055);
        --ytbot-bg-glow-2: rgba(2, 132, 199, 0.055);
        --ytbot-header-bg: rgba(248, 250, 252, 0.86);
        --ytbot-surface: #FFFFFF;
        --ytbot-surface-elevated: #F1F5F9;
        --ytbot-border: rgba(15, 23, 42, 0.11);
        --ytbot-border-strong: rgba(15, 23, 42, 0.22);
        --ytbot-divider: rgba(15, 23, 42, 0.10);
        --ytbot-card-shadow: 0 1px 2px rgba(15, 23, 42, 0.04), 0 6px 18px rgba(15, 23, 42, 0.06);

        --ytbot-text: #0F172A;
        --ytbot-text-secondary: #1E293B;
        --ytbot-text-subtle: #334155;
        --ytbot-muted: #475569;
        --ytbot-placeholder: #64748B;
        --ytbot-link: #0369A1;
        --ytbot-link-hover: #075985;
        --ytbot-title-hover: #BE123C;

        --ytbot-accent: #E11D48;
        --ytbot-accent-hover: #BE123C;
        --ytbot-accent-soft: rgba(225, 29, 72, 0.11);
        --ytbot-accent-border: rgba(225, 29, 72, 0.42);
        --ytbot-accent-glow: rgba(225, 29, 72, 0.24);
        --ytbot-primary-border: rgba(190, 18, 60, 0.35);
        --ytbot-primary-shadow: 0 4px 14px rgba(225, 29, 72, 0.22);
        --ytbot-primary-shadow-hover: 0 6px 20px rgba(225, 29, 72, 0.32);

        --ytbot-btn-sec-bg: #FFFFFF;
        --ytbot-btn-sec-border: rgba(15, 23, 42, 0.16);
        --ytbot-btn-sec-text: #1E293B;
        --ytbot-btn-sec-hover-bg: #F1F5F9;
        --ytbot-btn-sec-hover-border: rgba(15, 23, 42, 0.28);
        --ytbot-btn-sec-hover-text: #0F172A;

        --ytbot-seg-track-bg: #E2E8F0;
        --ytbot-seg-text: #334155;
        --ytbot-seg-active-bg: #FFFFFF;
        --ytbot-seg-active-border: rgba(225, 29, 72, 0.42);
        --ytbot-seg-active-text: #9F1239;
        --ytbot-seg-active-shadow: 0 1px 3px rgba(15, 23, 42, 0.10), 0 0 0 1px rgba(225, 29, 72, 0.08);

        --ytbot-input-bg: #FFFFFF;
        --ytbot-input-border: rgba(15, 23, 42, 0.18);
        --ytbot-input-border-hover: rgba(15, 23, 42, 0.34);
        --ytbot-dropzone-bg: #F8FAFC;
        --ytbot-dropzone-border: rgba(15, 23, 42, 0.22);
        --ytbot-dropzone-hover-bg: rgba(225, 29, 72, 0.04);

        --ytbot-ver-bg: #F1F5F9;
        --ytbot-ver-border: rgba(15, 23, 42, 0.14);
        --ytbot-ver-text: #334155;

        --ytbot-pill-bg: #F1F5F9;
        --ytbot-pill-border: rgba(15, 23, 42, 0.14);
        --ytbot-pill-text: #1E293B;
        --ytbot-pill-done-bg: #DCFCE7;
        --ytbot-pill-done-border: rgba(22, 101, 52, 0.30);
        --ytbot-pill-done-text: #166534;

        --ytbot-cross-bg: #E0F2FE;
        --ytbot-cross-border: rgba(3, 105, 161, 0.30);
        --ytbot-cross-text: #0369A1;

        --ytbot-thumb-bg: #E2E8F0;
        --ytbot-thumb-border: rgba(15, 23, 42, 0.14);
        --ytbot-thumb-empty-bg: #F1F5F9;

        --ytbot-fab-bg: rgba(255, 255, 255, 0.94);
        --ytbot-fab-border: rgba(15, 23, 42, 0.18);
        --ytbot-fab-text: #0F172A;
        --ytbot-fab-shadow: 0 8px 24px rgba(15, 23, 42, 0.14);

        --ytbot-overlay-bg: rgba(248, 250, 252, 0.72);
        --ytbot-overlay-card-bg: #FFFFFF;
        --ytbot-overlay-card-shadow: 0 12px 32px rgba(15, 23, 42, 0.16);
        --ytbot-spinner-track: rgba(15, 23, 42, 0.16);

        --ytbot-timer-warn: #92400E;
        --ytbot-timer-due: #166534;
        --ytbot-danger-text: #991B1B;
        --ytbot-alert-bg: #FEF2F2;
        --ytbot-alert-border: rgba(185, 28, 28, 0.45);
        --ytbot-alert-text: #991B1B;
        --ytbot-alert-close: #991B1B;
        --ytbot-alert-shadow: 0 10px 28px rgba(15, 23, 42, 0.16);

        --ytbot-sk-base: #E2E8F0;
        --ytbot-sk-hi-mix: #FFFFFF;
        --ytbot-views-sk-1: rgba(15, 23, 42, 0.06);
        --ytbot-views-sk-2: rgba(15, 23, 42, 0.14);

        /* Shadow DOM queue DnD tokens (light) */
        --ytq-text: #0F172A;
        --ytq-text-secondary: #1E293B;
        --ytq-text-subtle: #334155;
        --ytq-muted: #475569;
        --ytq-card-bg: #FFFFFF;
        --ytq-card-hover-bg: #F8FAFC;
        --ytq-card-border: rgba(15, 23, 42, 0.11);
        --ytq-card-hover-border: rgba(15, 23, 42, 0.24);
        --ytq-card-shadow: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 12px rgba(15, 23, 42, 0.06);
        --ytq-card-hover-shadow: 0 4px 16px rgba(15, 23, 42, 0.10);
        --ytq-next-accent: #E11D48;
        --ytq-next-bg: #FFFFFF;
        --ytq-next-glow: rgba(225, 29, 72, 0.07);
        --ytq-next-border: rgba(225, 29, 72, 0.30);
        --ytq-next-hover-border: rgba(225, 29, 72, 0.48);
        --ytq-placeholder-bg: rgba(225, 29, 72, 0.06);
        --ytq-placeholder-border: rgba(225, 29, 72, 0.55);
        --ytq-floating-bg: #FFFFFF;
        --ytq-floating-shadow: 0 18px 40px rgba(15, 23, 42, 0.18), 0 0 0 1px rgba(225, 29, 72, 0.45);
        --ytq-grip-color: #64748B;
        --ytq-grip-hover-bg: rgba(15, 23, 42, 0.07);
        --ytq-grip-active: #BE123C;
        --ytq-thumb-bg: #E2E8F0;
        --ytq-thumb-border: rgba(15, 23, 42, 0.14);
        --ytq-badge-bg: #F1F5F9;
        --ytq-badge-border: rgba(15, 23, 42, 0.14);
        --ytq-badge-text: #334155;
        --ytq-sched-bg: #F1F5F9;
        --ytq-sched-border: rgba(15, 23, 42, 0.14);
        --ytq-sched-text: #1E293B;
        --ytq-today-bg: #FFE4E6;
        --ytq-today-border: rgba(190, 18, 60, 0.32);
        --ytq-today-text: #9F1239;
        --ytq-tomorrow-bg: #FEF3C7;
        --ytq-tomorrow-border: rgba(146, 64, 14, 0.30);
        --ytq-tomorrow-text: #92400E;
        --ytq-timer-warn: #92400E;
        --ytq-timer-due: #166534;
        --ytq-btn-bg: #FFFFFF;
        --ytq-btn-border: rgba(15, 23, 42, 0.16);
        --ytq-btn-text: #334155;
        --ytq-btn-hover-bg: #F1F5F9;
        --ytq-btn-hover-border: rgba(15, 23, 42, 0.30);
        --ytq-btn-hover-text: #0F172A;
        --ytq-danger-hover-bg: #FFE4E6;
        --ytq-danger-hover-border: rgba(190, 18, 60, 0.42);
        --ytq-danger-hover-text: #991B1B;
        --ytq-confirm-bg: #FEE2E2;
        --ytq-confirm-border: rgba(185, 28, 28, 0.45);
        --ytq-confirm-text: #991B1B;
        --ytq-confirm-hover-bg: #FECACA;
        --ytq-confirm-hover-border: rgba(185, 28, 28, 0.65);
        --ytq-confirm-hover-text: #7F1D1D;
        --ytq-divider: rgba(15, 23, 42, 0.10);
    }

    html.ytbot-theme-switching *,
    html.ytbot-theme-switching *::before,
    html.ytbot-theme-switching *::after {
        transition: none !important;
    }

    html, body, [class*="stApp"] {
        font-family: var(--ytbot-font-sans);
    }

    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(ellipse 75% 42% at 50% -10%, var(--ytbot-bg-glow-1), transparent 72%),
            radial-gradient(ellipse 55% 35% at 88% 0%, var(--ytbot-bg-glow-2), transparent 70%),
            var(--ytbot-bg);
    }

    header[data-testid="stHeader"] {
        background: var(--ytbot-header-bg) !important;
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
    }

    section[data-testid="stSidebar"],
    div[data-testid="stSidebarCollapsedControl"] {
        display: none !important;
    }

    [data-testid="stMain"] {
        scrollbar-gutter: stable;
    }

    .block-container,
    [data-testid="stMainBlockContainer"] {
        max-width: 1120px;
        padding-top: 2.85rem !important;
        padding-bottom: 4.5rem;
        padding-left: 1.5rem;
        padding-right: 1.5rem;
    }

    /* Elevated cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: var(--ytbot-radius);
        border: 1px solid var(--ytbot-border);
        background: var(--ytbot-surface);
        box-shadow: var(--ytbot-card-shadow);
        transition: border-color 180ms var(--ytbot-ease), box-shadow 180ms var(--ytbot-ease);
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: var(--ytbot-border-strong);
    }

    div[data-testid="stExpander"] {
        border-radius: var(--ytbot-radius);
        border: 1px solid var(--ytbot-border);
        background: var(--ytbot-surface);
        overflow: hidden;
    }

    div[data-testid="stExpander"] summary {
        font-weight: 600;
        color: var(--ytbot-text);
    }

    /* Modern buttons */
    button[kind="primary"],
    a[data-testid="stBaseButton-primary"] {
        background: linear-gradient(135deg, var(--ytbot-accent) 0%, var(--ytbot-accent-hover) 100%) !important;
        border: 1px solid var(--ytbot-primary-border) !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        color: #FFFFFF !important;
        box-shadow: var(--ytbot-primary-shadow) !important;
        transition: transform 150ms var(--ytbot-ease), box-shadow 150ms var(--ytbot-ease), filter 150ms ease !important;
    }

    button[kind="primary"] p,
    button[kind="primary"] span,
    a[data-testid="stBaseButton-primary"] p,
    a[data-testid="stBaseButton-primary"] span {
        color: #FFFFFF !important;
    }

    button[kind="primary"]:hover,
    a[data-testid="stBaseButton-primary"]:hover {
        filter: brightness(1.06);
        box-shadow: var(--ytbot-primary-shadow-hover) !important;
        transform: translateY(-1px);
    }

    button[kind="secondary"],
    a[data-testid="stBaseButton-secondary"] {
        background: var(--ytbot-btn-sec-bg) !important;
        border: 1px solid var(--ytbot-btn-sec-border) !important;
        border-radius: 10px !important;
        font-weight: 500 !important;
        color: var(--ytbot-btn-sec-text) !important;
        transition: background 150ms ease, border-color 150ms ease, transform 150ms var(--ytbot-ease) !important;
    }

    button[kind="secondary"] p,
    a[data-testid="stBaseButton-secondary"] p {
        color: inherit !important;
    }

    button[kind="secondary"]:hover,
    a[data-testid="stBaseButton-secondary"]:hover {
        background: var(--ytbot-btn-sec-hover-bg) !important;
        border-color: var(--ytbot-btn-sec-hover-border) !important;
        color: var(--ytbot-btn-sec-hover-text) !important;
    }

    /* Modern segmented control track */
    div[data-testid="stSegmentedControl"] {
        background: var(--ytbot-seg-track-bg);
        border: 1px solid var(--ytbot-border);
        border-radius: 12px;
        padding: 3px;
    }

    div[data-testid="stSegmentedControl"] button {
        border-radius: 9px !important;
        font-weight: 600 !important;
        border-color: transparent !important;
        color: var(--ytbot-seg-text) !important;
        transition: background 160ms var(--ytbot-ease), color 160ms ease !important;
    }

    div[data-testid="stSegmentedControl"] button p {
        color: inherit !important;
    }

    div[data-testid="stSegmentedControl"] button[aria-pressed="true"],
    div[data-testid="stSegmentedControl"] button[aria-checked="true"],
    div[data-testid="stSegmentedControl"] button[kind="segmented_controlActive"] {
        background: var(--ytbot-seg-active-bg) !important;
        border: 1px solid var(--ytbot-seg-active-border) !important;
        color: var(--ytbot-seg-active-text) !important;
        box-shadow: var(--ytbot-seg-active-shadow);
    }

    /* Inputs & file uploader */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        background: var(--ytbot-input-bg) !important;
        border-color: var(--ytbot-input-border) !important;
        border-radius: 10px !important;
    }

    div[data-baseweb="select"] > div:hover,
    div[data-baseweb="input"] > div:hover {
        border-color: var(--ytbot-input-border-hover) !important;
    }

    input::placeholder,
    textarea::placeholder {
        color: var(--ytbot-placeholder) !important;
    }

    section[data-testid="stFileUploaderDropzone"] {
        background: var(--ytbot-dropzone-bg) !important;
        border: 1.5px dashed var(--ytbot-dropzone-border) !important;
        border-radius: 12px !important;
        padding: 0.9rem 1rem !important;
        transition: border-color 160ms ease, background 160ms ease !important;
    }

    section[data-testid="stFileUploaderDropzone"]:hover {
        border-color: var(--ytbot-accent-border) !important;
        background: var(--ytbot-dropzone-hover-bg) !important;
    }

    /* Hide native Streamlit skeleton flashes and header anchors */
    [data-testid="stSkeleton"],
    [data-testid="stSkeletonElement"],
    .stSkeleton,
    [data-testid="stHeaderActionElements"],
    .stMarkdown a.anchor-link,
    a.header-anchor {
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
        pointer-events: none !important;
    }

    /* Anti-stale stability for in-page reruns */
    [data-stale="true"],
    [data-testid="stElementContainer"][data-stale="true"],
    [data-testid="stVerticalBlockBorderWrapper"][data-stale="true"] {
        opacity: 1 !important;
        transition: none !important;
        filter: none !important;
    }

    /* Cross-page streaming clean sweep: hide remnants of previous view only below top nav */
    html.ytbot-nav-streaming .st-key-ytbot_page_body [data-stale="true"] {
        display: none !important;
    }

    /* Zero-height Components v2 bridges */
    div[data-testid="stElementContainer"]:has(.ytbot-nav-bridge),
    div[data-testid="stElementContainer"]:has(.ytbot-floating-top-bridge),
    div[data-testid="stElementContainer"]:has(.ytbot-theme-sync-bridge) {
        display: none !important;
        margin: 0 !important;
        padding: 0 !important;
        height: 0 !important;
    }

    /* Floating Back-to-Top button */
    #ytbot-scroll-top-btn {
        position: fixed;
        right: calc(20px + env(safe-area-inset-right, 0px));
        bottom: calc(64px + env(safe-area-inset-bottom, 0px));
        z-index: 95;
        width: 44px;
        height: 44px;
        border-radius: 999px;
        border: 1px solid var(--ytbot-fab-border);
        background: var(--ytbot-fab-bg);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        color: var(--ytbot-fab-text);
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        box-shadow: var(--ytbot-fab-shadow);
        opacity: 0;
        transform: translateY(12px) scale(0.94);
        pointer-events: none;
        transition:
            opacity 200ms var(--ytbot-ease),
            transform 200ms var(--ytbot-ease),
            background 160ms ease,
            border-color 160ms ease,
            box-shadow 160ms ease;
    }

    #ytbot-scroll-top-btn.is-visible {
        opacity: 1;
        transform: translateY(0) scale(1);
        pointer-events: auto;
    }

    #ytbot-scroll-top-btn:hover {
        background: linear-gradient(135deg, var(--ytbot-accent) 0%, var(--ytbot-accent-hover) 100%);
        border-color: var(--ytbot-primary-border);
        color: #FFFFFF;
        box-shadow: var(--ytbot-primary-shadow-hover);
        transform: translateY(-2px) scale(1.03);
    }

    #ytbot-scroll-top-btn:focus-visible {
        outline: 2px solid var(--ytbot-accent);
        outline-offset: 2px;
    }

    /* Instant text-first page transition shell & accessible semantic skeletons */
    .ytbot-sk-status {
        position: absolute;
        width: 1px;
        height: 1px;
        padding: 0;
        margin: -1px;
        overflow: hidden;
        clip-path: inset(50%);
        white-space: nowrap;
        border: 0;
    }

    #ytbot-nav-transition-shell {
        position: fixed;
        bottom: 0;
        z-index: 45;
        background: var(--ytbot-bg);
        overflow-y: auto;
        pointer-events: auto;
    }

    #ytbot-nav-transition-shell[hidden] {
        display: none !important;
    }

    .ytbot-nav-shell-inner {
        max-width: 1120px;
        margin: 0 auto;
        padding: 0.75rem 1.5rem 2.5rem 1.5rem;
        box-sizing: border-box;
    }

    .ytbot-nav-shell-heading {
        font-size: 1.25rem;
        font-weight: 700;
        letter-spacing: -0.02em;
        line-height: 1.25;
        color: var(--ytbot-text);
        margin: 0 0 0.25rem 0;
    }

    .ytbot-nav-shell-subtitle {
        font-size: var(--ytbot-text-sm);
        line-height: 1.4;
        color: var(--ytbot-muted);
        margin: 0 0 0.85rem 0;
    }

    .ytbot-sk-wrap[aria-busy="true"] {
        --ytbot-sk-tone: var(--ytbot-sk-base);
        --ytbot-sk-tone: color-mix(in oklab, var(--ytbot-sk-base) 84%, var(--ytbot-sk-hi-mix));
        --ytbot-sk-hi: var(--ytbot-sk-hi-mix);
        --ytbot-sk-hi: color-mix(in oklab, var(--ytbot-sk-base) 66%, var(--ytbot-sk-hi-mix));
        display: flex;
        flex-direction: column;
        gap: 0.75rem;
        margin: 0.25rem 0 0.5rem 0;
    }

    .ytbot-sk-panel {
        display: flex;
        flex-direction: column;
        gap: 0.6rem;
        padding: 0.95rem 1.05rem;
        border-radius: var(--ytbot-radius);
        background: var(--ytbot-surface);
        border: 1px solid var(--ytbot-border);
    }

    .ytbot-sk-row {
        display: flex;
        align-items: center;
        gap: 0.85rem;
        padding: 0.65rem 0.85rem;
        border-radius: 12px;
        background: var(--ytbot-surface);
        border: 1px solid var(--ytbot-border);
    }

    .ytbot-sk-col {
        flex: 1 1 auto;
        display: flex;
        flex-direction: column;
        gap: 0.45rem;
        min-width: 0;
    }

    .ytbot-sk-btn-row {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.6rem;
    }

    .ytbot-sk-btn-row--2 {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .ytbot-sk-btn,
    .ytbot-sk-thumb,
    .ytbot-sk-line,
    .ytbot-sk-table-head {
        background-color: var(--ytbot-sk-tone);
        border-radius: 8px;
    }

    .ytbot-sk-btn { height: 40px; width: 100%; }
    .ytbot-sk-thumb { width: 96px; height: 60px; flex-shrink: 0; border-radius: 10px; }
    .ytbot-sk-thumb--sm { width: 72px; height: 52px; }
    .ytbot-sk-table-head { height: 34px; width: 100%; }
    .ytbot-sk-line { height: 14px; width: 100%; border-radius: 6px; }
    .ytbot-sk-line--mid { width: 72%; }
    .ytbot-sk-line--short { width: 42%; }

    .st-key-ytbot_nav_tabs button.ytbot-nav-pending-active {
        background: var(--ytbot-seg-active-bg) !important;
        border-color: var(--ytbot-accent-border) !important;
        color: var(--ytbot-seg-active-text) !important;
    }

    .st-key-ytbot_nav_tabs button.ytbot-nav-pending-prev {
        opacity: 0.68 !important;
        background: transparent !important;
    }

    /* Defer off-screen rendering for long card/expander lists */
    div[data-testid="stVerticalBlockBorderWrapper"]:nth-of-type(n + 5) {
        content-visibility: auto;
        contain-intrinsic-size: auto none auto 116px;
    }

    div[data-testid="stExpander"]:nth-of-type(n + 6) {
        content-visibility: auto;
        contain-intrinsic-size: auto none auto 54px;
    }

    /* Login gate anti-flash */
    @keyframes ytbotLoginReveal {
        0%, 82% { opacity: 0; visibility: hidden; pointer-events: none; }
        100% { opacity: 1; visibility: visible; pointer-events: auto; }
    }

    .st-key-ytbot_auth_login_gate {
        animation: ytbotLoginReveal 0.65s ease-out forwards;
    }

    .st-key-ytbot_auth_login_gate[data-stale="true"],
    [data-stale="true"] .st-key-ytbot_auth_login_gate {
        display: none !important;
        opacity: 0 !important;
        visibility: hidden !important;
    }

    @keyframes ytbotSkShimmer {
        from { background-position: 180% 0; }
        to { background-position: -80% 0; }
    }

    @keyframes ytbotShellReveal {
        from { opacity: 0.85; }
        to { opacity: 1; }
    }

    @media (prefers-reduced-motion: no-preference) {
        #ytbot-nav-transition-shell:not([hidden]) {
            animation: ytbotShellReveal 120ms ease-out;
        }
        .ytbot-sk-wrap[aria-busy="true"] :is(.ytbot-sk-btn, .ytbot-sk-thumb, .ytbot-sk-line, .ytbot-sk-table-head) {
            background-image: linear-gradient(110deg, transparent 20%, var(--ytbot-sk-hi) 50%, transparent 80%);
            background-size: 200% 100%;
            background-attachment: fixed;
            animation: ytbotSkShimmer 1.6s linear infinite;
        }
        html.ytbot-nav-streaming .st-key-ytbot_page_body {
            animation: ytbotShellReveal 140ms ease-out;
        }
    }

    @media (forced-colors: active) {
        .ytbot-sk-wrap[aria-busy="true"] {
            --ytbot-sk-tone: GrayText;
            --ytbot-sk-hi: GrayText;
        }
        .ytbot-sk-wrap[aria-busy="true"] :is(.ytbot-sk-btn, .ytbot-sk-thumb, .ytbot-sk-line, .ytbot-sk-table-head) {
            forced-color-adjust: none;
        }
    }

    [data-testid="stHeadingWithActionElements"] h3,
    div[data-testid="stSubheader"] h3,
    .stMarkdown h3 {
        font-size: var(--ytbot-text-heading) !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em !important;
        line-height: 1.25 !important;
        margin-bottom: 0.15rem !important;
        color: var(--ytbot-text);
    }

    p, li, div[data-testid="stMarkdownContainer"] {
        font-size: var(--ytbot-text-body);
    }

    div[data-testid="stMarkdownContainer"] a {
        color: var(--ytbot-link);
    }

    div[data-testid="stMarkdownContainer"] a:hover {
        color: var(--ytbot-link-hover);
    }

    div[data-testid="stCaptionContainer"],
    .stCaption {
        font-size: var(--ytbot-text-sm) !important;
        color: var(--ytbot-muted) !important;
    }

    div[data-testid="stMetric"] {
        background: var(--ytbot-surface-elevated);
        border: 1px solid var(--ytbot-border);
        border-radius: 12px;
        padding: 10px 14px;
        font-variant-numeric: tabular-nums;
    }

    /* Brand header */
    .ytbot-brand {
        font-size: 1.18rem;
        font-weight: 700;
        letter-spacing: -0.025em;
        color: var(--ytbot-text);
        display: flex;
        align-items: center;
        gap: 0.52rem;
        flex-wrap: wrap;
        line-height: 1.15;
    }

    .ytbot-brand-mark {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 28px;
        height: 22px;
        border-radius: 7px;
        background: linear-gradient(135deg, var(--ytbot-accent) 0%, var(--ytbot-accent-hover) 100%);
        color: #FFFFFF;
        font-size: 0.72rem;
        line-height: 1;
        box-shadow: 0 4px 12px var(--ytbot-accent-glow);
    }

    .ytbot-ver {
        font-size: 0.74rem;
        font-weight: 600;
        font-variant-numeric: tabular-nums;
        padding: 2px 8px;
        border-radius: 999px;
        background: var(--ytbot-ver-bg);
        border: 1px solid var(--ytbot-ver-border);
        color: var(--ytbot-ver-text);
    }

    /* Schedule pill in Queue controls */
    .ytbot-schedule-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        flex-wrap: wrap;
        width: fit-content;
        max-width: 100%;
        padding: 5px 11px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        font-variant-numeric: tabular-nums;
        color: var(--ytbot-pill-text);
        background: var(--ytbot-pill-bg);
        border: 1px solid var(--ytbot-pill-border);
        margin: 0.2rem 0 0.7rem 0;
    }

    .ytbot-schedule-pill--done {
        border-color: var(--ytbot-pill-done-border);
        color: var(--ytbot-pill-done-text);
        background: var(--ytbot-pill-done-bg);
    }

    .ytbot-schedule-pill--paused {
        color: var(--ytbot-muted);
    }

    .ytbot-queue-hint {
        font-size: 0.78rem;
        color: var(--ytbot-muted);
        margin: -0.15rem 0 0.55rem 0;
    }

    .ytbot-cross-badge {
        display: inline-block;
        padding: 4px 10px;
        border-radius: 8px;
        font-size: var(--ytbot-text-sm);
        font-weight: 600;
        background: var(--ytbot-cross-bg);
        border: 1px solid var(--ytbot-cross-border);
        color: var(--ytbot-cross-text);
        margin: 0.25rem 0 0.5rem 0;
    }

    /* History thumbnails & rows */
    .ytbot-hist-thumb-link {
        display: block;
        width: 84px;
        height: 56px;
        border-radius: 10px;
        overflow: hidden;
        position: relative;
        text-decoration: none !important;
        border: 1px solid var(--ytbot-thumb-border);
        background: var(--ytbot-thumb-bg);
        transition: transform 160ms var(--ytbot-ease), border-color 160ms var(--ytbot-ease);
    }

    .ytbot-hist-thumb-link:hover {
        transform: scale(1.04);
        border-color: var(--ytbot-accent);
    }

    .ytbot-hist-thumb-link:focus-visible {
        outline: 2px solid var(--ytbot-accent);
        outline-offset: 2px;
    }

    .ytbot-hist-thumb-wrap {
        width: 84px;
        height: 56px;
        position: relative;
        border-radius: 10px;
        overflow: hidden;
    }

    .ytbot-hist-thumb {
        width: 100%;
        height: 100%;
        object-fit: cover;
        object-position: center;
        display: block;
    }

    .ytbot-hist-thumb-empty {
        width: 84px;
        height: 56px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.15rem;
        background: var(--ytbot-thumb-empty-bg);
        border: 1px solid var(--ytbot-border);
    }

    .ytbot-hist-play-badge {
        position: absolute;
        inset: 0;
        display: flex;
        align-items: center;
        justify-content: center;
        background: rgba(10, 13, 20, 0.44);
        color: #FFFFFF;
        font-size: 0.92rem;
        opacity: 0;
        transition: opacity 160ms var(--ytbot-ease);
        pointer-events: none;
    }

    .ytbot-hist-thumb-link:hover .ytbot-hist-play-badge,
    .ytbot-hist-thumb-link:focus-visible .ytbot-hist-play-badge {
        opacity: 1;
    }

    .ytbot-hist-title {
        font-weight: 600;
        font-size: var(--ytbot-text-body);
        line-height: 1.28;
        margin-bottom: 3px;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
        color: var(--ytbot-text);
    }

    .ytbot-hist-title-link {
        color: var(--ytbot-text) !important;
        text-decoration: none !important;
        transition: color 140ms var(--ytbot-ease);
    }

    .ytbot-hist-title-link:hover {
        color: var(--ytbot-title-hover) !important;
        text-decoration: underline !important;
    }

    .ytbot-hist-meta {
        font-size: var(--ytbot-text-sm);
        color: var(--ytbot-muted);
        line-height: 1.3;
        font-variant-numeric: tabular-nums;
    }

    .ytbot-hist-views {
        display: flex;
        justify-content: flex-end;
        align-items: center;
        gap: 0.35rem;
        font-size: var(--ytbot-text-sm);
        font-weight: 600;
        font-variant-numeric: tabular-nums;
        color: var(--ytbot-text-secondary);
        white-space: nowrap;
    }

    .ytbot-hist-views--muted {
        color: var(--ytbot-muted);
        font-weight: 500;
    }

    .ytbot-views-skeleton {
        margin-left: auto;
        width: 84px;
        height: 16px;
        border-radius: 6px;
        background: linear-gradient(
            90deg,
            var(--ytbot-views-sk-1) 25%,
            var(--ytbot-views-sk-2) 50%,
            var(--ytbot-views-sk-1) 75%
        );
        background-size: 200% 100%;
        animation: ytbot-shimmer 1.2s ease-in-out infinite;
    }

    @keyframes ytbot-shimmer {
        0% { background-position: 200% 0; }
        100% { background-position: -200% 0; }
    }

    .ytbot-hist-divider {
        border: none;
        border-top: 1px solid var(--ytbot-divider);
        margin: 8px 0;
    }

    /* Busy overlay */
    #ytbot-busy-overlay {
        position: fixed;
        inset: 0;
        z-index: 999999;
        background: var(--ytbot-overlay-bg);
        backdrop-filter: blur(4px);
        display: flex;
        align-items: center;
        justify-content: center;
        pointer-events: all;
        opacity: 1;
        transition: opacity 150ms var(--ytbot-ease);
    }

    #ytbot-busy-overlay.ytbot-busy-hiding {
        opacity: 0;
        pointer-events: none;
    }

    .ytbot-busy-card {
        display: inline-flex;
        align-items: center;
        gap: 0.75rem;
        padding: 0.85rem 1.25rem;
        border-radius: 12px;
        background: var(--ytbot-overlay-card-bg);
        border: 1px solid var(--ytbot-border-strong);
        box-shadow: var(--ytbot-overlay-card-shadow);
    }

    .ytbot-busy-spinner {
        width: 20px;
        height: 20px;
        border-radius: 50%;
        border: 2.5px solid var(--ytbot-spinner-track);
        border-top-color: var(--ytbot-accent);
        animation: ytbot-spin 0.75s linear infinite;
    }

    .ytbot-busy-text {
        font-size: var(--ytbot-text-body);
        font-weight: 600;
        color: var(--ytbot-text);
    }

    @keyframes ytbot-spin {
        to { transform: rotate(360deg); }
    }

    /* Upload hints & timer helpers */
    .ytbot-upload-hint {
        font-size: 0.78rem;
        color: var(--ytbot-muted);
        margin: 0.3rem 0 0.15rem 0;
        line-height: 1.35;
    }

    .ytbot-upload-hint a {
        color: var(--ytbot-link);
        font-weight: 600;
        text-decoration: underline;
    }

    .ytbot-upload-hint a:hover {
        color: var(--ytbot-link-hover);
    }

    .ytbot-upload-timer {
        color: var(--ytbot-timer-warn);
        font-weight: 600;
        font-variant-numeric: tabular-nums;
    }

    .ytbot-upload-timer--due {
        color: var(--ytbot-timer-due);
    }

    .ytbot-upload-danger {
        font-size: 0.76rem;
        font-weight: 500;
        color: var(--ytbot-danger-text);
        margin: 0.1rem 0 0.15rem 0;
        line-height: 1.35;
    }

    body.ytbot-upload-locking button,
    body.ytbot-upload-locking a[data-testid^="stBaseButton"],
    body.ytbot-upload-locking div[data-testid="stSegmentedControl"],
    body.ytbot-upload-locking div[data-testid="stSelectbox"],
    body.ytbot-upload-locking div[data-testid="stFileUploader"],
    body.ytbot-upload-locking section[data-testid="stFileUploaderDropzone"] {
        pointer-events: none !important;
        opacity: 0.45 !important;
        cursor: not-allowed !important;
    }

    #ytbot-batch-limit-alert {
        position: fixed;
        top: 1rem;
        left: 50%;
        transform: translateX(-50%);
        z-index: 1000000;
        max-width: min(560px, calc(100vw - 2rem));
        display: flex;
        align-items: center;
        gap: 0.75rem;
        padding: 0.85rem 1rem;
        border-radius: 10px;
        background: var(--ytbot-alert-bg);
        border: 1px solid var(--ytbot-alert-border);
        color: var(--ytbot-alert-text);
        font-size: var(--ytbot-text-body);
        font-weight: 600;
        box-shadow: var(--ytbot-alert-shadow);
    }

    .ytbot-batch-alert-close {
        background: transparent;
        border: none;
        color: var(--ytbot-alert-close);
        font-size: 1rem;
        font-weight: 700;
        cursor: pointer;
        padding: 0 0.25rem;
        line-height: 1;
    }

    .ytbot-meta-nowrap {
        white-space: nowrap;
    }

    @media (max-width: 768px) {
        .block-container,
        [data-testid="stMainBlockContainer"] {
            padding-top: calc(3.35rem + env(safe-area-inset-top, 0px)) !important;
            padding-bottom: 4.5rem !important;
            padding-left: 0.7rem !important;
            padding-right: 0.7rem !important;
        }
        .st-key-ytbot_top_shell [data-testid="stVerticalBlock"] {
            gap: 0.5rem !important;
        }
        .st-key-ytbot_header_bar [data-testid="stHorizontalBlock"] {
            display: grid !important;
            grid-template-columns: minmax(0, 1fr) auto !important;
            gap: 0.45rem 0.5rem !important;
            align-items: center !important;
        }
        .st-key-ytbot_header_bar [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
            width: auto !important;
            min-width: 0 !important;
            flex: none !important;
        }
        .st-key-ytbot_header_bar [data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:nth-child(1) {
            grid-column: 1 !important;
            grid-row: 1 !important;
        }
        .st-key-ytbot_header_bar [data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:nth-child(2) {
            grid-column: 1 / -1 !important;
            grid-row: 2 !important;
        }
        .st-key-ytbot_header_bar [data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:nth-child(3) {
            grid-column: 2 !important;
            grid-row: 1 !important;
        }
        .st-key-ytbot_header_bar [data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:nth-child(1),
        .st-key-ytbot_header_bar [data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:nth-child(3) {
            align-self: center !important;
            display: flex !important;
            align-items: center !important;
        }
        .st-key-ytbot_header_bar [data-testid="stVerticalBlock"] {
            justify-content: center !important;
            gap: 0 !important;
        }
        .st-key-ytbot_header_bar [data-testid="stElementContainer"],
        .st-key-ytbot_header_bar [data-testid="stMarkdownContainer"] {
            margin: 0 !important;
            padding: 0 !important;
        }
        .ytbot-nav-shell-inner {
            padding: 0.6rem 0.7rem 2.5rem 0.7rem;
        }
        .ytbot-brand {
            font-size: 0.96rem;
            gap: 0.36rem;
            flex-wrap: nowrap;
            white-space: nowrap;
        }
        .ytbot-brand-mark {
            width: 24px;
            height: 19px;
            font-size: 0.65rem;
        }
        .ytbot-ver {
            font-size: 0.68rem;
            padding: 1px 6px;
        }
        .st-key-ytbot_top_logout_btn button,
        .st-key-q_clear_all_btn button {
            min-height: 34px !important;
            padding: 0.2rem 0.6rem !important;
            font-size: 0.78rem !important;
            white-space: nowrap !important;
        }
        .st-key-ytbot_top_logout_btn button p,
        .st-key-q_clear_all_btn button p {
            font-size: 0.78rem !important;
            line-height: 1.2 !important;
            margin: 0 !important;
        }
        .ytbot-queue-hint {
            font-size: 0.72rem;
            margin: -0.15rem 0 0.35rem 0;
        }
        .ytbot-hist-thumb-link,
        .ytbot-hist-thumb-wrap,
        .ytbot-hist-thumb-empty {
            width: 68px;
            height: 46px;
        }
        .ytbot-hist-views {
            justify-content: flex-start;
        }
        .ytbot-sk-btn-row {
            grid-template-columns: 1fr;
        }
        .ytbot-sk-thumb {
            width: 68px;
            height: 48px;
        }
        .st-key-ytbot_nav_tabs {
            overflow-x: auto !important;
            scrollbar-width: none !important;
        }
        .st-key-ytbot_nav_tabs::-webkit-scrollbar {
            display: none;
        }
        .st-key-ytbot_nav_tabs [data-testid="stButtonGroup"],
        .st-key-ytbot_nav_tabs [role="radiogroup"],
        .st-key-ytbot_nav_tabs [data-baseweb="button-group"] {
            display: flex !important;
            flex-wrap: nowrap !important;
            overflow-x: auto !important;
            scrollbar-width: none !important;
            width: 100% !important;
            gap: 2px !important;
        }
        .st-key-ytbot_nav_tabs [role="radiogroup"]::-webkit-scrollbar {
            display: none;
        }
        .st-key-ytbot_nav_tabs button {
            flex: 1 1 0 !important;
            min-width: fit-content !important;
            white-space: nowrap !important;
            font-size: 0.71rem !important;
            padding: 0.28rem 0.34rem !important;
            min-height: 36px !important;
        }
        .st-key-ytbot_nav_tabs button p,
        .st-key-ytbot_nav_tabs button [data-testid="stMarkdownContainer"] {
            font-size: 0.71rem !important;
            line-height: 1.2 !important;
            margin: 0 !important;
        }
        .st-key-ytbot_nav_tabs button [data-testid="stIconEmoji"] {
            font-size: 0.76rem !important;
        }
        button,
        a[data-testid="stBaseButton-primary"],
        a[data-testid="stBaseButton-secondary"] {
            min-height: 38px;
        }
        button[kind="primary"],
        a[data-testid="stBaseButton-primary"] {
            min-height: 42px;
        }
        #ytbot-scroll-top-btn {
            right: calc(16px + env(safe-area-inset-right, 0px));
            bottom: calc(58px + env(safe-area-inset-bottom, 0px));
        }
    }

    @media (prefers-reduced-motion: reduce) {
        *,
        *::before,
        *::after {
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.01ms !important;
        }
    }
</style>
"""


def inject_global_styles() -> None:
    st.markdown(_APP_CSS, unsafe_allow_html=True)
