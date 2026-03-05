"""
app.py  ·  Nifty 50 Relative Valuation Dashboard
The Mountain Path – World of Finance  |  Prof. V. Ravichandran

Run:  streamlit run app.py
Deps: pip install streamlit yfinance pandas numpy plotly
"""

import time
from datetime import datetime

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import yfinance as yf
from plotly.subplots import make_subplots

from nifty50_data import EXTRA_YF, MULTIPLES, NIFTY50_STOCKS, SECTORS

# ══════════════════════════════════════════════════════════════════
#  PAGE CONFIG
# ══════════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="Nifty 50 · Relative Valuation",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ══════════════════════════════════════════════════════════════════
#  DESIGN TOKENS  (Mountain Path palette)
# ══════════════════════════════════════════════════════════════════
C = {
    "dark":   "#0a1628",
    "navy":   "#003366",
    "mid":    "#004d80",
    "card":   "#0d1f3c",
    "card2":  "#112240",
    "gold":   "#FFD700",
    "lblue":  "#ADD8E6",
    "txt":    "#e6f1ff",
    "muted":  "#8892b0",
    "green":  "#2ecc71",
    "red":    "#ff6b6b",
    "amber":  "#f39c12",
    "border": "#1a3a5c",
}

# ══════════════════════════════════════════════════════════════════
#  GLOBAL CSS
# ══════════════════════════════════════════════════════════════════
st.html(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=DM+Sans:wght@300;400;500;600&family=JetBrains+Mono:wght@400;600&display=swap');

/* ── Base ───────────────────────────────── */
html, body, [class*="css"] {{
    font-family: 'DM Sans', sans-serif;
    background: {C["dark"]};
    color: {C["txt"]};
}}
#MainMenu, footer, header {{ visibility: hidden; }}
.block-container {{ padding-top: 1rem; padding-bottom: 2rem; max-width: 1700px; }}
* {{ box-sizing: border-box; }}

/* ── Sidebar ────────────────────────────── */
section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, {C["navy"]} 0%, #001428 100%);
    border-right: 1px solid {C["border"]};
}}
section[data-testid="stSidebar"] * {{ color: {C["txt"]} !important; }}

/* ── Sidebar labels ─────────────────────── */
.sb-label {{
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: {C["gold"]};
    margin: 18px 0 6px 0;
    -webkit-text-fill-color: {C["gold"]};
}}

