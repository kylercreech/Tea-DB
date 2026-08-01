import streamlit as st
import pandas as pd
from datetime import date
from db import get_options, steep_log, all_teas, get_teas_with_vendors
from steep_logger import add_steep
from new_data import *

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="TeaDB",
    page_icon="🍵",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Inter:wght@300;400;500;600&display=swap');

/* ── Root tokens ── */
:root {
    --ink:       #1C1A17;
    --parchment: #E8DCC8;
    --celadon:   #7BA68A;
    --brown:     #2E2219;
    --card:      #26201A;
    --gold:      #C4A882;
    --muted:     #8A7D6E;
    --danger:    #C0614A;
}

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: var(--ink) !important;
    color: var(--parchment) !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background-color: var(--brown) !important;
    border-right: 1px solid var(--gold) !important;
    padding-top: 1.5rem;
}
[data-testid="stSidebar"] .stRadio label {
    font-family: 'Inter', sans-serif;
    font-size: 0.9rem;
    color: var(--parchment) !important;
    padding: 0.4rem 0;
    letter-spacing: 0.04em;
}
[data-testid="stSidebar"] .stRadio [data-baseweb="radio"] {
    margin-bottom: 0.25rem;
}

/* ── Sidebar logo/title ── */
.sidebar-logo {
    font-family: 'Playfair Display', serif;
    font-size: 1.8rem;
    font-weight: 700;
    color: var(--gold) !important;
    letter-spacing: 0.05em;
    padding: 0 1rem 1.5rem 1rem;
    border-bottom: 1px solid #3A2E22;
    margin-bottom: 1.5rem;
    display: block;
}
.sidebar-tagline {
    font-size: 0.72rem;
    color: var(--muted);
    letter-spacing: 0.12em;
    text-transform: uppercase;
    display: block;
    margin-top: 0.2rem;
}

/* ── Page headers ── */
.page-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.2rem;
    font-weight: 700;
    color: var(--parchment);
    letter-spacing: 0.02em;
    margin-bottom: 0.2rem;
}
.page-subtitle {
    font-size: 0.85rem;
    color: var(--muted);
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 2rem;
    border-bottom: 1px solid #2E2219;
    padding-bottom: 1rem;
}

/* ── Stat cards ── */
.stat-row {
    display: flex;
    gap: 1rem;
    margin-bottom: 2rem;
}
.stat-card {
    background: var(--card);
    border: 1px solid #3A2E22;
    border-radius: 8px;
    padding: 1.2rem 1.5rem;
    flex: 1;
    position: relative;
    overflow: hidden;
}
.stat-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: var(--celadon);
}
.stat-value {
    font-family: 'Playfair Display', serif;
    font-size: 2.4rem;
    font-weight: 700;
    color: var(--parchment);
    line-height: 1;
    margin-bottom: 0.3rem;
}
.stat-label {
    font-size: 0.72rem;
    color: var(--muted);
    letter-spacing: 0.1em;
    text-transform: uppercase;
}

/* ── Leaf strip ── */
.leaf-strip-label {
    font-size: 0.72rem;
    color: var(--muted);
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}
.leaf-strip {
    display: flex;
    height: 10px;
    border-radius: 5px;
    overflow: hidden;
    margin-bottom: 0.6rem;
    gap: 2px;
}
.leaf-segment {
    height: 100%;
    border-radius: 3px;
    transition: opacity 0.2s;
}
.leaf-legend {
    display: flex;
    flex-wrap: wrap;
    gap: 0.8rem;
    margin-bottom: 2rem;
}
.legend-item {
    display: flex;
    align-items: center;
    gap: 0.4rem;
    font-size: 0.78rem;
    color: var(--muted);
}
.legend-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    display: inline-block;
}

/* ── Data table ── */
.section-header {
    font-family: 'Playfair Display', serif;
    font-size: 1.2rem;
    color: var(--gold);
    margin-bottom: 1rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid #3A2E22;
}
[data-testid="stDataFrame"] {
    border: 1px solid #3A2E22 !important;
    border-radius: 8px !important;
    overflow: hidden;
}

/* ── Forms ── */
.stTextInput input, .stNumberInput input, .stSelectbox select,
.stDateInput input, .stTextArea textarea {
    background-color: var(--card) !important;
    border: 1px solid #3A2E22 !important;
    color: var(--parchment) !important;
    border-radius: 6px !important;
    font-family: 'Inter', sans-serif !important;
}
.stTextInput input:focus, .stNumberInput input:focus,
.stTextArea textarea:focus {
    border-color: var(--celadon) !important;
    box-shadow: 0 0 0 2px rgba(123, 166, 138, 0.15) !important;
}

