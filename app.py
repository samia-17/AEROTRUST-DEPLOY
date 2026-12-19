from __future__ import annotations

import base64
import json
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
REPORT_DIR = ROOT / "reports" / "sensor_fault_experiment"
ASSET_DIR = ROOT / "assets"

st.set_page_config(
    page_title="AEROTRUST | Flight Intelligence",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400;500;600;700&family=DM+Sans:wght@400;500;600;700&family=Sora:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&family=Cinzel:wght@500;600;700&family=Cairo:wght@400;500;600;700;800&family=Readex+Pro:wght@400;500;600;700&family=Outfit:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

:root {
    --bg: #0c0b10;
    --panel: #14121a;
    --panel2: #191620;
    --line: rgba(201,147,169,.18);
    --silver: #f3edf2;
    --muted: #a69ba9;
    --rose: #c993a9;
    --rose2: #e0afc2;
    --green: #a99bc9;
}


html, body, [class*="css"] {
}

.stApp {
    color: var(--silver) !important;
    background:
        radial-gradient(ellipse at 78% 2%, rgba(215,125,166,.15), transparent 30%),
        radial-gradient(ellipse at 8% 55%, rgba(166,133,230,.09), transparent 34%),
        var(--bg) !important;
    box-shadow:
        inset 0 0 0 1px rgba(220,227,233,.16),
        inset 0 0 0 7px rgba(220,227,233,.012) !important;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: transparent !important;
}

.block-container {
    max-width: 1580px !important;
    padding: 2rem 3rem 4rem !important;
}

h1, h2, h3, h4 {
    color: #edf1f4 !important;
letter-spacing: -.035em !important;
}

h1 {
    font-size: clamp(2.1rem, 3.5vw, 3.2rem) !important;
    font-weight: 600 !important;
    line-height: 1.12 !important;
}

h2 { font-size: 1.55rem !important; font-weight: 600 !important; }
h3 { font-size: 1.05rem !important; font-weight: 600 !important; }

p, li, label, input, textarea {
line-height: 1.7 !important;
}

[data-testid="stCaptionContainer"] p {
    color: var(--muted) !important;
    font-size: .78rem !important;
}

/* Main canvas */
[data-testid="stMainBlockContainer"] {
    padding-top: 1.25rem !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10151b 0%, #0b0e13 100%) !important;
    border-right: 1px solid rgba(215,125,166,.32) !important;
}

section[data-testid="stSidebar"] > div {
    padding: 1.8rem 1.1rem 1.3rem !important;
}

section[data-testid="stSidebar"] .at-brand {
    padding: .35rem .25rem 1.3rem;
}

section[data-testid="stSidebar"] .at-brand-mark {
    width: 48px;
    height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 15px;
    border: 1px solid rgba(242,184,210,.78);
    border-radius: 13px;
    color: #ffe3ef;
    background: linear-gradient(145deg,#493044,#191621);
    box-shadow: 0 8px 28px rgba(0,0,0,.3), inset 0 1px rgba(255,255,255,.1);
font-size: 1.65rem;
}

section[data-testid="stSidebar"] .at-brand-name {
    color: #f1f3f5;
    font-size: 1.65rem;
    font-weight: 600;
    letter-spacing: .1em;
}

section[data-testid="stSidebar"] .at-brand-sub {
    margin-top: 7px;
    color: #85909b;
font-size: .56rem;
    letter-spacing: .15em;
}

section[data-testid="stSidebar"] .at-prototype {
    display: flex;
    align-items: center;
    gap: 9px;
    margin: .35rem 0 2rem;
    padding: 11px 3px;
    border-top: 1px solid var(--line);
    border-bottom: 1px solid var(--line);
    color: #e6a8c5;
font-size: .61rem;
    letter-spacing: .13em;
}

section[data-testid="stSidebar"] .at-live-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #b69af5;
    box-shadow: 0 0 12px rgba(182,154,245,.9);
}

section[data-testid="stSidebar"] .at-nav-label {
    margin: 0 0 13px 3px;
    color: #76818d;
font-size: .62rem;
    letter-spacing: .17em;
}

section[data-testid="stSidebar"] .at-nav-label span {
    color: var(--rose);
}

section[data-testid="stSidebar"] div.stButton {
    margin: 4px 0;
}

section[data-testid="stSidebar"] div.stButton > button {
    min-height: 48px;
    justify-content: flex-start;
    text-align: left;
    padding: .65rem .8rem;
    border-radius: 7px;
    font-size: .83rem;
    font-weight: 600;
    transition: all .2s ease;
}

section[data-testid="stSidebar"] div.stButton > button[kind="secondary"] {
    color: #9ca6b0 !important;
    background: transparent !important;
    border: 1px solid transparent !important;
    box-shadow: none !important;
}

section[data-testid="stSidebar"] div.stButton > button[kind="secondary"]:hover {
    color: #ffe5f0 !important;
    background: rgba(215,125,166,.12) !important;
    border-color: rgba(215,125,166,.28) !important;
}

section[data-testid="stSidebar"] div.stButton > button[kind="primary"] {
    color: #ffe5f0 !important;
    background: linear-gradient(100deg,rgba(215,125,166,.24),rgba(166,133,230,.07)) !important;
    border: 1px solid rgba(242,184,210,.48) !important;
    box-shadow: inset 2px 0 0 var(--rose2) !important;
}

section[data-testid="stSidebar"] .at-sidebar-footer {
    display: flex;
    flex-direction: column;
    gap: 7px;
    margin-top: 2.4rem;
    padding: 1.1rem .2rem 0;
    border-top: 1px solid var(--line);
    color: #78828c;
font-size: .57rem;
    letter-spacing: .1em;
}

/* Command header */
.hero {
    position: relative !important;
    overflow: hidden !important;
    padding: 43px 46px !important;
    margin-bottom: 29px !important;
    border: 1px solid rgba(200,210,220,.16) !important;
    border-left: 3px solid var(--rose) !important;
    border-radius: 11px !important;
    background:
        linear-gradient(110deg,rgba(17,22,29,.98),rgba(21,24,31,.92) 65%,rgba(50,35,45,.65)),
        #11151b !important;
    box-shadow: 0 20px 65px rgba(0,0,0,.25), inset 0 1px rgba(255,255,255,.035) !important;
}

.hero:after {
    content: "A / T";
    position: absolute;
    right: 4%;
    top: 50%;
    transform: translateY(-50%);
    color: rgba(220,227,233,.035);
font-size: clamp(5rem,13vw,11rem);
    font-weight: 600;
    letter-spacing: -.1em;
    pointer-events: none;
}

.hero-title {
    position: relative;
    z-index: 1;
    color: #f0f3f5 !important;
font-size: clamp(2.15rem,3.7vw,3.25rem) !important;
    font-weight: 600 !important;
    line-height: 1.12 !important;
    letter-spacing: -.055em !important;
}

.hero-copy {
    position: relative;
    z-index: 1;
    max-width: 820px !important;
    margin-top: 14px !important;
    color: #a3adb7 !important;
    font-size: .86rem !important;
    line-height: 1.8 !important;
}

.eyebrow {
    position: relative;
    z-index: 1;
    margin-bottom: 17px !important;
    color: var(--rose2) !important;
font-size: .64rem !important;
    font-weight: 500 !important;
    letter-spacing: .19em !important;
}

/* Instrument metric panels */
.metric {
    position: relative !important;
    min-height: 139px !important;
    padding: 23px 22px !important;
    overflow: hidden !important;
    background: linear-gradient(145deg,#171d25,#11161d) !important;
    border: 1px solid rgba(190,201,214,.13) !important;
    border-radius: 9px !important;
    box-shadow: 0 12px 32px rgba(0,0,0,.18), inset 0 1px rgba(255,255,255,.025) !important;
    transition: border-color .2s ease, transform .2s ease !important;
}

.metric:before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 48px;
    height: 2px;
    background: linear-gradient(90deg,var(--rose2),transparent);
}

.metric:hover {
    border-color: rgba(189,141,159,.42) !important;
    transform: translateY(-3px) !important;
}

.metric-label {
    color: #9ba7b2 !important;
font-size: .64rem !important;
    font-weight: 500 !important;
    letter-spacing: .1em !important;
}

.metric-value {
    margin-top: 14px !important;
    color: #edf1f4 !important;
font-size: clamp(1.8rem,2.4vw,2.5rem) !important;
    font-weight: 600 !important;
    letter-spacing: -.06em !important;
    line-height: 1.1 !important;
}

.metric-note {
    margin-top: 9px !important;
    color: #818d98 !important;
font-size: .62rem !important;
}

/* Pipeline */
.at-stage {
    position: relative;
    height: 100%;
    min-height: 164px;
    padding: 23px;
    overflow: hidden;
    background: linear-gradient(145deg,#171d25,#11161d);
    border: 1px solid rgba(190,201,214,.13);
    border-radius: 9px;
    box-shadow: 0 10px 28px rgba(0,0,0,.13);
}

.at-stage-number {
    color: var(--rose2);
font-size: .67rem;
    letter-spacing: .15em;
}

.at-stage h3 {
    margin: 19px 0 9px;
    color: #e8edf1;
    font-size: .94rem;
    font-weight: 600;
}

.at-stage p {
    color: #929da8;
    font-size: .77rem;
    line-height: 1.75;
}

.at-stage:after {
    display: block !important;
    content: "";
    position: absolute;
    right: 0;
    bottom: 0;
    width: 55px;
    height: 2px;
    background: linear-gradient(90deg,transparent,var(--rose));
    opacity: .65;
}

/* Section headings */
.section-kicker {
    margin: 1.4rem 0 .55rem !important;
    color: #e1e7ec !important;
font-size: .76rem !important;
    font-weight: 500 !important;
    letter-spacing: .1em !important;
}

/* Charts and data */
[data-testid="stDataFrame"],
[data-testid="stPlotlyChart"],
[data-testid="stTable"],
[data-testid="stVegaLiteChart"] {
    border: 1px solid rgba(190,201,214,.13) !important;
    border-radius: 9px !important;
    overflow: hidden !important;
    background: rgba(17,22,29,.65) !important;
}

[data-testid="stExpander"] {
    background: #121820 !important;
    border: 1px solid rgba(190,201,214,.13) !important;
    border-radius: 8px !important;
}

[data-testid="stAlert"] {
    border-radius: 8px !important;
    border: 1px solid rgba(190,201,214,.12) !important;
}

div.stButton > button,
div.stDownloadButton > button,
div[data-testid="stFormSubmitButton"] > button {
    border-radius: 7px !important;
font-weight: 600 !important;
    transition: all .18s ease !important;
}

div.stButton > button:hover,
div.stDownloadButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    border-color: rgba(224,185,200,.55) !important;
    transform: translateY(-1px);
}

input, textarea, [data-baseweb="select"] > div {
    border-radius: 7px !important;
}

hr {
    border-color: var(--line) !important;
}

@media (max-width: 900px) {
    .block-container { padding: 1.2rem 1rem 3rem !important; }
    .hero { padding: 26px !important; }
    .metric { padding: 17px !important; }
    .hero:after { font-size: 5rem; }
}

/* AEROTRUST SIDEBAR REFINEMENT */
section[data-testid="stSidebar"] {
    min-width: 265px !important;
    max-width: 265px !important;
}

section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    display: flex !important;
    flex-direction: column !important;
    align-items: stretch !important;
    gap: 9px !important;
}