/* ── Hero ───────────────────────────────── */
.hero {{
    background: linear-gradient(115deg, {C["navy"]} 0%, {C["mid"]} 55%, #005a8e 100%);
    border: 1px solid {C["gold"]}30;
    border-radius: 14px;
    padding: 26px 36px 22px;
    margin-bottom: 20px;
    position: relative;
    overflow: hidden;
}}
.hero::before {{
    content: '◈';
    position: absolute; right: 28px; top: 50%;
    transform: translateY(-50%);
    font-size: 7rem; color: {C["gold"]}0d;
    font-family: 'Cormorant Garamond', serif;
    pointer-events: none;
}}
.hero-title {{
    font-family: 'Cormorant Garamond', serif;
    font-size: 2rem; font-weight: 700;
    color: {C["gold"]}; margin: 0 0 4px;
    letter-spacing: 0.02em;
    -webkit-text-fill-color: {C["gold"]};
}}
.hero-sub {{
    font-size: 0.85rem; color: {C["lblue"]};
    margin: 0 0 12px; line-height: 1.6;
}}
.badge {{
    display: inline-block;
    background: {C["gold"]}18;
    border: 1px solid {C["gold"]}40;
    color: {C["gold"]};
    padding: 3px 11px; border-radius: 20px;
    font-size: 0.7rem; font-weight: 600;
    letter-spacing: 0.05em; margin-right: 6px;
    -webkit-text-fill-color: {C["gold"]};
}}

/* ── Metric card ────────────────────────── */
.mcard {{
    background: linear-gradient(135deg, {C["card"]}, {C["card2"]});
    border: 1px solid {C["border"]};
    border-radius: 12px;
    padding: 16px 20px;
    position: relative; overflow: hidden;
}}
.mcard::after {{
    content: '';
    position: absolute; top: 0; left: 0; right: 0; height: 2px;
    background: linear-gradient(90deg, {C["gold"]}, {C["lblue"]});
    border-radius: 12px 12px 0 0;
}}
.mcard-label {{
    font-size: 0.65rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 0.1em;
    color: {C["muted"]}; margin-bottom: 6px;
}}
.mcard-value {{
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.9rem; font-weight: 700;
    color: {C["gold"]}; line-height: 1;
    -webkit-text-fill-color: {C["gold"]};
}}
.mcard-sub {{
    font-size: 0.72rem; color: {C["lblue"]};
    margin-top: 5px;
}}

/* ── Section header ─────────────────────── */
.sec-hdr {{
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.2rem; font-weight: 700;
    color: {C["gold"]}; border-bottom: 1px solid {C["border"]};
    padding-bottom: 8px; margin: 20px 0 14px;
    -webkit-text-fill-color: {C["gold"]};
}}

/* ── Signal pill ────────────────────────── */
.pill-cheap {{ background:{C["green"]}22; color:#5cdd7a; border:1px solid {C["green"]}44;
               padding:2px 9px; border-radius:4px; font-size:0.7rem; font-weight:700; }}
.pill-fair  {{ background:{C["amber"]}22; color:#f8c45a; border:1px solid {C["amber"]}44;
               padding:2px 9px; border-radius:4px; font-size:0.7rem; font-weight:700; }}
.pill-exp   {{ background:{C["red"]}22;   color:#ff7070; border:1px solid {C["red"]}44;
               padding:2px 9px; border-radius:4px; font-size:0.7rem; font-weight:700; }}

/* ── Tabs ───────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {{
    background: {C["card"]}; border-radius: 10px 10px 0 0;
    gap: 2px; padding: 6px 6px 0;
    border-bottom: 1px solid {C["border"]};
}}
.stTabs [data-baseweb="tab"] {{
    color: {C["muted"]} !important;
    font-weight: 600; font-size: 0.82rem;
    border-radius: 6px 6px 0 0; padding: 8px 18px;
    background: transparent !important;
}}
.stTabs [aria-selected="true"] {{
    background: {C["mid"]} !important;
    color: {C["gold"]} !important;
    border-bottom: 2px solid {C["gold"]} !important;
}}

/* ── Disclaimer ─────────────────────────── */
.disclaimer {{
    background: #0d1a0d; border: 1px solid #1e3a1e;
    border-radius: 8px; padding: 10px 16px;
    font-size: 0.72rem; color: #7fc47f; margin-top: 12px;
    line-height: 1.6;
}}

/* ── Footer ─────────────────────────────── */
.mp-footer {{
    text-align: center; padding: 18px;
    border-top: 1px solid {C["border"]}; margin-top: 28px;
    font-size: 0.75rem; color: {C["muted"]};
}}
.mp-footer a {{ color: {C["gold"]}; text-decoration: none; }}
.mp-footer a:hover {{ text-decoration: underline; }}

/* ── Dataframe contrast fixes ───────── */
[data-testid="stDataFrame"] * {{
    font-size: 0.82rem !important;
}}
/* Streamlit widget labels */
.stSelectbox label, .stMultiSelect label, 
.stSlider label, .stCheckbox label,
.stRadio label {{
    color: {C["txt"]} !important;
    font-weight: 500;
}}
/* Streamlit button text */
.stButton > button {{
    color: {C["txt"]} !important;
    background: {C["mid"]} !important;
    border: 1px solid {C["gold"]}44 !important;
    font-weight: 600;
}}
.stButton > button:hover {{
    background: {C["navy"]} !important;
    border-color: {C["gold"]} !important;
    color: {C["gold"]} !important;
}}
/* Download button */
.stDownloadButton > button {{
    color: {C["gold"]} !important;
    background: rgba(255,215,0,0.1) !important;
    border: 1px solid {C["gold"]}55 !important;
    font-weight: 600;
}}
/* Spinner text */
.stSpinner p {{
    color: {C["lblue"]} !important;
}}
/* Select box and multiselect styling */
.stSelectbox [data-baseweb="select"] * {{
    color: {C["txt"]} !important;
    background: {C["card"]} !important;
}}
/* Tab content area bg */
.stTabs [data-baseweb="tab-panel"] {{
    background: {C["dark"]};
    padding-top: 8px;
}}
/* Error and warning messages */
.stAlert {{
    color: {C["txt"]} !important;
}}
</style>
""")

# ══════════════════════════════════════════════════════════════════
#  DATA LAYER
# ══════════════════════════════════════════════════════════════════

@st.cache_data(ttl=900, show_spinner=False)
def fetch_all(tickers: tuple) -> pd.DataFrame:
    """Fetch valuation multiples + fundamentals for every ticker via yfinance."""
    rows = []
    for tkr in tickers:
        try:
            info = yf.Ticker(tkr).info
            master = NIFTY50_STOCKS.get(tkr, {})
            row = {
                "Ticker":   tkr.replace(".NS", ""),
                "Name":     master.get("name",     info.get("shortName", tkr)),
                "Sector":   master.get("sector",   info.get("sector", "Unknown")),
                "Industry": master.get("industry", info.get("industry", "Unknown")),
            }
            # Multiples
            for key, meta in MULTIPLES.items():
                val = info.get(meta["yf_key"])
                if key == "Div Yield" and val is not None:
                    val = round(val * 100, 2)
                elif val is not None:
                    val = round(float(val), 2)
                row[key] = val
            # Extra fundamentals
            for yf_key, col in EXTRA_YF.items():
                val = info.get(yf_key)
                if col in ("ROE", "ROA", "Gross Margin", "Op Margin",
                           "Rev Growth", "EPS Growth", "52W Chg") and val is not None:
                    val = round(float(val) * 100, 2)
                elif col == "MCap_raw" and val is not None:
                    val = round(float(val) / 1e7, 0)   # → INR Crores
                elif val is not None and isinstance(val, (int, float)):
                    val = round(float(val), 2)
                row[col] = val
            rows.append(row)
            time.sleep(0.12)
        except Exception:
            pass
    return pd.DataFrame(rows)


@st.cache_data(ttl=900, show_spinner=False)
def fetch_hist(ticker: str, period: str) -> pd.DataFrame:
    return yf.download(ticker, period=period, progress=False, auto_adjust=True)


@st.cache_data(ttl=900, show_spinner=False)
def fetch_nifty(period: str) -> pd.DataFrame:
    return yf.download("^NSEI", period=period, progress=False, auto_adjust=True)


# ══════════════════════════════════════════════════════════════════
#  HELPERS
# ══════════════════════════════════════════════════════════════════

def fmt_mcap(v):
    if v is None or pd.isna(v):
        return "–"
    if v >= 1_00_000:
        return f"₹{v/1_00_000:.1f}L Cr"
    if v >= 1_000:
        return f"₹{v/1_000:.0f}K Cr"
    return f"₹{v:.0f} Cr"


def z_score_within_sector(df: pd.DataFrame, cols: list) -> pd.DataFrame:
    df2 = df.copy()
    for col in cols:
        for sec in df2["Sector"].unique():
            mask = df2["Sector"] == sec
            s = df2.loc[mask, col]
            if s.std(ddof=0) > 0:
                df2.loc[mask, col] = ((s - s.mean()) / s.std(ddof=0)).round(2)
            else:
                df2.loc[mask, col] = 0.0
    return df2


def signal(pe, pb, ev):
    vals = [v for v in [pe, pb, ev] if v and not pd.isna(v)]
    if not vals:
        return "–", C["muted"]
    avg = np.mean(vals)
    if avg < 15:  return "CHEAP",     C["green"]
    if avg < 35:  return "FAIR",      C["amber"]
    return              "EXPENSIVE",  C["red"]


def plotly_base():
    return dict(
        plot_bgcolor=C["card2"], paper_bgcolor=C["navy"],
        font=dict(family="DM Sans", color=C["txt"]),
        margin=dict(l=10, r=10, t=50, b=10),
    )


# ══════════════════════════════════════════════════════════════════
#  SIDEBAR
# ══════════════════════════════════════════════════════════════════
with st.sidebar:
    st.html(f"""
    <div style='text-align:center;padding:14px 0 22px;'>
        <div style='font-family:"Cormorant Garamond",serif;font-size:1.15rem;
                    font-weight:700;color:{C["gold"]};-webkit-text-fill-color:{C["gold"]};'>
            ◈ THE MOUNTAIN PATH
        </div>
        <div style='font-size:0.68rem;color:#a8b0c5;letter-spacing:0.1em;
                    text-transform:uppercase;margin-top:3px;'>
            World of Finance
        </div>
    </div>
    <hr style='border-color:{C["border"]};margin:0 0 8px;'>
    """)

    st.html(f"<div class='sb-label'>🏭 Sector Filter</div>")
    sector_opts = ["All Sectors"] + SECTORS
    sel_sector = st.selectbox("sector", sector_opts, label_visibility="collapsed")

    st.html(f"<div class='sb-label'>📊 Multiples to Show</div>")
    sel_multiples = st.multiselect(
        "multiples", list(MULTIPLES.keys()),
        default=["P/E", "Fwd P/E", "P/B", "EV/EBITDA", "Div Yield"],
        label_visibility="collapsed",
    )
    if not sel_multiples:
        sel_multiples = ["P/E"]

    st.html(f"<div class='sb-label'>💰 Market Cap Filter</div>")
    mcap_opts = ["All Companies", "Large Cap (>₹50K Cr)", "Very Large (>₹1L Cr)", "Top 15 by MCap"]
    sel_mcap = st.selectbox("mcap", mcap_opts, label_visibility="collapsed")

    st.html(f"<div class='sb-label'>📅 Price Chart Period</div>")
    period_map = {"1M": "1mo", "3M": "3mo", "6M": "6mo", "1Y": "1y", "2Y": "2y", "5Y": "5y"}
    sel_period = st.selectbox("period", list(period_map.keys()), index=3, label_visibility="collapsed")
    period = period_map[sel_period]

    st.html(f"<div class='sb-label'>🎨 Heatmap Basis</div>")
    hmap_mode = st.radio(
        "hmap", ["Raw Values", "Z-Score (within Sector)"],
        label_visibility="collapsed", index=1,
    )

    st.markdown("---")
    if st.button("🔄  Refresh Live Data", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

    st.html(f"""
    <div style='font-size:0.67rem;color:#a8b5cc;margin-top:14px;line-height:1.8;'>
        📡 Source: Yahoo Finance (yfinance)<br>
        ⏱ Cache TTL: 15 minutes<br>
        🗓 Build: {datetime.now().strftime("%d %b %Y")}
    </div>
    """)

# ══════════════════════════════════════════════════════════════════
#  HERO HEADER
# ══════════════════════════════════════════════════════════════════
st.html(f"""
<div class="hero">
  <p class="hero-title">Nifty 50 · Relative Valuation Dashboard</p>
  <p class="hero-sub">
    Live valuation multiples for all Nifty 50 constituents — P/E · Forward P/E · P/B ·
    EV/EBITDA · EV/Revenue · P/S · Dividend Yield · PEG.<br>
    Sector heatmaps, bubble charts, peer rankings and price charts — all in one place.
  </p>
  <span class="badge">📡 Live Data</span>
  <span class="badge">🏦 Prof. V. Ravichandran</span>
  <span class="badge">⏱ 15-min Cache</span>
  <span class="badge">🇮🇳 NSE · Nifty 50</span>
</div>
""")

# ══════════════════════════════════════════════════════════════════
#  LOAD & FILTER DATA
# ══════════════════════════════════════════════════════════════════
all_tickers = list(NIFTY50_STOCKS.keys())
if sel_sector != "All Sectors":
    all_tickers = [t for t, v in NIFTY50_STOCKS.items() if v["sector"] == sel_sector]

with st.spinner("⏳  Fetching live data from Yahoo Finance …  (first load ~30 s)"):
    df = fetch_all(tuple(all_tickers))

if df.empty:
    st.error("❌ No data retrieved. Check your internet connection and try refreshing.")
    st.stop()

# ── Guarantee critical columns always exist ──────────────────────────────────
for _col in ["MCap_raw", "Price", "ROE", "EPS Growth", "Beta", "D/E", "Book Val"]:
    if _col not in df.columns:
        df[_col] = None

# Market cap filter
if "MCap_raw" in df.columns:
    if sel_mcap == "Large Cap (>₹50K Cr)":
        df = df[df["MCap_raw"].fillna(0) >= 50_000]
    elif sel_mcap == "Very Large (>₹1L Cr)":
        df = df[df["MCap_raw"].fillna(0) >= 1_00_000]
    elif sel_mcap == "Top 15 by MCap":
        df = df.nlargest(15, "MCap_raw")

df = df.reset_index(drop=True)
n = len(df)
NOW = datetime.now().strftime("%d %b %Y  %H:%M IST")

# ══════════════════════════════════════════════════════════════════
#  TOP KPI STRIP
# ══════════════════════════════════════════════════════════════════
k1, k2, k3, k4, k5, k6 = st.columns(6)
def kpi(col, label, val, sub=""):
    with col:
        st.html(f"""
        <div class="mcard">
            <div class="mcard-label">{label}</div>
            <div class="mcard-value">{val}</div>
            <div class="mcard-sub">{sub}</div>
        </div>
        """)

pe_m  = df["P/E"].median() if "P/E" in df.columns else None
pb_m  = df["P/B"].median() if "P/B" in df.columns else None
ev_m  = df["EV/EBITDA"].median() if "EV/EBITDA" in df.columns else None
dy_m  = df["Div Yield"].median() if "Div Yield" in df.columns else None
roe_m = df["ROE"].median() if "ROE" in df.columns else None

kpi(k1, "Stocks Loaded",   str(n),              f"as of {NOW}")
kpi(k2, "Median P/E",      f"{pe_m:.1f}×"  if pd.notna(pe_m)  else "N/A", "Trailing 12M")
kpi(k3, "Median P/B",      f"{pb_m:.1f}×"  if pb_m and pd.notna(pb_m)  else "N/A", "Price / Book")
kpi(k4, "Median EV/EBITDA",f"{ev_m:.1f}×"  if ev_m and pd.notna(ev_m)  else "N/A", "Ent. Value Multiple")
kpi(k5, "Median Div Yield",f"{dy_m:.2f}%"  if dy_m and pd.notna(dy_m)  else "N/A", "Annual Yield")
kpi(k6, "Median ROE",      f"{roe_m:.1f}%" if roe_m and pd.notna(roe_m) else "N/A", "Return on Equity")

st.markdown("<br>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
#  TABS
# ══════════════════════════════════════════════════════════════════
tab_names = [
    "📋 Valuation Table",
    "📊 Bubble Chart",
    "🏭 Sector Medians",
    "🔥 Heatmap",
    "🏆 Rankings",
    "📈 Price Chart",
    "ℹ️ Multiples Guide",
]
tabs = st.tabs(tab_names)

# ──────────────────────────────────────────────────────────────────
# TAB 1 · VALUATION TABLE
# ──────────────────────────────────────────────────────────────────
with tabs[0]:
    st.html(f"<div class='sec-hdr'>📋 Live Valuation Multiples — {n} Stocks</div>")

    # Build display dataframe
    base_cols = [c for c in ["Ticker", "Name", "Sector", "Industry", "Price", "MCap_raw"] if c in df.columns]
    mult_cols = [m for m in sel_multiples if m in df.columns]
    extra_show = [c for c in ["ROE", "EPS Growth", "Beta", "D/E"] if c in df.columns]
    show_cols = base_cols + mult_cols + extra_show
    show_cols = [c for c in show_cols if c in df.columns]

    df_show = df[show_cols].copy()
    if "MCap_raw" in df_show.columns:
        df_show["MCap_raw"] = df_show["MCap_raw"].apply(fmt_mcap)
        df_show = df_show.rename(columns={"MCap_raw": "Market Cap"})

    c_sort, c_dir = st.columns([3, 1])
    sort_options = [c for c in df_show.columns if c not in ("Ticker", "Name", "Sector", "Industry", "Market Cap")]
    with c_sort:
        sort_by = st.selectbox("Sort by", sort_options, key="tbl_sort")
    with c_dir:
        asc = st.checkbox("↑ Ascending", value=True, key="tbl_asc")

    if sort_by in df_show.columns:
        df_show = df_show.sort_values(sort_by, ascending=asc, na_position="last")

    st.dataframe(df_show.reset_index(drop=True), use_container_width=True, height=500)

    csv = df_show.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇ Download as CSV",
        csv,
        f"nifty50_valuation_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
        "text/csv",
    )

# ──────────────────────────────────────────────────────────────────
# TAB 2 · BUBBLE CHART
# ──────────────────────────────────────────────────────────────────
with tabs[1]:
    st.html(f"<div class='sec-hdr'>📊 Valuation Scatter — Bubble = Market Cap</div>")

    num_cols = [m for m in MULTIPLES if m in df.columns and df[m].notna().sum() > 3]
    c1, c2, c3 = st.columns(3)
    with c1:
        x_col = st.selectbox("X-Axis", num_cols, index=0, key="bub_x")
    with c2:
        y_col = st.selectbox("Y-Axis", num_cols,
                             index=min(2, len(num_cols)-1), key="bub_y")
    with c3:
        color_by = st.selectbox("Colour by", ["Sector", "Industry"], key="bub_col")

    # Guard: only include MCap_raw in subset if it has any real values
    _bub_subset = [x_col, y_col]
    if "MCap_raw" in df.columns and df["MCap_raw"].notna().any():
        _bub_subset.append("MCap_raw")
    df_bub = df.dropna(subset=_bub_subset).copy()
    if "MCap_raw" not in df_bub.columns or df_bub["MCap_raw"].isna().all():
        df_bub["MCap_raw"] = 1000   # fallback uniform size
    x_99 = df_bub[x_col].quantile(0.99)
    y_99 = df_bub[y_col].quantile(0.99)
    df_bub = df_bub[(df_bub[x_col] <= x_99) & (df_bub[y_col] <= y_99)]

    if not df_bub.empty:
        hover_extra = {m: ":.2f" for m in ["P/E", "P/B", "EV/EBITDA"] if m in df_bub.columns}
        hover_extra["MCap_raw"] = ":,.0f"

        fig = px.scatter(
            df_bub, x=x_col, y=y_col,
            size="MCap_raw", color=color_by,
            hover_name="Name",
            hover_data={"Ticker": True, **hover_extra, **(({"Price": ":,.1f"} if "Price" in df_bub.columns else {}))},
            text="Ticker",
            size_max=70,
            template="plotly_dark",
        )
        fig.update_traces(
            textfont=dict(size=10, color=C["txt"]),
            textposition="top center",
            marker=dict(opacity=0.82, line=dict(width=1, color=C["dark"])),
        )
        xm, ym = df_bub[x_col].median(), df_bub[y_col].median()
        fig.add_vline(x=xm, line_dash="dot", line_color=C["gold"], opacity=0.7,
                      annotation_text=f"Med {x_col}={xm:.1f}",
                      annotation_font=dict(color=C["gold"], size=11))
        fig.add_hline(y=ym, line_dash="dot", line_color=C["lblue"], opacity=0.7,
                      annotation_text=f"Med {y_col}={ym:.1f}",
                      annotation_font=dict(color=C["lblue"], size=11))
        fig.update_layout(
            **plotly_base(), height=600,
            xaxis=dict(gridcolor=C["border"], title=dict(text=MULTIPLES[x_col]["label"])),
            yaxis=dict(gridcolor=C["border"], title=dict(text=MULTIPLES[y_col]["label"])),
            legend=dict(bgcolor="rgba(13,31,60,0.67)", bordercolor=C["border"], font=dict(size=10)),
            title=dict(text=f"{MULTIPLES[x_col]['label']} vs {MULTIPLES[y_col]['label']}  ·  bubble = Market Cap",
                       font=dict(family="Cormorant Garamond", size=16, color=C["gold"])),
        )
        st.plotly_chart(fig, use_container_width=True)
        st.html(f"""
        <div style='font-size:0.78rem;color:{C["muted"]};text-align:center;padding:4px 0;'>
            📍 <span style='color:{C["green"]};'>Bottom-left quadrant</span> = below both medians (relatively cheap) &nbsp;|&nbsp;
            <span style='color:{C["red"]};'>Top-right quadrant</span> = above both medians (premium valuation)
        </div>""")

# ──────────────────────────────────────────────────────────────────
# TAB 3 · SECTOR MEDIANS
# ──────────────────────────────────────────────────────────────────
with tabs[2]:
    st.html("<div class='sec-hdr'>🏭 Sector Median Valuation Multiples</div>")

    sec_cols = [m for m in ["P/E", "Fwd P/E", "P/B", "EV/EBITDA", "Div Yield", "ROE"]
                if m in df.columns and df[m].notna().sum() > 1]
    df_sec = df.groupby("Sector")[sec_cols].median().round(2).reset_index()
    df_sec = df_sec.dropna(thresh=3).sort_values("P/E", ascending=True, na_position="last")

    if not df_sec.empty:
        bar_cols = [c for c in ["P/E", "P/B", "EV/EBITDA"] if c in df_sec.columns]
        pal = [C["gold"], C["lblue"], C["green"], C["amber"], C["red"]]

        fig_sec = go.Figure()
        for i, col in enumerate(bar_cols):
            valid = df_sec[col].notna()
            fig_sec.add_trace(go.Bar(
                name=col, x=df_sec.loc[valid, "Sector"], y=df_sec.loc[valid, col],
                marker_color=pal[i % len(pal)], opacity=0.87,
                text=[f"{v:.1f}" for v in df_sec.loc[valid, col]],
                textposition="outside", textfont=dict(size=10, color=C["txt"]),
            ))
        fig_sec.update_layout(
            barmode="group", **plotly_base(), height=420,
            xaxis=dict(gridcolor=C["border"], tickfont=dict(size=10)),
            yaxis=dict(gridcolor=C["border"], title="Multiple (×)"),
            legend=dict(bgcolor="rgba(13,31,60,0.73)", bordercolor=C["border"]),
            title=dict(text="Sector Median Multiples (sorted by P/E)",
                       font=dict(family="Cormorant Garamond", size=15, color=C["gold"])),
        )
        st.plotly_chart(fig_sec, use_container_width=True)

        st.html("<div style='color:#ADD8E6;font-weight:600;font-size:0.85rem;margin-bottom:8px;'>Full Sector Median Table</div>")
        st.dataframe(df_sec.set_index("Sector"), use_container_width=True)

        if "P/E" in df_sec.columns and df_sec["P/E"].notna().any():
            cheap_s = df_sec.loc[df_sec["P/E"].idxmin(), "Sector"]
            pricey_s = df_sec.loc[df_sec["P/E"].idxmax(), "Sector"]
            cheap_pe = df_sec.loc[df_sec["P/E"].idxmin(), "P/E"]
            pricey_pe = df_sec.loc[df_sec["P/E"].idxmax(), "P/E"]
            ci1, ci2 = st.columns(2)
            with ci1:
                st.html(f"""
                <div class="mcard" style="margin-top:12px;">
                    <div class="mcard-label">🟢 Cheapest Sector by P/E</div>
                    <div class="mcard-value" style="font-size:1.4rem;">{cheap_s}</div>
                    <div class="mcard-sub">Median P/E: {cheap_pe:.1f}×</div>
                </div>""")
            with ci2:
                st.html(f"""
                <div class="mcard" style="margin-top:12px;">
                    <div class="mcard-label">🔴 Priciest Sector by P/E</div>
                    <div class="mcard-value" style="font-size:1.4rem;color:#ff6b6b;-webkit-text-fill-color:#ff6b6b;">{pricey_s}</div>
                    <div class="mcard-sub">Median P/E: {pricey_pe:.1f}×</div>
                </div>""")

# ──────────────────────────────────────────────────────────────────
# TAB 4 · HEATMAP
# ──────────────────────────────────────────────────────────────────
with tabs[3]:
    st.html("<div class='sec-hdr'>🔥 Relative Valuation Heatmap</div>")

    heat_cols = [m for m in ["P/E", "Fwd P/E", "P/B", "EV/EBITDA", "EV/Rev", "P/S", "Div Yield"]
                 if m in df.columns]

    df_h = df[["Ticker", "Name", "Sector"] + heat_cols].dropna(thresh=4).copy()
    df_h = df_h.sort_values("Sector")

    if not df_h.empty:
        labels = df_h.apply(lambda r: f"{r['Ticker']}<br><span style='font-size:8px'>{r['Sector'][:12]}</span>", axis=1)

        if hmap_mode == "Z-Score (within Sector)":
            df_z = z_score_within_sector(df_h, heat_cols)
            # For Div Yield: higher yield = cheaper → invert sign
            if "Div Yield" in df_z.columns:
                df_z["Div Yield"] = -df_z["Div Yield"]
            z_vals = df_z[heat_cols]
            colorscale = [
                [0.0, "#1a6b3c"], [0.3, "#2ecc71"],
                [0.5, C["card2"]],
                [0.7, "#c0392b"], [1.0, "#5c0a0a"],
            ]
            zmid, zmin, zmax = 0, -3, 3
            title_txt = "Z-Score Heatmap  ·  Green = Cheap vs Sector Peers  ·  Red = Expensive  (within sector)"
        else:
            z_vals = df_h[heat_cols]
            colorscale = [[0.0, "#1a6b3c"], [0.5, C["card2"]], [1.0, "#5c0a0a"]]
            zmid, zmin, zmax = None, None, None
            title_txt = "Raw Multiples Heatmap"

        fig_h = go.Figure(go.Heatmap(
            z=z_vals.values,
            x=heat_cols,
            y=df_h["Ticker"].tolist(),
            colorscale=colorscale,
            zmid=zmid, zmin=zmin, zmax=zmax,
            text=df_h[heat_cols].round(1).values,
            texttemplate="%{text}",
            textfont=dict(size=10, color=C["txt"]),
            hovertemplate="<b>%{y}</b><br>%{x}: %{z:.2f}<extra></extra>",
            colorbar=dict(
                title=dict(text="Z-Score" if "Z" in hmap_mode else "Value",
                           font=dict(color=C["gold"], size=11)),
                tickfont=dict(color=C["txt"]),
                thickness=14,
            ),
        ))
        row_h = max(520, 20 * len(df_h))
        fig_h.update_layout(
            **plotly_base(),
            height=row_h,
            xaxis=dict(side="top", tickfont=dict(size=11, color=C["gold"])),
            yaxis=dict(tickfont=dict(size=9), autorange="reversed"),
            title=dict(text=title_txt,
                       font=dict(family="Cormorant Garamond", size=14, color=C["gold"])),
        )
        st.plotly_chart(fig_h, use_container_width=True)

        if "Z" in hmap_mode:
            st.html(f"""
            <div style='font-size:0.77rem;color:{C["muted"]};line-height:1.7;'>
                Z-score is computed <em>within each sector peer group</em>.
                &minus;1.5 = trades 1.5σ <span style='color:{C["green"]};'>below</span> sector median → relatively cheap.
                +1.5 = trades 1.5σ <span style='color:{C["red"]};'>above</span> sector median → relatively expensive.
            </div>""")

# ──────────────────────────────────────────────────────────────────
# TAB 5 · RANKINGS
# ──────────────────────────────────────────────────────────────────
with tabs[4]:
    st.html("<div class='sec-hdr'>🏆 Stock Rankings by Selected Multiple</div>")

    rank_opts = [m for m in list(MULTIPLES.keys()) + ["ROE", "EPS Growth", "Beta"]
                 if m in df.columns and df[m].notna().sum() > 2]
    rc1, rc2 = st.columns([3, 1])
    with rc1:
        rank_by = st.selectbox("Rank by", rank_opts, key="rank_sel")
    with rc2:
        top_n = st.slider("Top / Bottom N", 5, 20, 10, key="rank_n")

    good_low = MULTIPLES.get(rank_by, {}).get("good_low", True)
    if rank_by in ("ROE", "EPS Growth"):
        good_low = False

    _rk_cols = [c for c in ["Ticker", "Name", "Sector", "Price", "MCap_raw", rank_by] if c in df.columns]
    df_rk = df[_rk_cols].dropna(subset=[rank_by]).copy()
    if "MCap_raw" in df_rk.columns:
        df_rk["Market Cap"] = df_rk["MCap_raw"].apply(fmt_mcap)
        df_rk = df_rk.drop(columns=["MCap_raw"])
    else:
        df_rk["Market Cap"] = "–"

    top_df = df_rk.nsmallest(top_n, rank_by) if good_low else df_rk.nlargest(top_n, rank_by)
    bot_df = df_rk.nlargest(top_n, rank_by)  if good_low else df_rk.nsmallest(top_n, rank_by)

    lbl_cheap = f"🟢 {'Cheapest' if good_low else 'Top'} {top_n} — Low {rank_by}" if good_low else f"🟢 Top {top_n} — High {rank_by}"
    lbl_exp   = f"🔴 {'Priciest' if good_low else 'Lowest'} {top_n} — High {rank_by}" if good_low else f"🔴 Bottom {top_n} — Low {rank_by}"

    left, right = st.columns(2)
    with left:
        st.html(f"<div style='color:{C['green']};font-weight:700;font-size:0.85rem;margin-bottom:6px;'>{lbl_cheap}</div>")
        st.dataframe(top_df.reset_index(drop=True), use_container_width=True, height=340)
    with right:
        st.html(f"<div style='color:{C['red']};font-weight:700;font-size:0.85rem;margin-bottom:6px;'>{lbl_exp}</div>")
        st.dataframe(bot_df.reset_index(drop=True), use_container_width=True, height=340)

    # Horizontal bar ranking
    n_bar = min(30, len(df_rk))
    df_bar = (df_rk.nsmallest(n_bar, rank_by) if good_low
              else df_rk.nlargest(n_bar, rank_by)).sort_values(rank_by, ascending=not good_low)

    vals = df_bar[rank_by].values
    vmin, vmax = vals.min(), vals.max()
    norm = [(v - vmin) / max(vmax - vmin, 1e-9) for v in vals]
    if good_low:
        bar_colors = [f"rgba({int(255*(1-n))},{int(200*n+55)},{int(40*n)},0.85)" for n in norm]
    else:
        bar_colors = [f"rgba({int(40*n)},{int(200*n+55)},{int(255*(1-n))},0.85)" for n in norm]

    fig_bar = go.Figure(go.Bar(
        x=vals, y=df_bar["Ticker"].tolist(),
        orientation="h",
        marker_color=bar_colors,
        text=[f"{v:.1f}" for v in vals],
        textposition="outside",
        textfont=dict(size=10, color=C["txt"]),
        hovertemplate="<b>%{y}</b><br>" + rank_by + ": %{x:.2f}<extra></extra>",
    ))
    fig_bar.update_layout(
        **plotly_base(), height=max(380, 24 * n_bar),
        xaxis=dict(gridcolor=C["border"], title=dict(text=MULTIPLES.get(rank_by, {}).get("label", rank_by))),
        yaxis=dict(tickfont=dict(size=9)),
        title=dict(text=f"Nifty 50 Ranked by {rank_by}",
                   font=dict(family="Cormorant Garamond", size=15, color=C["gold"])),
    )
    fig_bar.update_layout(margin=dict(l=80, r=60, t=55, b=10))
    st.plotly_chart(fig_bar, use_container_width=True)

# ──────────────────────────────────────────────────────────────────
# TAB 6 · PRICE CHART
# ──────────────────────────────────────────────────────────────────
with tabs[5]:
    st.html("<div class='sec-hdr'>📈 Candlestick Chart · Moving Averages · Relative Performance</div>")

    ticker_opts = {f"{v['name']} ({k.replace('.NS','')})": k for k, v in NIFTY50_STOCKS.items()}
    sel_label = st.selectbox("Select stock", list(ticker_opts.keys()), key="chart_sel")
    sel_tkr = ticker_opts[sel_label]
    sel_name = NIFTY50_STOCKS[sel_tkr]["name"]

    with st.spinner(f"Loading {sel_name} …"):
        hist   = fetch_hist(sel_tkr, period)
        nifty  = fetch_nifty(period)

    if hist.empty:
        st.warning("No price data available for this stock.")
    else:
        close  = hist["Close"].squeeze()
        ma20   = close.rolling(20).mean()
        ma50   = close.rolling(50).mean()
        ma200  = close.rolling(200).mean()
        vol_colors = [C["green"] if c >= o else C["red"]
                      for c, o in zip(hist["Close"].squeeze(), hist["Open"].squeeze())]

        fig_c = make_subplots(rows=2, cols=1, shared_xaxes=True,
                              row_heights=[0.73, 0.27], vertical_spacing=0.03)
        fig_c.add_trace(go.Candlestick(
            x=hist.index,
            open=hist["Open"].squeeze(), high=hist["High"].squeeze(),
            low=hist["Low"].squeeze(),   close=hist["Close"].squeeze(),
            name=sel_name,
            increasing_line_color=C["green"], decreasing_line_color=C["red"],
        ), row=1, col=1)
        fig_c.add_trace(go.Scatter(x=hist.index, y=ma20,  name="MA 20",
                                   line=dict(color=C["gold"],  width=1.2, dash="dot")),  row=1, col=1)
        fig_c.add_trace(go.Scatter(x=hist.index, y=ma50,  name="MA 50",
                                   line=dict(color=C["lblue"], width=1.2, dash="dash")), row=1, col=1)
        fig_c.add_trace(go.Scatter(x=hist.index, y=ma200, name="MA 200",
                                   line=dict(color=C["amber"], width=1.2)),               row=1, col=1)
        fig_c.add_trace(go.Bar(x=hist.index, y=hist["Volume"].squeeze(),
                               name="Volume", marker_color=vol_colors, opacity=0.55), row=2, col=1)
        fig_c.update_layout(
            **plotly_base(), height=540,
            xaxis_rangeslider_visible=False,
            xaxis2=dict(gridcolor=C["border"]),
            yaxis=dict(gridcolor=C["border"]),
            yaxis2=dict(gridcolor=C["border"], title="Volume"),
            legend=dict(bgcolor="rgba(13,31,60,0.73)", bordercolor=C["border"], font=dict(size=10)),
            title=dict(text=f"{sel_name}  ·  {sel_period} Candlestick  +  MA 20/50/200",
                       font=dict(family="Cormorant Garamond", size=15, color=C["gold"])),
        )
        st.plotly_chart(fig_c, use_container_width=True)

        # Relative return vs Nifty 50
        if not nifty.empty:
            nc = nifty["Close"].squeeze()
            common = close.index.intersection(nc.index)
            if len(common) > 1:
                rel_stk  = close[common] / close[common].iloc[0] * 100
                rel_nif  = nc[common]    / nc[common].iloc[0]    * 100
                fig_rel = go.Figure()
                fig_rel.add_trace(go.Scatter(x=rel_stk.index, y=rel_stk.values,
                                             name=sel_name, line=dict(color=C["gold"], width=2)))
                fig_rel.add_trace(go.Scatter(x=rel_nif.index, y=rel_nif.values,
                                             name="Nifty 50", line=dict(color=C["lblue"], width=2, dash="dot")))
                fig_rel.add_hline(y=100, line_dash="dot", line_color=C["muted"], opacity=0.5)
                ret_stk = rel_stk.iloc[-1] - 100
                ret_nif = rel_nif.iloc[-1] - 100
                outperf = ret_stk - ret_nif
                fig_rel.update_layout(
                    **plotly_base(), height=300,
                    xaxis=dict(gridcolor=C["border"]),
                    yaxis=dict(gridcolor=C["border"], title="Indexed (Base = 100)"),
                    legend=dict(bgcolor="rgba(13,31,60,0.73)", bordercolor=C["border"]),
                    title=dict(text=f"Relative Performance  ·  {sel_name} {ret_stk:+.1f}%  vs  Nifty 50 {ret_nif:+.1f}%  →  Alpha {outperf:+.1f}%",
                               font=dict(family="Cormorant Garamond", size=13, color=C["gold"])),
                )
                st.plotly_chart(fig_rel, use_container_width=True)

        # Inline valuation strip for selected stock
        row_data = df[df["Ticker"] == sel_tkr.replace(".NS", "")]
        if not row_data.empty:
            r = row_data.iloc[0]
            sc = st.columns(6)
            pairs = [(k, lbl) for k, lbl in [("P/E","P/E"),("Fwd P/E","Fwd P/E"),("P/B","P/B"),("EV/EBITDA","EV/EBITDA"),("Div Yield","Div Yield %"),("ROE","ROE %")] if k in r.index]
            for col_w, (key, lbl) in zip(sc, pairs):
                v = r.get(key)
                disp = f"{v:.2f}×" if (v and pd.notna(v) and lbl not in ("Div Yield %","ROE %")) else (f"{v:.2f}%" if (v and pd.notna(v)) else "N/A")
                with col_w:
                    st.html(f"""
                    <div class="mcard" style="padding:11px 14px;">
                        <div class="mcard-label" style="font-size:0.6rem;">{lbl}</div>
                        <div class="mcard-value" style="font-size:1.2rem;">{disp}</div>
                    </div>""")

# ──────────────────────────────────────────────────────────────────
# TAB 7 · MULTIPLES GUIDE
# ──────────────────────────────────────────────────────────────────
with tabs[6]:
    st.html("<div class='sec-hdr'>ℹ️ Understanding Relative Valuation Multiples</div>")

    st.html(f"""
    <div style='font-size:0.85rem;color:{C["lblue"]};margin-bottom:18px;line-height:1.7;'>
        Relative valuation compares a company's multiples against <strong>sector peers</strong> and
        the <strong>broader market</strong>. It answers: "Is this stock cheap or expensive
        <em>relative to comparable companies</em>?" It does NOT answer whether the absolute level is
        justified — that requires DCF or Dividend Discount models.
    </div>
    """)

    guide_data = [
        ("P/E Ratio",    "Price ÷ Trailing 12M EPS",           "Earnings",   "P/E < sector median",         "Negative EPS; cyclical distortions", "Banks (use P/B), early-stage cos"),
        ("Forward P/E",  "Price ÷ Next-12M EPS estimate",      "Earnings",   "Fwd P/E < trailing P/E",      "Depends on analyst estimate accuracy", "Fast-growing sectors"),
        ("P/B Ratio",    "Price ÷ Book Value per share",        "Assets",     "P/B < 1 (deep value signal)", "Intangibles not in book value",  "Banks, insurance, asset-heavy cos"),
        ("EV/EBITDA",    "Enterprise Value ÷ EBITDA",           "Cash Flow",  "EV/EBITDA < 8–10×",          "Ignores capex; distorted by D&A",  "M&A, capital-intensive industries"),
        ("EV/Revenue",   "Enterprise Value ÷ Revenue",          "Revenue",    "Low relative to peers",       "Ignores margins completely",       "Loss-making, high-growth cos"),
        ("P/S Ratio",    "Market Cap ÷ Annual Revenue",         "Revenue",    "Low P/S in profitable sector","Does not capture profitability",   "Consumer, retail, FMCG"),
        ("Div Yield",    "Annual Dividend ÷ Price × 100",       "Income",     "High yield vs peers",         "High yield may signal distress",   "PSU, utilities, mature cos"),
        ("PEG Ratio",    "P/E ÷ EPS Growth Rate",              "Growth-adj", "PEG < 1 = undervalued",       "Depends on growth estimate quality", "Growth stocks"),
    ]

    header_row = f"""
    <div style='display:grid;grid-template-columns:1fr 1.6fr 0.8fr 1.4fr 1.4fr 1.2fr;
                gap:1px;background:{C["border"]};border-radius:8px 8px 0 0;overflow:hidden;margin-top:8px;'>
      <div style='background:{C["navy"]};color:{C["gold"]};font-weight:700;font-size:0.72rem;
                  text-transform:uppercase;letter-spacing:.08em;padding:10px 12px;'>Multiple</div>
      <div style='background:{C["navy"]};color:{C["gold"]};font-weight:700;font-size:0.72rem;
                  text-transform:uppercase;letter-spacing:.08em;padding:10px 12px;'>Formula</div>
      <div style='background:{C["navy"]};color:{C["gold"]};font-weight:700;font-size:0.72rem;
                  text-transform:uppercase;letter-spacing:.08em;padding:10px 12px;'>Measures</div>
      <div style='background:{C["navy"]};color:{C["gold"]};font-weight:700;font-size:0.72rem;
                  text-transform:uppercase;letter-spacing:.08em;padding:10px 12px;'>Cheap Signal</div>
      <div style='background:{C["navy"]};color:{C["gold"]};font-weight:700;font-size:0.72rem;
                  text-transform:uppercase;letter-spacing:.08em;padding:10px 12px;'>Limitation</div>
      <div style='background:{C["navy"]};color:{C["gold"]};font-weight:700;font-size:0.72rem;
                  text-transform:uppercase;letter-spacing:.08em;padding:10px 12px;'>Best Used For</div>
    </div>"""

    rows_html = ""
    for i, (mult, formula, measures, cheap, limit, best) in enumerate(guide_data):
        bg = C["card"] if i % 2 == 0 else C["card2"]
        rows_html += f"""
        <div style='display:grid;grid-template-columns:1fr 1.6fr 0.8fr 1.4fr 1.4fr 1.2fr;
                    gap:1px;background:{C["border"]};'>
          <div style='background:{bg};color:{C["gold"]};font-weight:700;font-size:0.82rem;
                      padding:10px 12px;font-family:"Cormorant Garamond",serif;'>{mult}</div>
          <div style='background:{bg};color:{C["lblue"]};font-size:0.78rem;
                      padding:10px 12px;font-family:"JetBrains Mono",monospace;'>{formula}</div>
          <div style='background:{bg};color:{C["txt"]};font-size:0.78rem;padding:10px 12px;'>{measures}</div>
          <div style='background:{bg};color:{C["green"]};font-size:0.78rem;padding:10px 12px;'>{cheap}</div>
          <div style='background:{bg};color:{C["amber"]};font-size:0.78rem;padding:10px 12px;'>{limit}</div>
          <div style='background:{bg};color:{C["muted"]};font-size:0.78rem;padding:10px 12px;'>{best}</div>
        </div>"""

    st.html(header_row + rows_html + f"<div style='height:8px;background:{C['border']};border-radius:0 0 8px 8px;'></div>")

    st.html(f"""
    <div style='margin-top:20px;'>
    <div class="sec-hdr" style="font-size:1rem;">📐 Relative Valuation: Step-by-Step Methodology</div>
    <ol style='font-size:0.83rem;color:{C["txt"]};line-height:2;padding-left:1.5rem;'>
        <li><strong style='color:{C["gold"]};'>Identify peers</strong> — select companies in the same sector and of comparable size</li>
        <li><strong style='color:{C["gold"]};'>Compute multiples</strong> — P/E, P/B, EV/EBITDA for each peer</li>
        <li><strong style='color:{C["gold"]};'>Find central tendency</strong> — median (not mean, to avoid outlier distortion)</li>
        <li><strong style='color:{C["gold"]};'>Compare subject company</strong> — is it above or below the peer median?</li>
        <li><strong style='color:{C["gold"]};'>Adjust for quality</strong> — higher ROE / growth may justify a premium multiple</li>
        <li><strong style='color:{C["gold"]};'>Cross-check with other multiples</strong> — one multiple is never enough</li>
        <li><strong style='color:{C["gold"]};'>Form a view</strong> — cheap + high ROE + improving earnings = buy signal; expensive + deteriorating fundamentals = caution</li>
    </ol>
    </div>
    """)

# ══════════════════════════════════════════════════════════════════
#  DISCLAIMER + FOOTER
# ══════════════════════════════════════════════════════════════════
st.html(f"""
<div class="disclaimer">
  ⚠️ <strong>Disclaimer:</strong> This dashboard is strictly for <strong>educational purposes</strong>.
  Data sourced from Yahoo Finance via yfinance may contain delays or inaccuracies.
  Relative valuation is one input in investment analysis — it does not constitute investment advice.
  Past performance is not indicative of future returns. Please consult a SEBI-registered investment
  advisor before making investment decisions.
</div>

<div class="mp-footer">
  <strong style='color:{C["gold"]};'>THE MOUNTAIN PATH · World of Finance</strong><br>
  Prof. V. Ravichandran &nbsp;·&nbsp; 28+ Years Corporate Finance &amp; Banking &nbsp;·&nbsp;
  <a href='https://www.linkedin.com/in/trichyravis' target='_blank'>LinkedIn</a> &nbsp;·&nbsp;
  <a href='https://github.com/trichyravis' target='_blank'>GitHub</a><br>
  <span style='font-size:0.68rem;color:{C["muted"]};'>
    Live data: Yahoo Finance &nbsp;|&nbsp; Built with Streamlit + Plotly &nbsp;|&nbsp;
    © {datetime.now().year} The Mountain Path
  </span>
</div>
""")