/* ── Buttons ── */
.stButton button {
    background-color: var(--celadon) !important;
    color: var(--ink) !important;
    border: none !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.06em !important;
    padding: 0.5rem 1.4rem !important;
    border-radius: 6px !important;
    transition: background 0.2s !important;
}
.stButton button:hover {
    background-color: #8FBD9C !important;
}

/* ── Success / error messages ── */
.stSuccess {
    background-color: rgba(123, 166, 138, 0.12) !important;
    border: 1px solid var(--celadon) !important;
    border-radius: 6px !important;
}
.stError {
    background-color: rgba(192, 97, 74, 0.12) !important;
    border: 1px solid var(--danger) !important;
    border-radius: 6px !important;
}

/* ── Selectbox label / radio label color fix ── */
label, .stSelectbox label, .stTextInput label,
.stNumberInput label, .stDateInput label, .stTextArea label {
    color: var(--parchment) !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.03em !important;
}

/* ── Divider ── */
hr {
    border-color: #2E2219 !important;
    margin: 1.5rem 0 !important;
}

/* Hide streamlit branding */
#MainMenu, footer, header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

TYPE_COLORS = {
    "Green":  "#7BA68A",
    "White":  "#C4A882",
    "Oolong": "#A07850",
    "Black":  "#6B4E3D",
    "Pu-erh": "#4A3728",
}


# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<span class="sidebar-logo">TeaDB<span class="sidebar-tagline">Understand Your Cup</span></span>', unsafe_allow_html=True)
    page = st.radio("Navigate", ["Dashboard", "My Collection", "Steep Log", "Add Data"], label_visibility="collapsed")


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
if page == "Dashboard":
    st.markdown('<div class="page-title">Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">An overview of your collection</div>', unsafe_allow_html=True)

    # Stat cards
    total_teas   = len(all_teas())
    total_steeps = len(steep_log())
    type_counts   = pd.Series([row[1] for row in all_teas()]).value_counts()
    top_type      = type_counts.index[0] if not type_counts.empty else "—"
    unique_origins = len(set(row[2] for row in all_teas()))

    st.markdown(f"""
    <div class="stat-row">
        <div class="stat-card">
            <div class="stat-value">{total_teas}</div>
            <div class="stat-label">Teas in collection</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{total_steeps}</div>
            <div class="stat-label">Steeps logged</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{top_type}</div>
            <div class="stat-label">Most collected type</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{unique_origins}</div>
            <div class="stat-label">Origins represented</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Leaf strip — collection breakdown by type
    st.markdown('<div class="leaf-strip-label">Collection breakdown by type</div>', unsafe_allow_html=True)

    segments_html = ""
    legend_html   = ""
    total = total_teas
    for tea_type, count in type_counts.items():
        pct   = (count / total) * 100
        color = TYPE_COLORS.get(tea_type, "#888")
        segments_html += f'<div class="leaf-segment" style="width:{pct}%; background:{color};"></div>'
        legend_html   += f'<div class="legend-item"><span class="legend-dot" style="background:{color};"></span>{tea_type} ({count})</div>'

    st.markdown(f"""
    <div class="leaf-strip">{segments_html}</div>
    <div class="leaf-legend">{legend_html}</div>
    """, unsafe_allow_html=True)

    # Recent steeps
    st.markdown('<div class="section-header">Recent Steeps</div>', unsafe_allow_html=True)
    steeps_results = steep_log(limit=5)
    recent_steeps_df = pd.DataFrame(steeps_results, columns=["Tea", "Type", "Date", "Amount Used (g)", "Notes"])
    st.table(recent_steeps_df)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: MY COLLECTION
# ══════════════════════════════════════════════════════════════════════════════
elif page == "My Collection":
    st.markdown('<div class="page-title">My Collection</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">All teas in your database</div>', unsafe_allow_html=True)

    teas = all_teas()
    teas_df = pd.DataFrame(teas, columns=["Name", "Type", "Origin", "Vintage", "Vendor", "Date Purchased"])

    # Filter row
    col1, col2 = st.columns([2, 1])
    with col1:
        search = st.text_input("Search by name", placeholder="e.g. Dong Ding")
    with col2:
        type_filter = st.selectbox("Filter by type", ["All"] + sorted(teas_df["Type"].unique().tolist()))

    filtered = teas_df.copy()
    if search:
        filtered = filtered[filtered["Name"].str.contains(search, case=False)]
    if type_filter != "All":
        filtered = filtered[filtered["Type"] == type_filter]

    st.dataframe(filtered, use_container_width=True, hide_index=True)
    st.caption(f"{len(filtered)} tea{'s' if len(filtered) != 1 else ''} shown")


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: STEEP LOG
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Steep Log":
    st.markdown('<div class="page-title">Steep Log</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Your brewing history</div>', unsafe_allow_html=True)

    steeps = steep_log()
    steeps_df = pd.DataFrame(steeps, columns=["Name", "Type", "Date", "Amount Used (g)", "Notes"])
    steeps_df.index = steeps_df.index + 1  # start at 1 instead of 0
    steeps_df.index.name = "Steep No."
    st.dataframe(steeps_df, use_container_width=True)   
    teas = all_teas()
    teas_df = pd.DataFrame(teas, columns=["Name", "Type", "Origin", "Vintage", "Vendor", "Date Purchased"])


    st.markdown('<div class="section-header">Log a New Steep</div>', unsafe_allow_html=True)

    tea_names = teas_df["Name"].tolist()
    col1, col2 = st.columns(2)
    with col1:
        teas_options = get_teas_with_vendors()
        selected_tea = st.selectbox("Tea", options=teas_options, format_func=lambda x: f"{x[1]} — {x[2]}", key="steep_tea_select")
        steep_date   = st.date_input("Date", value=date.today())
    with col2:
        amount = st.number_input("Amount used (g)", min_value=0.1, max_value=50.0, value=4.0, step=0.1)
        notes  = st.text_area("Tasting & brewing notes", placeholder="Describe aroma, flavour, temperature…", height=100)

    if st.button("Log Steep"):
        add_steep(selected_tea[0], steep_date, amount, notes)
        st.success(f"Steep of **{selected_tea}** logged for {steep_date}.")


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: ADD DATA
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Add Data":
    st.markdown('<div class="page-title">Add Data</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Expand your collection</div>', unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs(["New Tea", "New Vendor", "New Origin", "New Type"])

    with tab1:
        st.markdown('<div class="section-header">Add a New Tea</div>', unsafe_allow_html=True)

        types   = get_options("Tea Types", "type_id", "type_name")
        origins = get_options("Origins", "origin_id", "origin_name")
        vendors = get_options("Vendors", "vendor_id", "vendor_name")

        col1, col2 = st.columns(2)
        with col1:
            tea_name  = st.text_input("Tea name")
            vintage   = st.number_input("Vintage (year)", min_value=1800, max_value=2100, value=2025)
            tea_type  = st.selectbox("Type", options=types, format_func=lambda x: x[1])
        with col2:
            origin = st.selectbox("Origin", options=origins, format_func=lambda x: x[1])
            vendor = st.selectbox("Vendor", options=vendors, format_func=lambda x: x[1])
            dp     = st.date_input("Date purchased (optional)", value=None)

        if st.button("Add Tea"):
            add_tea(tea_name, tea_type[0], vintage, origin[0], vendor[0], dp)
            st.success(f"**{tea_name}** added to your collection.")

    with tab2:

        origins = get_options("Origins", "origin_id", "origin_name")

        st.markdown('<div class="section-header">Add a New Vendor</div>', unsafe_allow_html=True)
        vendor_name   = st.text_input("Vendor name")
        origin = st.selectbox("Origin", options=origins, key="vendor_origin_select", format_func=lambda x: x[1])
        if st.button("Add Vendor"):
            add_vendor(vendor_name, origin)
            st.success(f"**{vendor_name}** added.")

    with tab3:
        st.markdown('<div class="section-header">Add a New Origin</div>', unsafe_allow_html=True)
        origin_name = st.text_input("Origin name")
        if st.button("Add Origin"):
            add_origin(origin_name)
            st.success(f"**{origin_name}** added.")

    with tab4:
        st.markdown('<div class="section-header">Add a New Tea Type</div>', unsafe_allow_html=True)
        type_name = st.text_input("Type name")
        if st.button("Add Type"):
            add_type(type_name)
            st.success(f"**{type_name}** added.")