section[data-testid="stSidebar"] [data-testid="stButton"] {
    display: block !important;
    width: 100% !important;
    flex: 0 0 auto !important;
    margin: 0 !important;
}

section[data-testid="stSidebar"] [data-testid="stButton"] > button {
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    justify-content: flex-start !important;
    width: 100% !important;
    min-height: 49px !important;
    padding: 0 15px !important;
    gap: 12px !important;
    white-space: nowrap !important;
    text-align: left !important;
    border-radius: 9px !important;
font-size: 0.82rem !important;
    font-weight: 600 !important;
    letter-spacing: .01em !important;
}

section[data-testid="stSidebar"] [data-testid="stButton"] button p {
    margin: 0 !important;
    line-height: 1.3 !important;
}

section[data-testid="stSidebar"] [data-testid="stButton"] button svg {
    flex: 0 0 19px !important;
    width: 19px !important;
    height: 19px !important;
}

section[data-testid="stSidebar"] .at-brand {
    margin-bottom: 12px !important;
    padding-bottom: 22px !important;
    border-bottom: 1px solid rgba(220,227,233,.12) !important;
}

section[data-testid="stSidebar"] .at-brand-name {
font-size: 1.38rem !important;
    font-weight: 600 !important;
    letter-spacing: .13em !important;
}

section[data-testid="stSidebar"] .at-brand-sub {
    font-size: .58rem !important;
    letter-spacing: .12em !important;
    line-height: 1.7 !important;
}

section[data-testid="stSidebar"] .at-nav-label {
    margin-top: 12px !important;
    margin-bottom: 10px !important;
    font-size: .65rem !important;
}

section[data-testid="stSidebar"] .at-sidebar-footer {
    margin-top: 30px !important;
    line-height: 1.9 !important;
}


/* AEROTRUST SIDEBAR ALIGNMENT FINAL */

section[data-testid="stSidebar"] {
    min-width: 270px !important;
    max-width: 270px !important;
}

section[data-testid="stSidebar"] > div {
    width: 100% !important;
}

section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
    padding: 1.5rem 1rem !important;
    width: 100% !important;
}

section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    display: flex !important;
    flex-direction: column !important;
    align-items: stretch !important;
    justify-content: flex-start !important;
    width: 100% !important;
    gap: 0 !important;
}

section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] > [data-testid="stElementContainer"] {
    width: 100% !important;
    flex: 0 0 auto !important;
    margin-left: 0 !important;
    margin-right: 0 !important;
}

section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
    width: 100% !important;
    text-align: left !important;
}

section[data-testid="stSidebar"] [data-testid="stButton"] {
    width: 100% !important;
    margin: 4px 0 !important;
}

section[data-testid="stSidebar"] [data-testid="stButton"] > button {
    width: 100% !important;
    justify-content: flex-start !important;
    text-align: left !important;
    padding-left: 14px !important;
    padding-right: 12px !important;
}

section[data-testid="stSidebar"] .at-brand,
section[data-testid="stSidebar"] .at-prototype,
section[data-testid="stSidebar"] .at-nav-label,
section[data-testid="stSidebar"] .at-sidebar-footer {
    width: 100% !important;
    box-sizing: border-box !important;
    margin-left: 0 !important;
    margin-right: 0 !important;
    text-align: left !important;
}


section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
    width: 100% !important;
}

section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    display: grid !important;
    grid-template-columns: minmax(0, 1fr) !important;
    grid-auto-flow: row !important;
    align-items: stretch !important;
    justify-items: stretch !important;
    width: 100% !important;
    gap: 8px !important;
}

section[data-testid="stSidebar"] [data-testid="stElementContainer"] {
    display: block !important;
    grid-column: 1 / -1 !important;
    width: 100% !important;
    min-width: 0 !important;
}

section[data-testid="stSidebar"] [data-testid="stButton"] {
    display: block !important;
    width: 100% !important;
    margin: 0 !important;
}

section[data-testid="stSidebar"] [data-testid="stButton"] > button {
    display: flex !important;
    flex-direction: row !important;
    justify-content: flex-start !important;
    align-items: center !important;
    width: 100% !important;
    min-height: 48px !important;
    white-space: nowrap !important;
}


/* AEROTRUST FINAL GRAPHITE / ROSE CHROME DESIGN */

html, body, [class*="css"],
.stApp,
.stApp button,
.stApp input,
.stApp textarea,
.stApp select,
.stApp label,
.stApp p,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp [data-testid="stMetricValue"],
.stApp [data-testid="stMetricLabel"] {
}

.stApp {
    color: #f3edf2 !important;
    background:
        radial-gradient(ellipse at 82% 0%, rgba(201,147,169,.105), transparent 34%),
        radial-gradient(ellipse at 8% 70%, rgba(169,155,201,.065), transparent 38%),
        #0c0b10 !important;
}

.block-container {
    max-width: 1580px !important;
    padding: 2rem 3rem 4rem !important;
}

.stApp h1, .stApp h2, .stApp h3, .stApp h4 {
    color: #f3edf2 !important;
    letter-spacing: -.025em !important;
    font-weight: 600 !important;
}

.stApp h1 {
    font-size: clamp(2rem, 3.2vw, 3rem) !important;
    line-height: 1.16 !important;
    font-weight: 600 !important;
}

.stApp h2 {
    font-size: 1.45rem !important;
}

.stApp h3 {
    font-size: 1.05rem !important;
}

.stApp p, .stApp li {
    color: #c4bac7;
    line-height: 1.75 !important;
}

[data-testid="stCaptionContainer"] p {
    color: #a69ba9 !important;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #15121b 0%, #0d0b12 100%) !important;
    border-right: 1px solid rgba(201,147,169,.24) !important;
}

section[data-testid="stSidebar"] > div {
    background: transparent !important;
}

section[data-testid="stSidebar"] .at-brand-name {
    color: #f3edf2 !important;
font-size: 1.55rem !important;
    font-weight: 600 !important;
    letter-spacing: .12em !important;
}

section[data-testid="stSidebar"] .at-brand-mark {
    color: #f5dce8 !important;
    background: linear-gradient(145deg, #493443, #1b1721) !important;
    border: 1px solid rgba(224,175,194,.65) !important;
    box-shadow: inset 0 1px rgba(255,255,255,.12) !important;
}

section[data-testid="stSidebar"] .at-brand-sub,
section[data-testid="stSidebar"] .at-prototype,
section[data-testid="stSidebar"] .at-nav-label,
section[data-testid="stSidebar"] .at-sidebar-footer {
letter-spacing: .1em !important;
}

section[data-testid="stSidebar"] .at-brand-sub {
    color: #a69ba9 !important;
}

section[data-testid="stSidebar"] .at-prototype {
    color: #e0afc2 !important;
    border-color: rgba(201,147,169,.2) !important;
}

section[data-testid="stSidebar"] .at-live-dot {
    background: #a99bc9 !important;
    box-shadow: 0 0 10px rgba(169,155,201,.8) !important;
}

section[data-testid="stSidebar"] .at-nav-label {
    color: #a69ba9 !important;
}

section[data-testid="stSidebar"] .at-nav-label span {
    color: #e0afc2 !important;
}

section[data-testid="stSidebar"] div.stButton > button {
    width: 100% !important;
    min-height: 46px !important;
font-size: .82rem !important;
    font-weight: 500 !important;
    border-radius: 8px !important;
    transition: background .18s ease, border-color .18s ease !important;
}

section[data-testid="stSidebar"] div.stButton > button[kind="secondary"] {
    color: #b9afbf !important;
    background: transparent !important;
    border: 1px solid transparent !important;
    box-shadow: none !important;
}

section[data-testid="stSidebar"] div.stButton > button[kind="secondary"]:hover {
    color: #f3edf2 !important;
    background: rgba(201,147,169,.09) !important;
    border-color: rgba(201,147,169,.24) !important;
}

section[data-testid="stSidebar"] div.stButton > button[kind="primary"] {
    color: #ffeaf2 !important;
    background: linear-gradient(100deg, rgba(201,147,169,.24), rgba(169,155,201,.09)) !important;
    border: 1px solid rgba(224,175,194,.42) !important;
    box-shadow: inset 2px 0 0 #e0afc2 !important;
}

section[data-testid="stSidebar"] .at-sidebar-footer {
    color: #918798 !important;
    border-color: rgba(201,147,169,.2) !important;
}

.metric,
.at-stage,
[data-testid="stMetric"],
[data-testid="stExpander"],
[data-testid="stForm"],
[data-testid="stDataFrame"] {
    border-color: rgba(201,147,169,.18) !important;
}

.metric {
    background: linear-gradient(145deg, #191620, #121017) !important;
    border: 1px solid rgba(201,147,169,.18) !important;
    border-radius: 11px !important;
    box-shadow: none !important;
}

.metric:hover {
    border-color: rgba(224,175,194,.48) !important;
    box-shadow: 0 8px 24px rgba(0,0,0,.16) !important;
}

.metric-label,
.metric-note,
.at-stage-number {
    color: #c993a9 !important;
font-weight: 500 !important;
}

.metric-value {
    color: #f3edf2 !important;
font-weight: 600 !important;
    font-variant-numeric: tabular-nums !important;
}

.at-stage {
    background: linear-gradient(145deg, #191620, #121017) !important;
    border: 1px solid rgba(201,147,169,.17) !important;
    border-radius: 10px !important;
    box-shadow: none !important;
}

.at-stage h3,
.at-stage h4 {
    color: #f3edf2 !important;
    font-weight: 600 !important;
}

.at-stage p {
    color: #aaa1b0 !important;
}

[data-testid="stExpander"] {
    background: #14121a !important;
    border: 1px solid rgba(201,147,169,.18) !important;
    border-radius: 9px !important;
}

[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    color: #f3edf2 !important;
    background: #17141e !important;
    border-color: rgba(201,147,169,.25) !important;
    border-radius: 7px !important;
}

.stApp button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button {
    color: #fff0f5 !important;
    background: linear-gradient(105deg, #9e627e, #765b82) !important;
    border: 1px solid rgba(224,175,194,.48) !important;
    border-radius: 8px !important;
font-weight: 600 !important;
    box-shadow: none !important;
}

.stApp button[kind="secondary"] {
border-radius: 8px !important;
}

.stApp button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    border-color: #f0c6d8 !important;
    filter: brightness(1.08);
}

.stApp a {
    color: #e0afc2 !important;
}

.stApp hr {
    border-color: rgba(201,147,169,.2) !important;
}

[data-testid="stDataFrame"],
[data-testid="stTable"] {
    border: 1px solid rgba(201,147,169,.17) !important;
    border-radius: 9px !important;
}

.stApp [data-testid="stMetricValue"] {
    color: #f3edf2 !important;
    font-weight: 600 !important;
    font-variant-numeric: tabular-nums !important;
}

.stApp [data-testid="stMetricLabel"] {
    color: #aaa1b0 !important;
    font-weight: 500 !important;
}




/* AEROTRUST TYPOGRAPHY SYSTEM - FINAL */
/* Main body */
html, body, .stApp,
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stText"],
.stApp input, .stApp textarea,
.stApp select, .stApp button,
.stApp [data-baseweb="input"],
.stApp [data-baseweb="select"] * {
}

/* Headings */
.stApp h1, .stApp h2, .stApp h3, .stApp h4,
.stApp [data-testid="stMarkdownContainer"] h1,
.stApp [data-testid="stMarkdownContainer"] h2,
.stApp [data-testid="stMarkdownContainer"] h3,
.stApp [data-testid="stMarkdownContainer"] h4 {
}

/* Navigation */
section[data-testid="stSidebar"] button,
section[data-testid="stSidebar"] button *,
section[data-testid="stSidebar"] .at-nav-label,
section[data-testid="stSidebar"] .at-brand-name {
}

/* Technical labels, tags and numbers */
.stApp [data-testid="stMetricValue"],
.stApp [data-testid="stMetricLabel"],
.stApp .at-prototype,
.stApp .at-sidebar-footer,
.stApp .at-brand-sub,
.stApp code, .stApp pre,
.stApp [data-testid="stCaptionContainer"],
.stApp small {
}

/* AEROTRUST FINAL TYPOGRAPHY AND SIDEBAR OVERRIDES */

/* Main dashboard typography */
.stApp,
.stApp p,
.stApp li,
.stApp label,
.stApp input,
.stApp textarea,
.stApp select,
.stApp button {
    font-family: 'DM Sans', 'Cairo', sans-serif !important;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp [data-testid="stMarkdownContainer"] h1,
.stApp [data-testid="stMarkdownContainer"] h2,
.stApp [data-testid="stMarkdownContainer"] h3,
.stApp [data-testid="stMarkdownContainer"] h4,
.at-hero-title,
.hero-title {
    font-family: 'Bricolage Grotesque', 'Cairo', sans-serif !important;
}

/* Sidebar width and alignment */
section[data-testid="stSidebar"] {
    width: 270px !important;
    min-width: 270px !important;
    max-width: 270px !important;
}

section[data-testid="stSidebar"] > div {
    width: 100% !important;
}

section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    width: 100% !important;
}

section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    align-items: stretch !important;
}

/* Brand */
section[data-testid="stSidebar"] .at-brand {
    width: 100% !important;
    box-sizing: border-box !important;
    text-align: left !important;
    align-self: stretch !important;
    font-family: 'Sora', 'Outfit', 'Plus Jakarta Sans', sans-serif !important;
}

section[data-testid="stSidebar"] .at-brand-name {
    font-family: 'Sora', 'Outfit', 'Plus Jakarta Sans', sans-serif !important;
    text-align: left !important;
}

section[data-testid="stSidebar"] .at-brand-sub {
    font-family: 'JetBrains Mono', 'Cairo', monospace !important;
}

/* Prototype label */
section[data-testid="stSidebar"] .at-prototype {
    font-family: 'JetBrains Mono', 'Cairo', monospace !important;
    align-self: flex-start !important;
}

/* Workspace label */
section[data-testid="stSidebar"] .at-nav-label {
    width: 100% !important;
    box-sizing: border-box !important;
    display: flex !important;
    align-items: center !important;
    justify-content: space-between !important;
    text-align: left !important;
    font-family: 'Sora', 'Outfit', 'Plus Jakarta Sans', sans-serif !important;
}

/* Navigation buttons */
section[data-testid="stSidebar"] div.stButton {
    width: 100% !important;
    margin: 4px 0 !important;
}

section[data-testid="stSidebar"] div.stButton > button {
    width: 100% !important;
    min-height: 50px !important;
    box-sizing: border-box !important;
    display: flex !important;
    align-items: center !important;
    justify-content: flex-start !important;
    text-align: left !important;
    padding-left: 14px !important;
    padding-right: 14px !important;
    font-family: 'Sora', 'Outfit', 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.84rem !important;
    font-weight: 600 !important;
}

section[data-testid="stSidebar"] div.stButton > button p {
    text-align: left !important;
    font-family: 'Sora', 'Outfit', 'Plus Jakarta Sans', sans-serif !important;
}

/* Sidebar footer */
section[data-testid="stSidebar"] .at-sidebar-footer {
    width: 100% !important;
    box-sizing: border-box !important;
    text-align: left !important;
    font-family: 'JetBrains Mono', 'Cairo', monospace !important;
}

/* Technical values, tags and badges */
.stApp [data-testid="stMetricValue"],
.stApp [data-testid="stMetricLabel"],
.stApp .at-prototype,
.stApp .at-sidebar-footer,
.stApp .at-brand-sub,
.stApp code,
.stApp pre,
.stApp small,
.stApp [data-testid="stCaptionContainer"] {
    font-family: 'JetBrains Mono', 'Cairo', monospace !important;
}

/* Welcome screen only */
.font-welcome,
.welcome-text {
    font-family: 'Cinzel', 'Cairo', serif !important;
}

/* Arabic text */
[dir="rtl"] .stApp,
[dir="rtl"] .stApp p,
[dir="rtl"] .stApp li,
[dir="rtl"] .stApp label,
[dir="rtl"] .stApp input,
[dir="rtl"] .stApp textarea,
[dir="rtl"] .stApp h1,
[dir="rtl"] .stApp h2,
[dir="rtl"] .stApp h3,
[dir="rtl"] .stApp h4 {
    font-family: 'Cairo', sans-serif !important;
}

[dir="rtl"] section[data-testid="stSidebar"] div.stButton > button,
[dir="rtl"] section[data-testid="stSidebar"] div.stButton > button p,
[dir="rtl"] section[data-testid="stSidebar"] .at-nav-label {
    font-family: 'Readex Pro', 'Cairo', sans-serif !important;
}

</style>

    """,
    unsafe_allow_html=True,
)


def metric(label: str, value: str, note: str = "") -> None:
    st.markdown(
        f'<div class="metric"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>',
        unsafe_allow_html=True,
    )


@st.cache_data(show_spinner=False)
def load_csv(path_text: str, nrows: int | None = None) -> pd.DataFrame:
    path = Path(path_text)
    if not path.exists():
        return pd.DataFrame()
    return pd.read_csv(path, nrows=nrows, low_memory=False)


@st.cache_data(show_spinner=False)
def load_summary(path_text: str) -> dict[str, Any]:
    path = Path(path_text)
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def fmt_pct(value: Any) -> str:
    try:
        return f"{float(value) * 100:.2f}%"
    except (TypeError, ValueError):
        return "N/A"


def hero(title: str, subtitle: str, tag: str = "AEROTRUST / FLIGHT INTELLIGENCE") -> None:
    st.markdown(
        f'<div class="hero"><div class="eyebrow">{tag}</div>'
        f'<div class="hero-title">{title}</div><div class="hero-copy">{subtitle}</div></div>',
        unsafe_allow_html=True,
    )


def section(title: str, caption: str | None = None) -> None:
    st.markdown(f'<div class="section-kicker">{title}</div>', unsafe_allow_html=True)
    if caption:
        st.caption(caption)


def show_metric_report(report: dict[str, Any], title: str) -> None:
    if not report:
        st.info(f"No {title.lower()} report is available.")
        return
    rows = []
    for name, values in report.items():
        if isinstance(values, dict):
            rows.append({
                "Class": name,
                "Precision": values.get("precision"),
                "Recall": values.get("recall"),
                "F1-score": values.get("f1"),
                "Support": values.get("support"),
            })
    if rows:
        frame = pd.DataFrame(rows).set_index("Class")
        st.dataframe(
            frame.style.format({"Precision": "{:.3f}", "Recall": "{:.3f}", "F1-score": "{:.3f}"}, na_rep="-"),
            use_container_width=True,
        )


def show_confusion_csv(path: Path, label: str) -> None:
    if not path.exists():
        st.info(f"{label} confusion matrix file is not available.")
        return
    frame = load_csv(str(path))
    if frame.empty:
        st.info(f"{label} confusion matrix is empty.")
        return
    st.dataframe(frame, use_container_width=True, hide_index=True)


def aircraft_viewer(
    uploaded_file: Any = None,
    pose: Any = None,
    status_text: str = "Visual model only",
    flight_frames: list[dict] | None = None,
) -> None:
    candidates = [
        ASSET_DIR / "c130.glb",
        ASSET_DIR / "c130_airport_scene.glb",
        ASSET_DIR / "c130_display.glb",
        ASSET_DIR / "C130.glb",
        ASSET_DIR / "aircraft.glb",
    ]

    model_bytes = uploaded_file.getvalue() if uploaded_file is not None else None
    model_name = uploaded_file.name if uploaded_file is not None else None

    if model_bytes is None:
        for candidate in candidates:
            if candidate.exists():
                model_bytes = candidate.read_bytes()
                model_name = candidate.name
                break

    if not model_bytes:
        st.warning("No aircraft model found. Please upload a GLB file.")
        return

    encoded = base64.b64encode(model_bytes).decode("ascii")

    html = r"""
    <script type="importmap">
    {"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js"}}
    </script>

    <div class="aero-viewer">
      <div class="aero-header">
        <div>
          <div class="aero-title">AEROTRUST <span>/</span> FLIGHT SIMULATION</div>
          <div class="aero-subtitle">C-130 AIRCRAFT / 3D FLIGHT REPLAY</div>
        </div>
        <div class="aero-live"><i></i> THREE.JS ENGINE</div>
      </div>

      <div class="aero-stage" id="stage">
        <canvas id="flight-canvas"></canvas>
        <div id="c130-load-status" class="aero-status">INITIALIZING 3D ENGINE...</div>

        <div class="camera-controls">
          <button class="camera-button active" data-view="3d">3D VIEW</button>
          <button class="camera-button" data-view="front">FRONT</button>
          <button class="camera-button" data-view="side">SIDE</button>
          <button class="camera-button" data-view="top">TOP</button>
          <button class="camera-button" id="rotate-toggle">ORBIT CAMERA: OFF</button>
        </div>
      </div>

      <div class="flight-controls">
        <button id="play-button">PLAY</button>
        <button id="reset-button">RESET</button>
        <select id="speed-select">
          <option value="0.25">0.25x</option>
          <option value="0.5">0.5x</option>
          <option value="1" selected>1x</option>
          <option value="2">2x</option>
          <option value="4">4x</option>
        </select>
        <input id="flight-seek" type="range" min="0" max="1000" value="0">
        <span id="time-label">0.00 s</span>
      </div>

      <div class="aero-footer">
        <span>01 DRAG / CAMERA VIEWS</span>
        <span>02 FLIGHT REPLAY</span>
        <span class="visual-only">SIMULATED DATA ONLY</span>
      </div>
    </div>

    <style>
      * { box-sizing: border-box; }
      .aero-viewer {
        height: 710px; width: 100%; overflow: hidden; position: relative;
        border: 1px solid #49404f; border-radius: 17px;
        color: #f4edf6; background: linear-gradient(145deg,#211d29,#100e16 75%);
}
      .aero-header {
        height: 76px; padding: 0 24px; display:flex; align-items:center;
        justify-content:space-between; border-bottom:1px solid #ffffff18;
        position:relative; z-index:2;
      }
      .aero-title { font-size:15px; font-weight: 600; letter-spacing:2px; color:#ead2e9; }
      .aero-title span { color:#b77db7; }
      .aero-subtitle { margin-top:7px; font-size:10px; letter-spacing:2px; color:#92899c; }
      .aero-live { font-size:10px; letter-spacing:1px; color:#d8c9dc; }
      .aero-live i {
        display:inline-block; width:7px; height:7px; margin-right:7px;
        border-radius:50%; background:#b98ab8; box-shadow:0 0 10px #b98ab8;
      }
      .aero-stage {
        height:510px; position:relative; overflow:hidden;
        background:radial-gradient(ellipse at 50% 45%,#71557e38,transparent 65%),
                   linear-gradient(180deg,#191621,#111019);
      }
      #flight-canvas { display:block; width:100%; height:100%; }
      .aero-status {
        position:absolute; z-index:3; top:17px; left:22px;
        font-size:10px; letter-spacing:1.5px; color:#d9b9dc;
        pointer-events:none;
      }
      .camera-controls {
        position:absolute; z-index:3; bottom:14px; left:0; width:100%;
        display:flex; flex-wrap:wrap; justify-content:center; gap:8px; padding:0 8px;
      }
      .camera-button, .flight-controls button, .flight-controls select {
        padding:10px 13px; border:1px solid #62516b; border-radius:6px;
        background:#1e1926f0; color:#eee2f0; font-size:10px;
        font-weight:600; letter-spacing:1px; cursor:pointer;
      }
      .camera-button.active, .camera-button:hover,
      .flight-controls button:hover { background:#684d6d; border-color:#d3a6d2; }
      .flight-controls {
        min-height:60px; padding:10px 16px; display:flex; align-items:center;
        gap:10px; background:#17131e; border-top:1px solid #ffffff18;
      }
      #flight-seek { flex:1; min-width:50px; accent-color:#c18cbd; cursor:pointer; }
      #time-label { min-width:65px; color:#d9b9dc; font-size:11px; text-align:right; }
      .aero-footer {
        height:64px; padding:0 20px; display:flex; align-items:center;
        justify-content:space-between; gap:10px; border-top:1px solid #ffffff18;
        color:#a99eaf; font-size:9px; letter-spacing:1px;
      }
      .visual-only { color:#d7b5d5; }
      @media(max-width:650px) {
        .aero-viewer { height:690px; }
        .aero-stage { height:490px; }
        .aero-header { padding:0 12px; }
        .aero-title { font-size:11px; }
        .aero-subtitle { font-size:8px; }
        .camera-button { padding:8px; font-size:9px; }
        .flight-controls { gap:5px; padding:8px; }
        .flight-controls button, .flight-controls select { padding:8px; }
        .aero-footer { padding:0 8px; font-size:7px; }
      }
    
/* AEROTRUST 3D VIEWER TYPOGRAPHY */
.aero-viewer {
}
.aero-title {
}
.aero-subtitle, .aero-live, .aero-status, .aero-footer {
}
.camera-button, .flight-controls button, .flight-controls select {
}


/* AEROTRUST 3D VIEWER BILINGUAL FONTS */
.aero-viewer {
    font-family: 'DM Sans', 'Cairo', sans-serif !important;
}
.aero-title {
    font-family: 'Bricolage Grotesque', 'Cairo', sans-serif !important;
}
.aero-subtitle, .aero-live, .aero-status, .aero-footer,
.visual-only {
    font-family: 'JetBrains Mono', 'Cairo', monospace !important;
}
.camera-button, .flight-controls button, .flight-controls select {
    font-family: 'DM Sans', 'Cairo', sans-serif !important;
}

</style>

    <script type="module">
      import * as THREE from "three";
      import { GLTFLoader } from "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/loaders/GLTFLoader.js";

      const canvas = document.getElementById("flight-canvas");
      const stage = document.getElementById("stage");
      const status = document.getElementById("c130-load-status");
      const frames = __FLIGHT_FRAMES__;

      const scene = new THREE.Scene();
      scene.background = new THREE.Color(0x171522);
      scene.fog = new THREE.Fog(0x171522, 180, 650);

      const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 2000);
      camera.position.set(35, 22, 40);

      const renderer = new THREE.WebGLRenderer({
        canvas, antialias:true, alpha:true
      });
      renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
      renderer.outputColorSpace = THREE.SRGBColorSpace;
      renderer.toneMapping = THREE.ACESFilmicToneMapping;
      renderer.toneMappingExposure = 1.25;

      scene.add(new THREE.HemisphereLight(0xded9ff, 0x292333, 2.0));
      const keyLight = new THREE.DirectionalLight(0xffffff, 3.0);
      keyLight.position.set(35, 55, 25);
      scene.add(keyLight);
      const rimLight = new THREE.DirectionalLight(0xb98acb, 2.0);
      rimLight.position.set(-35, 15, -30);
      scene.add(rimLight);

      const grid = new THREE.GridHelper(500, 50, 0x55445f, 0x302a3b);
      grid.position.y = -18;
      scene.add(grid);

      const aircraft = new THREE.Group();
      scene.add(aircraft);

      let modelLoaded = false;
      let playing = false;
      let elapsed = 0;
      let lastTick = 0;
      let orbitCamera = false;
      let cameraMode = "3d";
      let cameraAngle = 0;

      const playButton = document.getElementById("play-button");
      const resetButton = document.getElementById("reset-button");
      const speedSelect = document.getElementById("speed-select");
      const seek = document.getElementById("flight-seek");
      const timeLabel = document.getElementById("time-label");
      const firstTime = frames.length ? frames[0].timestamp_s : 0;
      const lastTime = frames.length ? frames[frames.length - 1].timestamp_s : 0;
      const duration = Math.max(0, lastTime - firstTime);

      const loader = new GLTFLoader();
      loader.load("__MODEL_DATA__", (gltf) => {
        const model = gltf.scene;
        const box = new THREE.Box3().setFromObject(model);
        const center = box.getCenter(new THREE.Vector3());
        const size = box.getSize(new THREE.Vector3());
        model.position.sub(center);

        const maxDim = Math.max(size.x, size.y, size.z) || 1;
        model.scale.setScalar(12 / maxDim);
        aircraft.add(model);
        modelLoaded = true;
        status.textContent = "C-130 MODEL LOADED";
        if (frames.length) applyPose(firstTime);
        updateCamera();
        requestAnimationFrame(animate);
      }, undefined, (error) => {
        console.error(error);
        status.textContent = "MODEL LOADING ERROR - CHECK GLB / CDN";
      });

      function resize() {
        const w = Math.max(1, stage.clientWidth);
        const h = Math.max(1, stage.clientHeight);
        renderer.setSize(w, h, false);
        camera.aspect = w / h;
        camera.updateProjectionMatrix();
      }
      new ResizeObserver(resize).observe(stage);
      resize();

      function shortestAngle(a, b, t) {
        const delta = ((b - a + 540) % 360) - 180;
        return a + delta * t;
      }

      // Calculate a scene scale so the complete recorded route
      // remains visible and the aircraft movement is easy to see.
      const firstPosition = frames.length
        ? frames[0].position_m
        : [0, 0, 0];

      let maxDistance = 0;
      for (const frame of frames) {
        const dx = frame.position_m[0] - firstPosition[0];
        const dy = frame.position_m[1] - firstPosition[1];
        const dz = frame.position_m[2] - firstPosition[2];
        maxDistance = Math.max(
          maxDistance,
          Math.sqrt(dx * dx + dy * dy + dz * dz)
        );
      }

      const routeScale = maxDistance > 0.001
        ? 55 / maxDistance
        : 0.08;

      function applyPose(time) {
        if (!frames.length || !modelLoaded) return;

        let right = 0;
        let left = frames.length - 1;

        while (left - right > 1) {
          const mid = Math.floor((left + right) / 2);
          if (frames[mid].timestamp_s <= time) right = mid;
          else left = mid;
        }

        const a = frames[right];
        const b = frames[Math.min(right + 1, frames.length - 1)];
        const span = Math.max(0.000001, b.timestamp_s - a.timestamp_s);
        const t = Math.max(
          0,
          Math.min(1, (time - a.timestamp_s) / span)
        );

        const lerp = (x, y) => x + (y - x) * t;

        const rawPosition = a.position_m.map(
          (value, index) => lerp(value, b.position_m[index])
        );

        const x = (rawPosition[0] - firstPosition[0]) * routeScale;
        const y = (rawPosition[1] - firstPosition[1]) * routeScale;
        const z = (rawPosition[2] - firstPosition[2]) * routeScale;

        const roll = lerp(a.roll_deg, b.roll_deg);
        const pitch = lerp(a.pitch_deg, b.pitch_deg);
        const yaw = shortestAngle(a.yaw_deg, b.yaw_deg, t);

        aircraft.position.set(x, y, z);

        aircraft.rotation.order = "YXZ";
        aircraft.rotation.set(
          THREE.MathUtils.degToRad(pitch),
          THREE.MathUtils.degToRad(yaw),
          THREE.MathUtils.degToRad(roll)
        );

        aircraft.updateMatrixWorld(true);

        seek.value = String(
          duration > 0
            ? Math.round(((time - firstTime) / duration) * 1000)
            : 0
        );

        timeLabel.textContent = time.toFixed(2) + " s";
      }

      function updateCamera() {
        const target = aircraft.position.clone();
        let offset;

        if (cameraMode === "front") {
          offset = new THREE.Vector3(0, 3, 35);
        } else if (cameraMode === "side") {
          offset = new THREE.Vector3(35, 4, 0);
        } else if (cameraMode === "top") {
          offset = new THREE.Vector3(0, 42, 0.01);
        } else {
          const radius = 38;
          offset = new THREE.Vector3(
            Math.sin(cameraAngle) * radius,
            17,
            Math.cos(cameraAngle) * radius
          );
        }

        camera.position.copy(target).add(offset);
        camera.lookAt(target);
      }

      function animate(now) {
        if (playing && duration > 0) {
          if (!lastTick) lastTick = now;

          elapsed += (
            (now - lastTick) / 1000
          ) * Number(speedSelect.value);

          if (elapsed >= duration) {
            elapsed = duration;
            playing = false;
            playButton.textContent = "PLAY";
          }

          applyPose(firstTime + elapsed);
        }

        lastTick = now;

        if (orbitCamera) {
          cameraAngle += 0.0025;
        }

        updateCamera();
        renderer.render(scene, camera);

        if (playing || orbitCamera) {
          requestAnimationFrame(animate);
        }
      }

      playButton.addEventListener("click", () => {
        if (!frames.length) {
          status.textContent = "NO FLIGHT REPLAY DATA";
          return;
        }
        if (elapsed >= duration) elapsed = 0;
        playing = !playing;
        playButton.textContent = playing ? "PAUSE" : "PLAY";
        lastTick = 0;
        requestAnimationFrame(animate);
      });

      resetButton.addEventListener("click", () => {
        elapsed = 0;
        playing = false;
        playButton.textContent = "PLAY";
        applyPose(firstTime);
        requestAnimationFrame(animate);
      });

      seek.addEventListener("input", () => {
        elapsed = Number(seek.value) / 1000 * duration;
        playing = false;
        playButton.textContent = "PLAY";
        applyPose(firstTime + elapsed);
        requestAnimationFrame(animate);
      });

      document.querySelectorAll(".camera-button[data-view]").forEach((button) => {
        button.addEventListener("click", () => {
          cameraMode = button.dataset.view;
          orbitCamera = false;
          document.getElementById("rotate-toggle").textContent = "ORBIT CAMERA: OFF";
          document.querySelectorAll(".camera-button").forEach(b => b.classList.remove("active"));
          button.classList.add("active");
          updateCamera();
          requestAnimationFrame(animate);
        });
      });

      document.getElementById("rotate-toggle").addEventListener("click", (event) => {
        orbitCamera = !orbitCamera;
        cameraMode = "3d";
        event.target.textContent = "ORBIT CAMERA: " + (orbitCamera ? "ON" : "OFF");
        requestAnimationFrame(animate);
        document.querySelectorAll(".camera-button[data-view]").forEach(b => {
          b.classList.toggle("active", b.dataset.view === "3d");
        });
      });

      if (frames.length) {
        seek.disabled = false;
        status.textContent = "LOADING AIRCRAFT / REPLAY READY";
      } else {
        seek.disabled = true;
        status.textContent = "MODEL VIEW / NO REPLAY FRAMES";
      }

      requestAnimationFrame(animate);
    </script>
    """

    frames_json = __import__("json").dumps(flight_frames or [], allow_nan=False)
    html = html.replace("__MODEL_DATA__", "data:model/gltf-binary;base64," + encoded)
    html = html.replace("__FLIGHT_FRAMES__", frames_json)
    html = html.replace("SIMULATED DATA ONLY", status_text.upper())

    st.iframe(
        html,
        height=730,
    )

    st.caption(
        f"Loaded visual asset: {model_name}. "
        "Three.js visual replay of provisional JSBSim telemetry; not flight-validated."
    )

# Load the current V3 experiment as the single evaluation source.
V3_REPORT_DIR = REPORT_DIR.parent / "sensor_fault_experiment_v3"
v3_summary = load_summary(str(V3_REPORT_DIR / "experiment_summary.json"))

if not v3_summary:
    st.error("V3 experiment summary is missing or invalid.")
    st.stop()

fault_v3 = v3_summary.get("fault_type", {})
sensor_v3 = v3_summary.get("faulty_sensor", {})
fault_stable = fault_v3.get("stable", {})
sensor_stable = sensor_v3.get("stable", {})
fault_transition = fault_v3.get("transition", {})
sensor_transition = sensor_v3.get("transition", {})
fault_onset = fault_v3.get("fault_onset", {})
sensor_onset = sensor_v3.get("fault_onset", {})

# Compatibility keys used by existing dashboard components.
summary = {
    "fault_accuracy": fault_stable.get("accuracy"),
    "sensor_accuracy": sensor_stable.get("accuracy"),
    "fault_report": fault_stable.get("classes", {}),
    "sensor_report": sensor_stable.get("classes", {}),
    "source_rows": 500,
    "synthetic_rows": v3_summary.get("rows", 96000),
    "independent_runs": v3_summary.get("runs", 192),
    "train_rows": v3_summary.get("training_rows", 69030),
    "test_rows": v3_summary.get("stable_test_rows", 23010),
}

fault_df_path = V3_REPORT_DIR / "v3_dataset_with_recomputed_features.csv"
baseline_path = DATA_DIR / "c130_baseline.csv"
initialized_path = DATA_DIR / "c130_baseline_initialized.csv"
fault_data_exists = fault_df_path.exists()

def _set_aerotrust_page(selected_page):
    st.session_state["aerotrust_active_page"] = selected_page


if "aerotrust_active_page" not in st.session_state:
    st.session_state["aerotrust_active_page"] = "Flight Deck"

with st.sidebar:
    st.markdown(
        '<div class="at-brand">'
        '<div class="at-brand-name">AEROTRUST</div>'
        '<div class="at-brand-sub">INTELLIGENT FLIGHT SYSTEMS</div>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="at-prototype">'
        '<span class="at-live-dot"></span>'
        'RESEARCH PROTOTYPE'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="at-nav-label">WORKSPACE <span>— 01</span></div>',
        unsafe_allow_html=True,
    )

    nav_items = [
        ("Flight Deck", ":material/flight_takeoff:"),
        ("Sensor Monitor", ":material/sensors:"),
        ("Fault Lab", ":material/biotech:"),
        ("Research Results", ":material/analytics:"),
        ("About & Limitations", ":material/info:"),
    ]

    for index, (label, nav_icon) in enumerate(nav_items, start=1):
        is_active = st.session_state["aerotrust_active_page"] == label
        st.button(
            f"{index:02d}   {label}",
            key=f"aerotrust_custom_nav_{index}",
            icon=nav_icon,
            type="primary" if is_active else "secondary",
            use_container_width=True,
            on_click=_set_aerotrust_page,
            args=(label,),
        )

    page = st.session_state["aerotrust_active_page"]

    st.markdown(
        '<div class="at-sidebar-footer">'
        '<span>FLIGHT INTELLIGENCE</span>'
        '<span>C-130H DERIVED · JSBSIM · ML</span>'
        '</div>',
        unsafe_allow_html=True,
    )



if page == "Flight Deck":
    hero(
        "AEROTRUST | Flight Intelligence",
        "INTELLIGENT AIRCRAFT DIGITAL TWIN & SENSOR FAULT DIAGNOSIS"
    )

    st.markdown(
        '<div style="color:#c993a9;font-size:0.68rem;letter-spacing:0.19em;'
        'font-weight:600;margin:2px 0 17px;">MISSION CONTROL / RESEARCH PROTOTYPE</div>',
        unsafe_allow_html=True
    )

    fault_accuracy = summary.get("fault_accuracy")
    sensor_accuracy = summary.get("sensor_accuracy")
    synthetic_rows = summary.get("synthetic_rows", 96000)
    independent_runs = summary.get("independent_runs", 192)
    train_rows = summary.get("train_rows", 69030)
    test_rows = summary.get("test_rows", 23010)
    source_rows = summary.get("source_rows", 500)
    transition_rows = v3_summary.get("transition_test_rows", 990)

    cols = st.columns(4)
    with cols[0]:
        metric("FAULT DETECTION", fmt_pct(fault_accuracy), "Stable test accuracy")
    with cols[1]:
        metric("SENSOR IDENTIFICATION", fmt_pct(sensor_accuracy), "Stable test accuracy")
    with cols[2]:
        metric("ANALYZED RECORDS", f"{int(synthetic_rows):,}", "Synthetic sensor records")
    with cols[3]:
        metric("EXPERIMENT RUNS", f"{int(independent_runs):,}", "Independent simulation runs")

    st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
    section("THE AEROTRUST PIPELINE", "From aircraft telemetry to intelligent sensor diagnosis.")

    stage_cols = st.columns(3)
    stage_content = [
        ("01 / INPUT", "FLIGHT DATA", "Baseline aircraft telemetry provides the signals used in the experiment."),
        ("02 / INJECTION", "SENSOR FAULTS", "Controlled bias, drift, stuck, noise and dropout faults are introduced."),
        ("03 / INTELLIGENCE", "AI DIAGNOSIS", "Machine-learning models classify fault type and identify the affected sensor.")
    ]

    for col, item in zip(stage_cols, stage_content):
        number, title, description = item
        with col:
            st.markdown(
                f'<div class="at-stage"><div class="at-stage-number">{number}</div>'
                f'<h3>{title}</h3><p>{description}</p></div>',
                unsafe_allow_html=True
            )

    st.markdown("<div style='height:30px'></div>", unsafe_allow_html=True)
    left, right = st.columns([1.25, 1])

    with left:
        section("EXPERIMENT SCALE", "V3 evaluation uses complete simulation runs for the train/test split.")
        split_frame = pd.DataFrame({
            "Partition": ["Training", "Stable testing"],
            "Records": [train_rows, test_rows]
        })
        st.bar_chart(split_frame.set_index("Partition"), height=220)
        st.caption(
            f"Baseline: {source_rows:,} records  ?  "
            f"Synthetic dataset: {synthetic_rows:,} records  ?  "
            f"Transition test: {transition_rows:,} records."
        )

    with right:
        section("DATA SYSTEM STATUS", "Availability of the experiment's core data sources.")
        status_items = [
            ("Baseline flight data", baseline_path.exists()),
            ("Initialized baseline", initialized_path.exists()),
            ("Synthetic fault dataset", fault_data_exists),
        ]
        for label, exists in status_items:
            color = "#b9d8c4" if exists else "#d99aa7"
            state = "ONLINE" if exists else "NOT FOUND"
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;'
                f'align-items:center;padding:13px 2px;border-bottom:1px solid '
                f'rgba(201,147,169,0.13);font-size:0.83rem;">'
                f'<span>{label}</span><span style="color:{color};font-size:0.68rem;'
                f'letter-spacing:0.12em;">{state}</span></div>',
                unsafe_allow_html=True
            )

    st.markdown("<div style='height:22px'></div>", unsafe_allow_html=True)
    st.info(
        "RESEARCH LIMITATION  |  Results are based on software-generated sensor faults. "
        "They are not validated real-aircraft performance and are not approved for "
        "operational or flight-safety decisions."
    )

elif page == "Sensor Monitor":
    hero("Sensor Monitor", "Explore altitude, vertical speed, and normal acceleration signals from the synthetic fault experiment.")
    from dynamic_flight.jsbsim_runner import JSBSimRunner
    from dynamic_flight.sensor_faults import FaultConfig, SensorFaultEngine
    from dynamic_flight.telemetry_store import FlightTelemetryStore

    section("DYNAMIC JSBSIM FAULT INJECTION")
    st.caption(
        "Simulated ground truth and fault-injected simulated sensor output "
        "for the C-130H-derived JSBSim beta model."
    )
    with st.form("dynamic_sensor_fault_form"):
        sensor_id = st.selectbox(
            "Sensor",
            ["altitude", "vertical_speed", "normal_acceleration"],
            key="dynamic_fault_sensor",
        )
        fault_type = st.selectbox(
            "Fault type",
            ["normal", "bias", "drift", "stuck", "noise", "dropout"],
            key="dynamic_fault_type",
        )
        magnitude = st.number_input(
            "Magnitude",
            min_value=0.0,
            max_value=1000.0,
            value=50.0,
            step=1.0,
            key="dynamic_fault_magnitude",
        )
        start_seconds = st.number_input(
            "Start simulation time (seconds)",
            min_value=0.0,
            max_value=30.0,
            value=1.0,
            step=0.1,
            key="dynamic_fault_start",
        )
        end_seconds = st.number_input(
            "End simulation time (seconds)",
            min_value=0.0,
            max_value=30.0,
            value=3.0,
            step=0.1,
            key="dynamic_fault_end",
        )
        duration = st.slider(
            "Bounded simulation duration (seconds)",
            min_value=4,
            max_value=30,
            value=4,
            step=1,
            key="dynamic_fault_duration",
        )
        seed = st.number_input(
            "Deterministic random seed",
            min_value=0,
            max_value=2147483647,
            value=42,
            step=1,
            key="dynamic_fault_seed",
        )
        run_fault = st.form_submit_button(
            "Run simulated fault scenario",
            icon=":material/science:",
        )

    if run_fault:
        try:
            config = FaultConfig(
                sensor_id=sensor_id,
                fault_type=fault_type,
                magnitude=float(magnitude),
                start_seconds=float(start_seconds),
                end_seconds=float(end_seconds),
                seed=int(seed),
            )
            runner = JSBSimRunner()
            recorder = runner.run_scenario(
                "C130-GROUND-ENGINE-001",
                max_duration_seconds=float(duration),
            )
            pipeline = SensorFaultEngine([config]).process_frames(
                recorder.frames()
            )
            store = FlightTelemetryStore(ROOT / "telemetry_sessions")
            session_id, _ = store.create_session(
                recorder,
                scenario_id="C130-GROUND-ENGINE-001",
                aircraft_model_id=runner.document["model"]["identity"],
                fault_config=pipeline["fault_config"],
                sensor_frames=pipeline["sensor_frames"],
            )
            st.session_state["dynamic_fault_session_id"] = session_id
            st.session_state["dynamic_fault_sensor"] = sensor_id
            st.session_state["dynamic_fault_pipeline"] = pipeline
            st.success(
                f"Saved simulated fault session: {session_id}"
            )
        except Exception as exc:
            st.error(f"Fault scenario failed: {type(exc).__name__}: {exc}")

    fault_store = FlightTelemetryStore(ROOT / "telemetry_sessions")
    saved_fault_sessions = []
    for sid in fault_store.list_sessions():
        try:
            replay = fault_store.load_session(sid)
            if replay.fault_config:
                saved_fault_sessions.append(sid)
        except Exception:
            continue

    if saved_fault_sessions:
        section("SAVED FAULT SESSION REPLAY")
        selected_saved_session = st.selectbox(
            "Saved simulated fault session",
            saved_fault_sessions,
            key="dynamic_fault_saved_session",
        )
        if st.button(
            "Load saved fault session",
            icon=":material/folder_open:",
            key="dynamic_fault_load_saved",
        ):
            replay = fault_store.load_session(selected_saved_session)
            st.session_state["dynamic_fault_session_id"] = selected_saved_session
            st.session_state["dynamic_fault_sensor"] = (
                replay.fault_config[0]["sensor_id"]
                if replay.fault_config
                else "altitude"
            )
            st.session_state["dynamic_fault_pipeline"] = {
                "fault_config": list(replay.fault_config),
                "sensor_frames": list(replay.sensor_frames),
            }

    pipeline = st.session_state.get("dynamic_fault_pipeline")
    if pipeline:
        sensor_frames = pipeline["sensor_frames"]
        selected_sensor = st.session_state.get(
            "dynamic_fault_sensor",
            "altitude",
        )
        selected_config = next(
            item
            for item in pipeline["fault_config"]
            if item["sensor_id"] == selected_sensor
        )
        rows = []
        for sensor_frame in sensor_frames:
            output = sensor_frame["outputs"][selected_sensor]
            truth = output["ground_truth"]
            measured = output["sensor_value"]
            rows.append({
                "time_s": sensor_frame["timestamp"],
                "Simulated ground truth": (
                    truth if isinstance(truth, (int, float)) else None
                ),
                "Fault-injected simulated sensor output": (
                    measured if isinstance(measured, (int, float)) else None
                ),
                "Fault active": output["active"],
                "Dropout missing": output["dropout_missing"],
            })
        if rows:
            plot = pd.DataFrame(rows)
            st.line_chart(
                plot.set_index("time_s")[
                    [
                        "Simulated ground truth",
                        "Fault-injected simulated sensor output",
                    ]
                ],
                height=320,
                alt="Simulated JSBSim ground truth compared with fault-injected sensor output",
            )
            st.dataframe(plot.tail(20), height=260)
        st.caption(
            f"Session ID: {st.session_state.get('dynamic_fault_session_id', 'not saved')}"
            f" | Fault: {selected_config['fault_type']}"
            f" | Start: {selected_config['start_seconds']} s"
            f" | End: {selected_config['end_seconds']} s"
        )
        st.caption(
            "Not physical aircraft sensor data. "
            "Fault-injected values are synthetic measurements."
        )
    if not fault_data_exists:
        st.error("V3 synthetic sensor-fault dataset was not found in reports/sensor_fault_experiment_v3.")
    else:
        data = load_csv(str(fault_df_path))
        signal_options = [c for c in ["altitude", "vertical_speed", "normal_acceleration"] if c in data.columns]
        if not data.empty and signal_options:
            c1, c2 = st.columns([1, 1])
            with c1:
                run_ids = sorted(data["run_id"].dropna().unique().tolist()) if "run_id" in data.columns else []
                selected_run = st.selectbox("Simulation run", ["All runs"] + run_ids, format_func=lambda x: str(x))
            with c2:
                selected_signal = st.selectbox("Sensor signal", signal_options)
            view = data if selected_run == "All runs" or "run_id" not in data.columns else data[data["run_id"] == selected_run]
            max_points = st.slider("Maximum plotted samples", min_value=100, max_value=5000, value=1200, step=100)
            plot_data = view[[selected_signal]].head(max_points).reset_index(drop=True)
            section("SIGNAL TRACE", f"Showing up to {len(plot_data):,} samples from the selected data.")
            st.line_chart(plot_data, height=300)
            stats = st.columns(4)
            values = pd.to_numeric(view[selected_signal], errors="coerce").dropna()
            with stats[0]: metric("Samples", f"{len(values):,}")
            with stats[1]: metric("Mean", f"{values.mean():.4f}")
            with stats[2]: metric("Minimum", f"{values.min():.4f}")
            with stats[3]: metric("Maximum", f"{values.max():.4f}")
            if "faulty_sensor" in view.columns:
                section("SENSOR LABEL DISTRIBUTION")
                counts = view["faulty_sensor"].value_counts().rename_axis("Sensor label").to_frame("Records")
                st.bar_chart(counts)
            with st.expander("Inspect raw sensor records"):
                st.dataframe(view.head(500), use_container_width=True, hide_index=True)
        else:
            st.warning("The dataset is present, but the expected sensor columns were not found.")

elif page == "Fault Lab":
    hero("Sensor Fault Laboratory", "Review fault-type and faulty-sensor classification performance, class-level metrics, and confusion matrix exports.")
    from dynamic_flight.telemetry_store import FlightTelemetryStore

    section("DYNAMIC FAULT SESSIONS")
    fault_store = FlightTelemetryStore(ROOT / "telemetry_sessions")
    fault_sessions = []
    for sid in fault_store.list_sessions():
        replay = fault_store.load_session(sid)
        if replay.fault_config:
            fault_sessions.append({
                "Session ID": sid,
                "Scenario": replay.metadata.scenario_id,
                "Provenance": replay.metadata.provenance,
                "Fault count": len(replay.fault_config),
            })
    if fault_sessions:
        fault_table = pd.DataFrame(fault_sessions)
        st.dataframe(fault_table, height=260)
        selected_fault_session = st.selectbox(
            "Select saved fault session",
            fault_table["Session ID"].tolist(),
            key="fault_lab_saved_session",
        )
        selected_replay = fault_store.load_session(selected_fault_session)
        st.caption(
            f"Selected session: {selected_fault_session}"
            f" | Scenario: {selected_replay.metadata.scenario_id}"
        )
        config_rows = []
        for config in selected_replay.fault_config:
            config_rows.append(config)
        if config_rows:
            st.dataframe(pd.DataFrame(config_rows), height=260)

        model_path = ROOT / "reports" / "phase6_dynamic_fault_diagnosis" / "dynamic_fault_diagnosis.joblib"
        if model_path.is_file():
            try:
                import joblib
                artifact = joblib.load(model_path)
                from dynamic_flight.dynamic_fault_diagnosis import build_dynamic_dataset
                replay_dataset = build_dynamic_dataset(
                    selected_replay.sensor_frames,
                    selected_replay.metadata.session_id,
                    selected_replay.metadata.session_id,
                    selected_replay.metadata.aircraft_model_id,
                )
                features = replay_dataset[
                    artifact["features"]
                ]
                replay_dataset["predicted_fault_active"] = artifact["models"][
                    "fault_detection"
                ].predict(features)
                replay_dataset["predicted_sensor"] = artifact["models"][
                    "sensor_identification"
                ].predict(features)
                replay_dataset["predicted_fault_type"] = artifact["models"][
                    "fault_type"
                ].predict(features)
                section("ML DYNAMIC DIAGNOSIS")
                st.dataframe(
                    replay_dataset[
                        [
                            "timestamp",
                            "sensor_id",
                            "ground_truth",
                            "sensor_value",
                            "missing_indicator",
                            "predicted_fault_active",
                            "predicted_sensor",
                            "predicted_fault_type",
                        ]
                    ].tail(300),
                    height=300,
                )
                st.caption(
                    "Simulated JSBSim dynamic diagnosis. "
                    "Predictions are held-out trained prototype outputs "
                    "and are not real aircraft sensor diagnosis."
                )
            except Exception as exc:
                st.error(f"Dynamic diagnosis could not be loaded: {exc}")
        st.caption(
            "Fault outputs are synthetic and are not real aircraft sensor data."
        )
    else:
        st.info(
            "No dynamic fault sessions yet. Create one in Sensor Monitor."
        )
    fault_accuracy = summary.get("fault_accuracy")
    sensor_accuracy = summary.get("sensor_accuracy")
    a, b = st.columns(2)
    with a: metric("Fault stable accuracy", fmt_pct(fault_accuracy), "V3 stable test records")
    with b: metric("Sensor stable accuracy", fmt_pct(sensor_accuracy), "V3 stable test records")
    st.warning(
        f"Transition performance: fault accuracy {fmt_pct(fault_transition.get('accuracy'))}, "
        f"fault macro F1 {fault_transition.get('macro_f1', float('nan')):.4f}; "
        f"sensor accuracy {fmt_pct(sensor_transition.get('accuracy'))}. "
        f"Fault onset accuracy is {fmt_pct(fault_onset.get('accuracy'))}. "
        "Stable-state results do not represent real-time onset detection."
    )
    tab_fault, tab_sensor, tab_matrix = st.tabs(["Fault type", "Sensor identification", "Confusion matrices"])
    with tab_fault:
        section("FAULT CLASSIFICATION REPORT")
        show_metric_report(summary.get("fault_report", {}), "Fault")
        st.caption("Class-level metrics below describe stable test records. Review transition performance separately.")
    with tab_sensor:
        section("SENSOR CLASSIFICATION REPORT")
        show_metric_report(summary.get("sensor_report", {}), "Sensor")
    with tab_matrix:
        matrix_periods = {
            "Stable test": "stable",
            "Transition test": "transition",
            "Fault onset": "fault_onset",
            "Fault clearance": "fault_clearance",
        }
        selected_period = st.selectbox(
            "Evaluation period",
            list(matrix_periods.keys()),
            key="v3_matrix_period"
        )
        period_key = matrix_periods[selected_period]

        st.caption(
            "These confusion matrices use the V3 test predictions. "
            "Stable and transition periods are evaluated separately."
        )

        left, right = st.columns(2)
        with left:
            section("FAULT CONFUSION MATRIX")
            show_confusion_csv(
                V3_REPORT_DIR / f"fault_{period_key}_confusion_matrix.csv",
                "Fault"
            )
        with right:
            section("SENSOR CONFUSION MATRIX")
            show_confusion_csv(
                V3_REPORT_DIR / f"sensor_{period_key}_confusion_matrix.csv",
                "Sensor"
            )
    st.warning("Interpretation: accuracy alone does not describe performance across imbalanced classes. Review precision, recall, and F1-score for each class before drawing conclusions.")

elif page == "Research Results":
    hero(
        "Research Data Explorer",
        "Explore the datasets used by AEROTRUST. Preview the records, understand their source, and download a CSV file for further analysis."
    )

    st.info(
        "How to use this page: 1. Choose a dataset. "
        "2. Review its information and preview. "
        "3. Download the CSV if you need the complete file."
    )

    sources = {
        "C-130 baseline": baseline_path,
        "Initialized baseline": initialized_path,
        "Synthetic fault dataset": fault_df_path,
    }

    descriptions = {
        "C-130 baseline": (
            "Original baseline records from the C-130 simulation. "
            "Use this dataset to inspect the starting aircraft measurements."
        ),
        "Initialized baseline": (
            "Prepared baseline records used as the starting point "
            "for the sensor-fault experiments."
        ),
        "Synthetic fault dataset": (
            "Software-generated sensor records containing simulated "
            "fault conditions. These are experimental data, not real-flight measurements."
        ),
    }

    available = {
        name: file_path
        for name, file_path in sources.items()
        if file_path.exists()
    }

    if not available:
        st.error(
            "No project CSV files were found. "
            "Check the project's data and reports folders."
        )
    else:
        selected_name = st.selectbox(
            "Step 1 — Choose a dataset",
            list(available.keys()),
            help="Select the dataset you want to inspect.",
        )

        selected_path = available[selected_name]

        st.markdown("### Dataset information")
        st.write(descriptions[selected_name])
        st.caption(f"File location: {selected_path.relative_to(ROOT)}")

        data = load_csv(str(selected_path), nrows=10000)

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Preview records", f"{len(data):,}")
        with col2:
            st.metric("Available columns", f"{len(data.columns):,}")

        st.caption(
            "The preview displays up to 10,000 records to keep the dashboard responsive. "
            "The downloaded CSV contains the complete source file."
        )

        st.markdown("### Step 2 — Preview the data")
        st.dataframe(
            data.head(300),
            use_container_width=True,
            hide_index=True,
        )

        st.markdown("### Step 3 — Download the dataset")
        try:
            with selected_path.open("rb") as file_handle:
                st.download_button(
                    "Download complete CSV",
                    file_handle,
                    file_name=selected_path.name,
                    mime="text/csv",
                    help="Download the complete dataset to your computer.",
                    type="primary",
                )
        except OSError as exc:
            st.error(f"Could not read the selected file: {exc}")

        if selected_name == "Synthetic fault dataset":
            st.warning(
                "Research note: this dataset contains software-injected "
                "sensor faults. It does not represent measurements from a real aircraft."
            )
            st.caption(
                "The V3 experiment contains 96,000 records across 192 simulation runs. "
                "The on-screen preview is limited to 10,000 records."
            )

elif page == "About & Limitations":
    hero(
        "AEROTRUST Research Scope & Limitations",
        "A transparent overview of the current AEROTRUST research prototype."
    )

    section("WHAT THIS PROJECT CONTAINS")
    st.markdown("""
    - A C-130H-derived JSBSim development model.
    - A near-static, unpowered initialized baseline dataset.
    - Software-generated synthetic sensor-fault records.
    - Machine-learning classification for fault type and faulty sensor.
    - A separate 3D aircraft viewer.
    - Research dashboards for inspecting data and evaluation results.
    """)

    section("CURRENT V3 EXPERIMENT RESULTS")
    st.markdown("""
    The V3 experiment contains 96,000 synthetic records across 192 independent runs.
    Results below describe stable test periods, not general real-time detection.
    """)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Fault classification", "85.56%", help="Stable test accuracy")
        st.metric("Fault macro F1-score", "0.8378")
    with col2:
        st.metric("Sensor identification", "93.45%", help="Stable test accuracy")
        st.metric("Sensor macro F1-score", "0.9458")

    section("FAULT TRANSITION PERFORMANCE")
    st.warning(
        "Fault onset detection remains weak. Transition accuracy is 49.49%, "
        "with a macro F1-score of 0.1714. Stable-state accuracy must not be "
        "interpreted as real-time fault-detection performance."
    )
    st.markdown("""
    - Fault transition accuracy: 49.49%.
    - Fault transition macro F1-score: 0.1714.
    - Fault onset accuracy: 6.06%.
    - Sensor transition accuracy: 45.56%.
    - Sensor onset accuracy: 31.72%.
    """)

    section("IMPORTANT LIMITATIONS")
    st.warning(
        "The baseline is near-static and unpowered. Faults are software-injected "
        "synthetic signals. These results do not establish performance on real "
        "aircraft telemetry and must not be used for flight operations, "
        "maintenance decisions, or safety certification."
    )
    st.markdown("""
    - The C-130 model is a development model, not a flight-validated aircraft.
    - JSBSim 1.3.3 is available in the primary .venv312 Python 3.12 environment.
      Live execution is limited to the tested C-130H-derived development model.
    - The 3D viewer applies bounded JSBSim telemetry or recorded-session replay.
      Exact GLB-axis calibration and visual movement remain manually unverified.
    - Aircraft assets and animations do not prove aerodynamic accuracy.
    - Real-world validation is required before operational claims can be made.
    """)

    section("PROJECT FILE LOCATIONS")
    st.code(
        "data/c130_baseline_initialized.csv\n"
        "reports/sensor_fault_experiment_v3/experiment_summary.json\n"
        "reports/sensor_fault_experiment_v3_all_features/experiment_summary.json\n"
        "assets/c130.glb\n"
        "dynamic_flight/scenarios_v1.json",
        language="text"
    )

st.markdown("---")
st.caption("AEROTRUST | Research prototype | C-130 | JSBSim | Synthetic sensor-fault analysis")


