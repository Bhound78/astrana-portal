"""
Astrana Health — Practice Portal v2
Streamlit conversion of the HTML prototype
Run: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from data import PATIENTS, QUALITY_GAPS, CLAIMS_DATA, SCHEDULE_TODAY, STAFF, PROVIDERS_ROSTER, WF_PATIENTS, PAYER_DATA

st.set_page_config(
    page_title="Astrana Health — Practice Portal",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# STYLES
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=DM+Serif+Display&display=swap');

:root {
  --plum: #4A2B5C;
  --plum-dark: #331e41;
  --cream: #F5F0E8;
  --blue: #2E6DA4;
  --green: #2E8B57;
  --amber: #D4821A;
  --red: #C0392B;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #fff;
    border-right: 1px solid #EDE9E3;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3 {
    font-size: 10px !important;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: #A89E90;
    font-weight: 600;
    margin-bottom: 4px;
}

/* Metrics */
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #EDE9E3;
    border-radius: 10px;
    padding: 14px 16px;
    box-shadow: 0 2px 12px rgba(74,43,92,.10);
}
[data-testid="stMetric"] label { font-size: 10px !important; text-transform: uppercase; letter-spacing: .8px; color: #A89E90; font-weight: 600; }
[data-testid="stMetric"] [data-testid="stMetricValue"] { font-size: 24px !important; font-weight: 700 !important; }

/* Cards */
.portal-card {
    background: white;
    border: 1px solid #EDE9E3;
    border-radius: 10px;
    padding: 16px;
    box-shadow: 0 2px 12px rgba(74,43,92,.10);
    margin-bottom: 12px;
}
.portal-card h4 {
    font-size: 13px;
    font-weight: 700;
    color: #331e41;
    margin-bottom: 8px;
}

/* Role banner */
.role-banner {
    border-radius: 10px;
    padding: 16px 20px;
    margin-bottom: 18px;
    background: linear-gradient(135deg, #4A2B5C 0%, #6B4080 100%);
    color: white;
}
.role-banner h2 { font-size: 18px; font-weight: 700; margin: 0; }
.role-banner p { font-size: 12px; opacity: .75; margin: 2px 0 0; }

/* Badges */
.badge {
    display: inline-block;
    border-radius: 5px;
    padding: 2px 8px;
    font-size: 11px;
    font-weight: 600;
}
.badge-green { background: #E8F7EE; color: #2E8B57; }
.badge-red { background: #FDECEA; color: #C0392B; }
.badge-amber { background: #FEF3E2; color: #D4821A; }
.badge-blue { background: #E4EFF9; color: #2E6DA4; }
.badge-plum { background: #EEE5F7; color: #4A2B5C; }
.badge-gray { background: #F8F6F3; color: #7A7068; }

/* Alert boxes */
.alert-urgent { border-left: 4px solid #C0392B; background: white; border-radius: 8px; padding: 12px 14px; margin-bottom: 8px; box-shadow: 0 2px 8px rgba(0,0,0,.08); }
.alert-warning { border-left: 4px solid #D4821A; background: white; border-radius: 8px; padding: 12px 14px; margin-bottom: 8px; box-shadow: 0 2px 8px rgba(0,0,0,.08); }
.alert-info { border-left: 4px solid #2E6DA4; background: white; border-radius: 8px; padding: 12px 14px; margin-bottom: 8px; box-shadow: 0 2px 8px rgba(0,0,0,.08); }
.alert-done { border-left: 4px solid #2E8B57; background: white; border-radius: 8px; padding: 12px 14px; margin-bottom: 8px; box-shadow: 0 2px 8px rgba(0,0,0,.08); }

/* AI box */
.ai-box {
    background: #EEE5F7;
    border-radius: 7px;
    padding: 12px;
    font-size: 12px;
    color: #331e41;
    margin-bottom: 10px;
}

/* Page title */
.page-title {
    font-family: 'DM Serif Display', serif;
    font-size: 22px;
    color: #331e41;
    margin-bottom: 2px;
}
.page-sub {
    font-size: 12px;
    color: #7A7068;
    margin-bottom: 16px;
}

/* Incentive hero */
.incentive-hero {
    background: linear-gradient(135deg, #1e0f2d 0%, #331e41 40%, #4A2B5C 100%);
    border-radius: 12px;
    padding: 22px;
    color: white;
    margin-bottom: 18px;
}

/* Status bar */
.status-bar {
    background: #331e41;
    color: rgba(255,255,255,.55);
    padding: 6px 16px;
    font-size: 11px;
    border-radius: 6px;
    margin-top: 20px;
}

/* Dataframe tweaks */
[data-testid="stDataFrame"] { border: 1px solid #EDE9E3; border-radius: 8px; }

/* Buttons */
.stButton > button {
    border-radius: 7px;
    font-size: 12px;
    font-weight: 600;
    font-family: 'DM Sans', sans-serif;
}

div[data-testid="column"] { padding: 0 4px; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if "role" not in st.session_state:
    st.session_state.role = ""
if "page" not in st.session_state:
    st.session_state.page = "welcome"
if "points" not in st.session_state:
    st.session_state.points = 0
if "wf_patients" not in st.session_state:
    st.session_state.wf_patients = [dict(p) for p in WF_PATIENTS]
if "toc_steps" not in st.session_state:
    st.session_state.toc_steps = {p["id"]: list(p.get("wfSteps", [False]*6)) for p in PATIENTS if p.get("tocStatus")}
if "checked_in" not in st.session_state:
    st.session_state.checked_in = set()
if "prep_done" not in st.session_state:
    st.session_state.prep_done = {0, 1, 2}  # first 3 already complete


# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
ROLE_CFG = {
    "provider":      {"icon": "👨‍⚕️", "label": "Provider (Physician)",       "pts": 366, "default": "clinical"},
    "ma":            {"icon": "🩺",   "label": "Medical Assistant",           "pts": 156, "default": "toc"},
    "frontdesk":     {"icon": "📋",   "label": "Front Desk / Scheduler",      "pts": 82,  "default": "schedule"},
    "officemanager": {"icon": "🗂️",  "label": "Office Manager",              "pts": 0,   "default": "wftracker"},
    "biller":        {"icon": "💳",   "label": "Biller / Revenue Cycle",      "pts": 52,  "default": "claims"},
    "mso":           {"icon": "🏢",   "label": "Astrana MSO Admin",           "pts": 0,   "default": "mso"},
}

PAGE_ROLES = {
    "dashboard":     ["provider","ma","frontdesk","officemanager","biller","mso"],
    "clinical":      ["provider"],
    "prov_admin":    ["provider"],
    "toc":           ["ma"],
    "chartprep":     ["ma"],
    "schedule":      ["frontdesk","ma","officemanager"],
    "awv":           ["frontdesk","ma","officemanager"],
    "quality":       ["ma","officemanager"],
    "utilization":   ["officemanager","mso"],
    "members":       ["frontdesk","officemanager","biller","mso"],
    "claims":        ["biller","officemanager","mso"],
    "attestation":   ["officemanager","mso"],
    "wftracker":     ["officemanager","mso"],
    "staffperf":     ["officemanager","mso"],
    "mso":           ["mso"],
    "incentiveadmin":["mso"],
    "provision":     ["officemanager","mso"],
    "resources":     ["provider","ma","frontdesk","officemanager","biller","mso"],
}

def badge(text, color="gray"):
    colors = {
        "green": "badge-green", "red": "badge-red", "amber": "badge-amber",
        "blue": "badge-blue", "plum": "badge-plum", "gray": "badge-gray",
    }
    cls = colors.get(color, "badge-gray")
    return f'<span class="badge {cls}">{text}</span>'

def risk_badge(r):
    if r == "High": return badge("High", "red")
    if r == "Medium": return badge("Medium", "amber")
    return badge("Low", "green")

def earn_points(n, label=""):
    st.session_state.points += n
    st.success(f"✅ {label} +{n} pts earned! (Total: {st.session_state.points} pts)")

def mini_line_chart(vals, title, goal=None, color="#2E6DA4", months=None):
    if months is None:
        months = ["Oct", "Nov", "Dec", "Jan", "Feb", "Mar"]
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=months, y=vals, mode="lines+markers",
        line=dict(color=color, width=2),
        marker=dict(size=6, color=color),
        fill="tozeroy", fillcolor=f"rgba{tuple(int(color.lstrip('#')[i:i+2], 16) for i in (0,2,4)) + (0.1,)}",
        name=title,
    ))
    if goal is not None:
        fig.add_hline(y=goal, line_dash="dash", line_color="#2E8B57",
                      annotation_text=f"Goal: {goal}", annotation_position="right")
    fig.update_layout(
        height=160, margin=dict(l=0, r=40, t=10, b=20),
        showlegend=False, plot_bgcolor="white", paper_bgcolor="white",
        xaxis=dict(showgrid=False, tickfont=dict(size=9)),
        yaxis=dict(showgrid=True, gridcolor="#EDE9E3", tickfont=dict(size=9)),
    )
    return fig

def dual_line_chart(vals1, vals2, label1, label2, color1, color2, months, goal=None):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=months, y=vals1, mode="lines+markers", name=label1,
                             line=dict(color=color1, width=2), marker=dict(size=5, color=color1)))
    fig.add_trace(go.Scatter(x=months, y=vals2, mode="lines+markers", name=label2,
                             line=dict(color=color2, width=2, dash="dash"), marker=dict(size=5, color=color2)))
    if goal is not None:
        fig.add_hline(y=goal, line_dash="dash", line_color="#2E8B57",
                      annotation_text=f"Goal: {goal}", annotation_position="right")
    fig.update_layout(
        height=170, margin=dict(l=0, r=50, t=10, b=20),
        legend=dict(orientation="h", yanchor="bottom", y=1, font=dict(size=9)),
        plot_bgcolor="white", paper_bgcolor="white",
        xaxis=dict(showgrid=False, tickfont=dict(size=9)),
        yaxis=dict(showgrid=True, gridcolor="#EDE9E3", tickfont=dict(size=9)),
    )
    return fig


# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style="display:flex;align-items:center;gap:10px;padding:10px 4px 16px;">
          <div style="width:36px;height:36px;background:#F5F0E8;border-radius:8px;display:flex;align-items:center;justify-content:center;font-family:'DM Serif Display',serif;color:#4A2B5C;font-size:16px;font-weight:700;">Ah</div>
          <div><div style="font-weight:700;font-size:14px;color:#1A1A1A">Astrana Health</div><div style="font-size:10px;text-transform:uppercase;letter-spacing:1px;color:#A89E90">Practice Portal</div></div>
        </div>
        """, unsafe_allow_html=True)

        role_options = {"": "— Select Role —", **{k: f"{v['icon']} {v['label']}" for k, v in ROLE_CFG.items()}}
        selected = st.selectbox("Viewing As:", options=list(role_options.keys()),
                                format_func=lambda x: role_options[x], key="role_select")
        if selected != st.session_state.role:
            st.session_state.role = selected
            if selected and selected in ROLE_CFG:
                st.session_state.page = ROLE_CFG[selected]["default"]
                st.session_state.points = ROLE_CFG[selected]["pts"]
            else:
                st.session_state.page = "welcome"
            st.rerun()

        role = st.session_state.role
        if role:
            pts = st.session_state.points
            st.markdown(f"""
            <div style="background:#F0EAF7;border-radius:20px;padding:5px 12px;font-size:12px;color:#4A2B5C;font-weight:600;text-align:center;margin-bottom:12px">
              ⭐ {pts} pts earned this month
            </div>""", unsafe_allow_html=True)

        st.markdown("---")

        # Navigation sections
        def nav_button(label, page_key, icon="", badge_text="", badge_color="plum"):
            if page_key not in PAGE_ROLES or (role and role in PAGE_ROLES.get(page_key, [])) or not role:
                display = f"{icon} {label}"
                is_active = st.session_state.page == page_key
                if st.button(display, key=f"nav_{page_key}",
                             type="primary" if is_active else "secondary",
                             use_container_width=True):
                    st.session_state.page = page_key
                    st.rerun()

        st.markdown("### Workspace")
        nav_button("Dashboard", "dashboard", "🏠")
        if role in ["provider", ""]:
            nav_button("Clinical Performance", "clinical", "🩻")
            nav_button("Administrative & Financials", "prov_admin", "💼")
        if role in ["ma", ""]:
            nav_button("Transitions of Care", "toc", "🏥")
            nav_button("Chart Prep", "chartprep", "📄")
        if role in ["frontdesk", "ma", "officemanager", ""]:
            nav_button("Daily Visit Prep", "schedule", "📅")
            nav_button("AWV Chase List", "awv", "✅")

        st.markdown("### Quality & Care")
        if role in ["ma", "officemanager", ""]:
            nav_button("Quality Gaps", "quality", "⭐")
        if role in ["officemanager", "mso", ""]:
            nav_button("Utilization & Referrals", "utilization", "📊")

        st.markdown("### Practice Admin")
        if role in ["frontdesk", "officemanager", "biller", "mso", ""]:
            nav_button("Member Management", "members", "👥")
        if role in ["biller", "officemanager", "mso", ""]:
            nav_button("Claims & Revenue", "claims", "💰")
        if role in ["officemanager", "mso", ""]:
            nav_button("Roster Attestation", "attestation", "📋")
            nav_button("Workflow Efficiency", "wftracker", "⏱️")
            nav_button("Staff Performance", "staffperf", "📈")

        if role in ["mso", ""]:
            st.markdown("### MSO Admin")
            nav_button("MSO Operations", "mso", "🏢")
            nav_button("Incentive Config", "incentiveadmin", "⚙️")
            nav_button("Provisioning", "provision", "🔑")

        st.markdown("### ")
        nav_button("Resources", "resources", "📚")

        st.markdown("---")
        st.markdown("""
        <div class="status-bar">
          🟢 Data current as of 03/20/2026 6:14 AM<br>
          Elation EHR: Connected · Pathways CRM: Connected<br>
          AMG Riverside · ACO REACH + Anthem MA
        </div>""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# PAGES
# ─────────────────────────────────────────────

def page_welcome():
    st.markdown("""
    <div style="text-align:center;max-width:520px;margin:40px auto">
      <div style="font-size:56px;margin-bottom:16px">🏥</div>
      <div style="font-family:'DM Serif Display',serif;font-size:28px;color:#331e41;margin-bottom:8px">Astrana Practice Portal</div>
      <div style="font-size:14px;color:#7A7068;margin-bottom:24px;line-height:1.6">
        Select a role from the dropdown in the sidebar to explore the tailored dashboard.
        Each view simulates a live practice workflow.
      </div>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(3)
    roles_info = [
        ("👨‍⚕️", "Provider", "Clinical performance & HCC"),
        ("🩺", "Medical Assistant", "TOC, chart prep, gap closure"),
        ("📋", "Front Desk", "Scheduling, AWV outreach"),
        ("🗂️", "Office Manager", "Dashboards, workflow, staff"),
        ("💳", "Biller", "Claims, rejections, coding"),
        ("🏢", "MSO Admin", "Market ops & incentive config"),
    ]
    for i, (ico, title, desc) in enumerate(roles_info):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="portal-card" style="text-align:center;padding:20px">
              <div style="font-size:28px;margin-bottom:8px">{ico}</div>
              <div style="font-weight:700;font-size:13px;margin-bottom:4px">{title}</div>
              <div style="font-size:11px;color:#7A7068">{desc}</div>
            </div>""", unsafe_allow_html=True)


def page_dashboard():
    role = st.session_state.role
    cfg = ROLE_CFG.get(role, {})
    icon = cfg.get("icon", "🏠")
    label = cfg.get("label", "Dashboard")

    st.markdown(f"""
    <div class="role-banner">
      <div style="display:flex;align-items:center;gap:12px">
        <span style="font-size:32px">{icon}</span>
        <div>
          <h2>{label} Dashboard</h2>
          <p>AMG Riverside · ACO REACH + Anthem MA · March 2026</p>
        </div>
      </div>
    </div>""", unsafe_allow_html=True)

    if role == "provider":
        c1, c2, c3 = st.columns(3)
        c1.metric("AWV Completion Rate", "74%", "-11% vs goal")
        c2.metric("HCC RAF Score", "1.34", "+0.16 vs peer avg")
        c3.metric("Incentive Earned Q1", "$21,240", "55% of potential")

        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""<div class="portal-card">
            <h4>🩻 Clinical Performance</h4>
            <p style="font-size:12px;color:#7A7068">Encounter rates · Utilization trends · ED/IP/SNF admits · Benchmark comparisons</p>
            </div>""", unsafe_allow_html=True)
            if st.button("Open Clinical View →", key="dash_clin"):
                st.session_state.page = "clinical"; st.rerun()
        with col2:
            st.markdown("""<div class="portal-card">
            <h4>💼 Administrative & Financial</h4>
            <p style="font-size:12px;color:#7A7068">Attribution · AWV rate · HCC RAF · Incentive dollars by payer · Program scorecards</p>
            </div>""", unsafe_allow_html=True)
            if st.button("Open Admin View →", key="dash_admin"):
                st.session_state.page = "prov_admin"; st.rerun()

        st.markdown("""<div class="ai-box">
        <strong>🤖 AI Priority Insight · Today</strong><br><br>
        📌 <strong>28 AWVs remaining</strong> in Q1 — completing all = +$2,800 across all payers. LA Care is your lowest at 68%.<br>
        📌 <strong>HCC opportunity:</strong> 22 diabetic patients coded E11.9 — upgrading to E11.65 adds ~$3,200 shared savings.<br>
        📌 <strong>6 patients</strong> without statin Rx despite ASCVD diagnosis — closes measure gap for LA Care and Blue Shield MA.<br>
        📌 Your Blue Shield MA incentive capture is only 50% — lowest of 4 payers. Review for AWV scheduling gaps.
        </div>""", unsafe_allow_html=True)

    elif role == "ma":
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("TOC Alerts Today", "5", "Call now")
        c2.metric("Chart Preps Pending", "8", "Due before 9 AM")
        c3.metric("Points (March)", "156 ⭐", "= $312 incentive")
        c4.metric("MA-Closeable Gaps", "58", "Evidence upload")
        st.markdown("---")
        st.markdown("**📋 MA Morning Checklist — March 20, 2026**")
        items = [
            ("🚨 Review 5 TOC Alerts & Call Patients", "James K., Dorothy H., George F. + 2 more · Earn 3 pts each", "toc"),
            ("📄 Complete 8 Chart Preps", "Maria G., Alice N. + 6 more · Earn 2 pts each", "chartprep"),
            ("✅ Upload Evidence for 4 Closeable Gaps", "Colonoscopy & mammogram records · Earn 5 pts each", "quality"),
        ]
        for label_, desc_, page_ in items:
            col1, col2 = st.columns([4, 1])
            with col1:
                st.markdown(f"**{label_}**  \n*{desc_}*")
            with col2:
                if st.button("Open →", key=f"dash_ma_{page_}"):
                    st.session_state.page = page_; st.rerun()

    elif role == "frontdesk":
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Patients Today", "14")
        c2.metric("AWV Due & Unscheduled", "99", "Priority outreach")
        c3.metric("AWVs Scheduled MTD", "44", "= 88 pts earned")
        c4.metric("Eligibility Issues", "5")
        st.markdown("---")
        st.markdown("**📋 Front Desk Checklist**")
        items = [
            ("📅 Review Today's Schedule — Flag AWV-Due Patients", "5 patients today have AWV overdue — flag at check-in", "schedule"),
            ("📞 Outreach — 10 High-Risk AWV Patients", "From chase list · 1 pt per scheduled appointment", "awv"),
            ("👥 Resolve 5 Eligibility Issues", "Members flagged for review", "members"),
        ]
        for label_, desc_, page_ in items:
            col1, col2 = st.columns([4, 1])
            with col1:
                st.markdown(f"**{label_}**  \n*{desc_}*")
            with col2:
                if st.button("Open →", key=f"dash_fd_{page_}"):
                    st.session_state.page = page_; st.rerun()

    elif role == "officemanager":
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Practice Score Q1", "B+", "Target A")
        c2.metric("Incentive $ Earned", "$9,240", "of $25K potential")
        c3.metric("ED Utilization", "65.9/K", "Target <55")
        c4.metric("Chart Prep On-Time", "91%")
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**⚡ Action Items**")
            for alert, page_ in [
                ("🔴 Dr. Park & Dr. Pham — Attestation Overdue", "attestation"),
                ("🟡 Avg wait room time: 18 min (Goal <15)", "wftracker"),
                ("🟡 50 Rejected Claims ($26,800)", "claims"),
            ]:
                col_a, col_b = st.columns([4, 1])
                col_a.markdown(alert)
                if col_b.button("→", key=f"dash_om_{page_}"):
                    st.session_state.page = page_; st.rerun()
        with col2:
            st.markdown("**🏅 Staff Snapshot**")
            for s in STAFF[:4]:
                st.markdown(f"**{s['name']}** *({s['role']})* — ⭐ {s['pts']} · {s['est']}")

    elif role == "biller":
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Claims MTD", "368")
        c2.metric("Acceptance Rate", "86.4%")
        c3.metric("Rejections", "50", "$26,800 at risk")
        c4.metric("Top Denial: CO-4", "18", "AWV modifier missing")
        st.markdown("---")
        st.markdown("**🎯 Biller Priorities Today**")
        priorities = [
            "⚠️ Fix 18 CO-4 Rejections — AWV Modifier Missing ($9,800 recovery)",
            "🔁 Review 11 Duplicate Submissions — CO-97 ($6,200 at risk)",
            "🔔 5 Timely Filing Appeals Due This Week — CO-236 ($1,600 at risk)",
        ]
        for p in priorities:
            col1, col2 = st.columns([5, 1])
            col1.markdown(p)
            if col2.button("Fix →", key=f"dash_b_{p[:10]}"):
                st.session_state.page = "claims"; st.rerun()

    elif role == "mso":
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Active Practices", "124", "4 markets")
        c2.metric("Total Lives", "142K")
        c3.metric("Incentive YTD", "$2.1M", "of $8.4M potential")
        c4.metric("Markets Needing Action", "2", "MD + CT")
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**🗺️ Market Quick View**")
            for market, awv, pu in [
                ("Southern CA (62K)", "78%", "94%"),
                ("Connecticut (28K)", "61%", "76%"),
                ("DMV Region (35K)", "66%", "81%"),
                ("Maryland MDPCP (17K)", "54%", "68%"),
            ]:
                st.markdown(f"**{market}** — AWV: {awv} · Portal: {pu}")
        with col2:
            st.markdown("**⚙️ Quick Admin Actions**")
            for label_, page_ in [
                ("⚙️ Configure Incentive Rules", "incentiveadmin"),
                ("🔑 Provision New Practice", "provision"),
                ("📋 Attestation Compliance", "attestation"),
                ("📊 Usage Analytics", "staffperf"),
            ]:
                if st.button(label_, key=f"dash_mso_{page_}", use_container_width=True):
                    st.session_state.page = page_; st.rerun()


def page_toc():
    st.markdown('<div class="page-title">🏥 Transitions of Care</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">ADT alerts requiring follow-up · Review daily · Earn 3 pts per completed TOC workflow</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Urgent (0–2 Days)", "5", "Call today")
    c2.metric("Follow-up (3–7 Days)", "9", "Schedule 7-day visit")
    c3.metric("14-Day Window", "6", "Med rec needed")
    c4.metric("Completed This Month", "24", "+8 vs last mo.")

    st.markdown("---")
    filter_opt = st.radio("Filter:", ["All", "High Risk", "ED Discharge", "Hospital Discharge", "SNF Discharge"], horizontal=True)

    toc_patients = [p for p in PATIENTS if p.get("tocStatus")]
    if filter_opt == "High Risk":
        toc_patients = [p for p in toc_patients if p["risk"] == "High"]

    AI_SUMMARIES = {
        1: "Patient admitted for fluid overload (CHF). Discharged on furosemide 40mg BID + lisinopril adjustment. History of non-adherence. Recommend: call today, schedule 7-day visit, verify med compliance.",
        3: "COPD exacerbation, discharged home with Spiriva + prednisone taper. Call to confirm inhaler technique and schedule 7-day follow-up. Assess need for pulmonology referral.",
        4: "UTI with early sepsis, resolved. Completed 7-day antibiotic course. Confirm resolution and review any new symptoms.",
        5: "Afib with RVR — rate-controlled with metoprolol and diltiazem. INR sub-therapeutic at discharge (1.8). Confirm warfarin dose change and schedule INR recheck within 72 hours.",
        7: "Community-acquired pneumonia, completing azithromycin. Baseline O2 sat improved to 96%. Schedule 14-day follow-up, consider spirometry given COPD history.",
        8: "Diabetic foot ulcer with cellulitis. IV antibiotics hospital course. Home wound care instructions given. Needs wound care follow-up within 48 hrs. High re-admission risk.",
    }
    STEP_LABELS = ["ADT Received", "Patient Called", "Visit Scheduled", "Assessment Done", "Med Rec Complete", "Case Closed"]

    for p in toc_patients:
        color = "#C0392B" if p["tocStatus"] == "urgent" else "#D4821A" if p["tocStatus"] == "warning" else "#2E6DA4"
        steps = st.session_state.toc_steps.get(p["id"], [False]*6)
        done_count = sum(steps)
        progress_pct = done_count / 6

        with st.container():
            st.markdown(f"""
            <div style="border-left:4px solid {color};background:white;border-radius:8px;padding:14px;margin-bottom:12px;box-shadow:0 2px 8px rgba(0,0,0,.08)">
              <div style="display:flex;justify-content:space-between;align-items:start;margin-bottom:8px">
                <div>
                  <span style="font-weight:700;font-size:14px">{p['name']}</span>
                  <span class="badge badge-{'red' if p['risk']=='High' else 'amber' if p['risk']=='Medium' else 'green'}" style="margin-left:6px">{p['risk']} Risk</span>
                  <span class="badge badge-red" style="margin-left:4px">{p.get('dischDate','3/20/26')} discharge</span>
                </div>
                <span class="badge badge-green">+3 pts when closed</span>
              </div>
              <div style="font-size:11px;color:#7A7068;margin-bottom:8px">{p.get('dischDx','—')} · {p.get('dischFrom','—')}</div>
              <div class="ai-box">{AI_SUMMARIES.get(p['id'],'Review discharge summary and coordinate follow-up care within 7 days.')}</div>
            </div>""", unsafe_allow_html=True)

            # Progress bar for workflow steps
            step_cols = st.columns(6)
            for i, (col, step_label) in enumerate(zip(step_cols, STEP_LABELS)):
                done = steps[i] if i < len(steps) else False
                col.markdown(f"<div style='text-align:center;font-size:9px;padding:4px;background:{'#2E8B57' if done else '#4A2B5C' if i==done_count else '#F8F6F3'};color:{'white' if done or i==done_count else '#7A7068'};border-radius:4px'><div style='font-size:14px'>{'✓' if done else i+1}</div>{step_label}</div>", unsafe_allow_html=True)

            action_cols = st.columns(5)
            with action_cols[0]:
                calls = len(p.get("callLog", []))
                if st.button(f"📞 Log Call ({calls} prev.)", key=f"toc_call_{p['id']}"):
                    earn_points(3, f"Call logged for {p['name']}.")
                    st.session_state.toc_steps[p["id"]][min(done_count, 1)] = True
                    st.rerun()
            with action_cols[1]:
                if st.button("📋 Assessment", key=f"toc_asm_{p['id']}"):
                    earn_points(5, f"Assessment saved for {p['name']}.")
                    if done_count < 6:
                        st.session_state.toc_steps[p["id"]][done_count] = True
                    st.rerun()
            with action_cols[2]:
                if st.button("📄 Discharge Summary", key=f"toc_ds_{p['id']}"):
                    with st.expander(f"Discharge Summary — {p['name']}", expanded=True):
                        st.markdown(f"**Patient:** {p['name']} | **DOB:** {p['dob']} | **MBI:** {p['mbi']}")
                        st.markdown(f"**Discharge Date:** {p.get('dischDate','—')} | **Facility:** {p.get('dischFrom','—')}")
                        st.markdown(f"**Primary Dx:** {p.get('dischDx','—')}")
                        st.markdown(f"**Active Diagnoses:** {' · '.join(p.get('dx',[]))}")
            with action_cols[3]:
                if st.button("📅 Schedule Visit", key=f"toc_sched_{p['id']}"):
                    earn_points(1, f"AWV scheduled for {p['name']}.")
            with action_cols[4]:
                if st.button("✓ Advance Step", key=f"toc_step_{p['id']}"):
                    steps = st.session_state.toc_steps.get(p["id"], [False]*6)
                    if False in steps:
                        idx = steps.index(False)
                        st.session_state.toc_steps[p["id"]][idx] = True
                        st.success(f"Step completed: {STEP_LABELS[idx]}")
                        st.rerun()

            st.markdown("---")


def page_chartprep():
    st.markdown('<div class="page-title">📄 Chart Prep Queue</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Today\'s patient preparation · Complete before provider sees patient · Earn 2 pts per chart</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Scheduled Today", "14")
    pending = 8 - len(st.session_state.prep_done)
    done_count = len(st.session_state.prep_done)
    c2.metric("Prep Outstanding", str(pending))
    c3.metric("Prep Complete", str(done_count))
    c4.metric("Pts Earnable Today", "28", "= ~$56")

    st.markdown("---")
    st.markdown("**📄 Today's Chart Prep List — March 20, 2026**")

    times = ["9:00 AM","9:30 AM","10:00 AM","10:30 AM","11:00 AM","11:30 AM","1:00 PM","1:30 PM"]
    types = ["AWV Initial (G0438)","PCP Visit","AWV Subsequent (G0439)","TOC Follow-up","PCP Visit","Chronic Care Mgmt","AWV Subsequent (G0439)","PCP Visit"]

    prep_data = []
    for i, p in enumerate(PATIENTS[:8]):
        status = "Complete" if i in st.session_state.prep_done else "In Progress" if i < 5 else "Not Started"
        prep_data.append({
            "Patient": p["name"], "Appt": times[i], "Visit Type": types[i],
            "Open Gaps": p["openGaps"], "Risk": p["risk"], "Status": status
        })

    df = pd.DataFrame(prep_data)
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("**Complete a Chart Prep:**")
    not_done = [i for i in range(8) if i not in st.session_state.prep_done]
    if not_done:
        p = PATIENTS[not_done[0]]
        with st.expander(f"📋 Open Chart Prep — {p['name']}", expanded=False):
            st.markdown(f"""<div class="ai-box">
            <strong>🤖 AI Pre-Visit Summary for {p['name']}:</strong><br><br>
            <strong>Active Diagnoses:</strong> {' · '.join(p.get('dx',[])[:3])}<br>
            <strong>Open Gaps ({p['openGaps']}):</strong><br>
            {'<br>'.join(['• ' + g['measure'] + ' — ' + g['due'] for g in QUALITY_GAPS if g['pid']==p['id']][:4])}
            </div>""", unsafe_allow_html=True)
            for item in ["Vitals recorded (BP, Ht, Wt, BMI)", "Medication reconciliation completed", "PHQ-9 Depression Screen administered", "SDOH Screening (Hunger Vital Sign)", "Cognitive Assessment (Mini-Cog)", "Advance Directive status confirmed"]:
                st.checkbox(item, key=f"cp_{p['id']}_{item[:10]}")
            st.text_area("Chart Prep Notes for Provider", key=f"cp_notes_{p['id']}")
            if st.button(f"✓ Mark Prep Complete (+2 pts)", key=f"cp_complete_{p['id']}"):
                st.session_state.prep_done.add(not_done[0])
                earn_points(2, f"Chart prep complete for {p['name']}.")
                st.rerun()


def page_schedule():
    st.markdown('<div class="page-title">📅 Daily Visit Prep</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Today\'s schedule · Patient flow tracking · AWV opportunity flags</div>', unsafe_allow_html=True)

    checked_in = st.session_state.checked_in
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Scheduled", "14")
    c2.metric("Checked In", str(5 + len(checked_in)))
    c3.metric("In Progress", "4")
    c4.metric("No Shows", "1")

    st.markdown("---")
    st.markdown("**📋 Today's Schedule · March 20, 2026**")

    col1, col2 = st.columns([6, 1])
    with col2:
        st.button("+ Add Appointment", key="add_appt")

    rows = []
    for s in SCHEDULE_TODAY:
        status = "Checked In ✓" if s["id"] in checked_in else s["status"].replace("-", " ").title()
        awv_flag = "⭐ Overdue!" if "Overdue" in s["awvDue"] or s["awvDue"] == "Today" else s["awvDue"]
        rows.append({
            "Patient": s["name"], "Appt": s["appt"], "Visit Type": s["type"],
            "Provider": s["provider"], "AWV Due": awv_flag, "Risk": s["risk"], "Status": status
        })

    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("**Check In a Patient:**")
    not_checked = [s for s in SCHEDULE_TODAY if s["status"] == "scheduled" and s["id"] not in checked_in]
    if not_checked:
        patient_names = [f"{s['name']} ({s['appt']})" for s in not_checked]
        selected = st.selectbox("Select patient to check in:", patient_names, key="checkin_select")
        if st.button("✓ Check In", key="checkin_btn"):
            idx = patient_names.index(selected)
            st.session_state.checked_in.add(not_checked[idx]["id"])
            st.success(f"{not_checked[idx]['name']} checked in ✓")
            st.rerun()


def page_awv():
    st.markdown('<div class="page-title">✅ AWV Chase List</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Priority outreach sorted by risk & time since last AWV · Earn 1 pt per scheduled AWV</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Due This Year", "231")
    c2.metric("High Risk Overdue", "38", "Priority 1 — Call now")
    c3.metric("Completed Q1 2026", "94", "↑ 78% of Q1 goal")
    c4.metric("Incentive Potential", "$13.7K", "137 remaining × $100 avg")

    st.markdown("---")
    col1, col2, col3 = st.columns([3, 1, 1])
    search = col1.text_input("🔍 Search by name, DOB, MBI...", key="awv_search")
    with col2:
        st.button("📤 Export", key="awv_export")
    with col3:
        st.button("📤 Bulk Outreach", key="awv_bulk")

    filter_chip = st.radio("Filter:", ["All", "High Risk", "Overdue 12+ mo", "Initial G0438", "Subsequent G0439"], horizontal=True)

    pts = PATIENTS
    if search:
        pts = [p for p in pts if search.lower() in p["name"].lower()]
    if filter_chip == "High Risk":
        pts = [p for p in pts if p["risk"] == "High"]
    elif filter_chip == "Overdue 12+ mo":
        pts = [p for p in pts if "Overdue" in p.get("awvDue","")]
    elif filter_chip == "Initial G0438":
        pts = [p for p in pts if p.get("awvType") == "G0438"]
    elif filter_chip == "Subsequent G0439":
        pts = [p for p in pts if p.get("awvType") == "G0439"]

    rows = []
    contacts = {1:1, 3:2, 4:2, 5:0, 7:1, 8:0}
    for p in pts:
        att = contacts.get(p["id"], 0)
        ct_status = "In Progress" if att > 1 else "1 Attempt" if att == 1 else "Not Contacted"
        rows.append({
            "Patient": p["name"], "DOB": p["dob"], "Risk": p["risk"],
            "AWV Type": p["awvType"], "AWV Due": p["awvDue"], "Open Gaps": p["openGaps"],
            "Phone": p["phone"], "Attempts": att, "Contact Status": ct_status
        })
    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("**Schedule an AWV:**")
    patient_select = st.selectbox("Select patient:", [p["name"] for p in pts], key="awv_pt_select")
    col1, col2, col3 = st.columns(3)
    awv_date = col1.date_input("Appointment Date", key="awv_date")
    awv_time = col2.time_input("Appointment Time", key="awv_time")
    awv_type = col3.selectbox("AWV Type", ["G0438 — Initial AWV", "G0439 — Subsequent AWV", "G0402 — Welcome to Medicare"], key="awv_type")
    if st.button("📅 Confirm Appointment (+1 pt)", key="awv_confirm"):
        earn_points(1, f"AWV scheduled for {patient_select}.")


def page_quality():
    st.markdown('<div class="page-title">⭐ Quality Gaps & HEDIS Measures</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Close gaps to earn points · MA can upload evidence for non-clinical gaps</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Open Gaps", "156")
    c2.metric("Closed This Month", "42")
    c3.metric("Closeable by MA", "58", "Evidence upload sufficient")
    c4.metric("Incentive Potential", "$7,800", "156 gaps × avg $50")

    st.markdown("---")
    cats = ["All", "Diabetes", "Cancer Screening", "Cardiac", "Behavioral Health", "Immunizations", "Other"]
    filter_cat = st.radio("Category:", cats, horizontal=True)

    cat_map = {"All": None, "Diabetes": "diabetes", "Cancer Screening": "cancer",
               "Cardiac": "cardiac", "Behavioral Health": "behavioral",
               "Immunizations": "immunizations", "Other": "other"}
    gaps = QUALITY_GAPS if filter_cat == "All" else [g for g in QUALITY_GAPS if g["category"] == cat_map[filter_cat]]

    rows = []
    for g in gaps:
        closer = "MA Upload OK" if g["who"] == "ma" else "Provider Order"
        rows.append({
            "Patient": g["pname"], "Measure": g["measure"], "HEDIS": g["hedis"],
            "Due / Last Done": g["due"], "Who Closes": closer, "Status": g["status"].title(), "Pts": g["pts"]
        })
    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("---")
    ma_gaps = [g for g in gaps if g["who"] == "ma" and g["status"] == "open"]
    if ma_gaps:
        st.markdown("**📎 Upload Evidence (MA-closeable gaps):**")
        gap_select = st.selectbox("Select gap:", [f"{g['pname']} — {g['measure']}" for g in ma_gaps], key="qual_gap_select")
        doc_type = st.selectbox("Evidence Type:", ["Lab Result","Colonoscopy Report","Mammogram Report","Specialist Note","Hospital Record","Immunization Record"], key="qual_doc_type")
        st.date_input("Document Date:", key="qual_doc_date")
        st.file_uploader("Upload Document (PDF, JPG, PNG up to 10MB):", key="qual_upload")
        if st.button("📎 Submit Evidence (+5 pts)", key="qual_submit"):
            earn_points(5, f"Evidence uploaded for {gap_select}.")


def page_utilization():
    st.markdown('<div class="page-title">📊 Utilization & Referral Management</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Key utilization metrics with targets · Referral steering by quality and cost</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("ED Admits / 1,000", "65.9", "Target <55 · ↑ 19% above")
    c2.metric("IP Admits / 1,000", "82.4", "Target <70 · ↑ 17% above")
    c3.metric("SNF Days / 1,000", "410", "Target <380")
    c4.metric("Avg MLR", "89%", "Target <85% · $420K over")

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**🏥 Top Facilities by Cost**")
        fac_data = {
            "Facility": ["Riverside Comm. Hospital","Desert Regional Medical","Loma Linda University","Arrowhead Regional","St. Bernardine Medical"],
            "Admits": [142, 89, 76, 61, 44],
            "Avg Cost": ["$18,400","$12,100","$15,200","$16,800","$14,100"],
            "Quality": ["3.2⭐","4.1⭐","4.4⭐","3.6⭐","3.9⭐"],
            "Preferred": ["No","Yes","Yes","No","Yes"],
        }
        st.dataframe(pd.DataFrame(fac_data), use_container_width=True, hide_index=True)
    with col2:
        st.markdown("**🔀 Referral Steering — Specialists**")
        specialty = st.selectbox("Specialty:", ["Cardiology","Orthopedics","Nephrology","Pulmonology"], key="util_spec")
        ref_data = {
            "Cardiology": [("Dr. Patel, CV Associates","Low $","4.5⭐","In-Network"), ("Dr. Chen, HeartCare Grp","Mid $$","4.2⭐","In-Network"), ("Dr. Rodriguez, UCLA Health","High $$$","4.7⭐","OON")],
            "Orthopedics": [("Dr. Kim, Riverside Ortho","Low $","4.3⭐","In-Network"), ("Dr. Patel, Desert Ortho","Mid $$","4.0⭐","In-Network")],
            "Nephrology": [("Dr. Singh, Renal Care Grp","Low $","4.4⭐","In-Network")],
            "Pulmonology": [("Dr. Garcia, Pulm & Sleep","Low $","4.2⭐","In-Network")],
        }
        rows = [{"Specialist":n,"Cost":c,"Quality":q,"Network":net} for n,c,q,net in ref_data.get(specialty,[])]
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    st.markdown("**📈 ED Utilization Trend — Monthly**")
    months = ["Oct","Nov","Dec","Jan","Feb","Mar"]
    vals = [58.2, 61.4, 63.8, 60.1, 64.2, 65.9]
    fig = go.Figure(go.Bar(x=months, y=vals, marker_color=["#6B4080"]*5+["#C0392B"]))
    fig.add_hline(y=55, line_dash="dash", line_color="#2E8B57", annotation_text="Goal: 55")
    fig.update_layout(height=220, margin=dict(l=0,r=0,t=10,b=0), showlegend=False,
                      plot_bgcolor="white", paper_bgcolor="white",
                      yaxis=dict(gridcolor="#EDE9E3"))
    st.plotly_chart(fig, use_container_width=True)


def page_members():
    st.markdown('<div class="page-title">👥 Member Management</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Consolidated roster · Eligibility · Adds & Drops · Outreach tools</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Attributed", "2,347")
    c2.metric("New Adds (March)", "+21")
    c3.metric("Drops (March)", "-8")
    c4.metric("Eligibility Issues", "5", "Needs resolution")

    st.markdown("---")
    search = st.text_input("🔍 Search by name, DOB, MBI, plan...", key="member_search")
    col1, col2 = st.columns([1, 1])
    with col1:
        st.button("📤 Bulk Outreach", key="member_bulk")
    with col2:
        st.button("+ New Member Request", key="member_new")

    pts = PATIENTS
    if search:
        pts = [p for p in pts if search.lower() in p["name"].lower() or search.lower() in p["mbi"].lower()]

    rows = []
    for p in pts:
        el = "Eligible ✓" if p["eligible"] is True else "⚠️ Review" if p["eligible"] == "review" else "Pending"
        rows.append({
            "Member": p["name"], "DOB": p["dob"], "MBI": p["mbi"], "Plan": p["plan"],
            "Program": p["program"], "Eligibility": el, "PCP": p["pcp"],
            "Last Seen": p["lastVisit"], "AWV Due": p["awvDue"], "Risk": p["risk"]
        })
    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)

    with st.expander("👤 View Member Profile"):
        member_select = st.selectbox("Select member:", [p["name"] for p in PATIENTS], key="member_profile_select")
        p = next(x for x in PATIENTS if x["name"] == member_select)
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"**Name:** {p['name']}  \n**DOB:** {p['dob']}  \n**MBI:** {p['mbi']}")
            st.markdown(f"**Phone:** {p['phone']}  \n**Email:** {p['email']}")
            st.markdown(f"**Plan:** {p['plan']}  \n**Program:** {p['program']}  \n**PCP:** {p['pcp']}")
        with col2:
            st.markdown(f"**Risk Level:** {p['risk']}  \n**RAF Score:** {p['raf']}  \n**Open Gaps:** {p['openGaps']}  \n**AWV Status:** {p['awvDue']}")
            st.markdown(f"**Active Diagnoses:**  \n" + "  \n".join(p.get("dx",[])))
        if st.button("📞 Log Call (+3 pts)", key="member_call"):
            earn_points(3, f"Call logged for {p['name']}.")
        if st.button("📅 Schedule AWV (+1 pt)", key="member_awv"):
            earn_points(1, f"AWV scheduled for {p['name']}.")


def page_claims():
    st.markdown('<div class="page-title">💰 Claims & Revenue Cycle</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Submission status · Rejection analysis · Coding improvement</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Submitted MTD", "368")
    c2.metric("Paid / Accepted", "318", "86.4% acceptance rate")
    c3.metric("Rejected / Denied", "50", "$26,800 at risk")
    c4.metric("Pending Review", "14", "Avg 12 days pending")

    st.markdown("---")
    filter_status = st.radio("Filter Claims:", ["All", "Rejected", "Pending", "Paid"], horizontal=True)

    claims = CLAIMS_DATA
    if filter_status == "Rejected":
        claims = [c for c in claims if c["status"] == "rejected"]
    elif filter_status == "Pending":
        claims = [c for c in claims if c["status"] == "pending"]
    elif filter_status == "Paid":
        claims = [c for c in claims if c["status"] == "paid"]

    rows = [{
        "Claim ID": c["id"], "Patient": c["pt"], "DOS": c["dos"],
        "CPT": c["cpt"], "ICD-10": c["icd"], "Amount": f"${c['amount']}",
        "Payer": c["payer"], "Status": c["status"].title(), "Denial Reason": c["denial"] or "—"
    } for c in claims]
    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)

    rejected = [c for c in CLAIMS_DATA if c["status"] == "rejected"]
    if rejected:
        st.markdown("---")
        st.markdown("**🔁 Quick Rebill:**")
        claim_select = st.selectbox("Select rejected claim:", [f"{c['id']} — {c['pt']} ({c['payer']})" for c in rejected], key="claims_rebill_select")
        if st.button("📤 Queue for Rebill", key="claims_rebill"):
            st.success(f"Claim queued for rebill: {claim_select}")

    st.markdown("---")
    st.markdown("""<div class="ai-box">
    <strong>🤖 AI Coding Insights</strong><br><br>
    <strong>1. CKD Staging specificity</strong> — N18.9 used vs N18.3/N18.4. Proper staging adds ~$380/yr per patient across 18 claims.<br>
    <strong>2. T2DM with Complications</strong> — E11.65 not coded in 26 claims with documented hyperglycemia. Add during next AWV.<br>
    <strong>3. CHF Classification</strong> — I50.9 unspecified vs I50.32 (systolic chronic). Specificity improves RAF and shared savings.<br>
    <strong>4. G0438 Modifier 25</strong> — Missing on 18 same-day E&M claims. Add modifier 25 for proper bundling. Est. recovery: $9,800.
    </div>""", unsafe_allow_html=True)


def page_attestation():
    st.markdown('<div class="page-title">📋 Roster Attestation</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Verify provider demographics, EHR, and certifications · Quarterly · Earn 5 pts</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Attested This Quarter", "14")
    c2.metric("Overdue", "3", "Action required")
    c3.metric("Total Providers", "17")
    c4.metric("Roster Sync", "82%", "Last sync: 3/18/26")

    st.markdown("---")
    col1, col2 = st.columns([4, 1])
    with col2:
        st.button("+ Add New Provider", key="att_add_prov")

    rows = [{
        "Provider": p["name"], "NPI": p["npi"], "Specialty": p["spec"],
        "EHR / Version": p["ehr"], "PCMH Cert": p["pcmh"],
        "Programs": p["programs"], "Last Attestation": p["att"],
        "Status": "Complete ✓" if p["status"] == "done" else "Overdue ⚠️"
    } for p in PROVIDERS_ROSTER]
    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)

    overdue = [p for p in PROVIDERS_ROSTER if p["status"] == "overdue"]
    if overdue:
        st.markdown("**⚠️ Overdue Attestations:**")
        for p in overdue:
            col1, col2 = st.columns([4, 1])
            col1.markdown(f"**{p['name']}** — {p['spec']} · {p['ehr']}")
            if col2.button("Attest Now (+5 pts)", key=f"att_{p['npi']}"):
                earn_points(5, f"Attestation complete for {p['name']}.")


def page_wftracker():
    st.markdown('<div class="page-title">⏱️ Workflow Efficiency Tracker</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Track patient timestamps at each touchpoint · Identify bottlenecks · Improve throughput · March 20, 2026</div>', unsafe_allow_html=True)

    wfp = st.session_state.wf_patients

    def time_diff(t1, t2):
        if not t1 or not t2:
            return None
        try:
            h1, m1 = map(int, t1.split(":"))
            h2, m2 = map(int, t2.split(":"))
            return (h2*60+m2) - (h1*60+m1)
        except:
            return None

    complete = [p for p in wfp if p.get("checkin") and p.get("checkout")]
    avg_wait = sum(filter(None, [time_diff(p.get("checkin"), p.get("roomed")) for p in complete])) / max(len(complete),1)
    avg_room = sum(filter(None, [time_diff(p.get("roomed"), p.get("provIn")) for p in complete])) / max(len(complete),1)
    avg_prov = sum(filter(None, [time_diff(p.get("provIn"), p.get("provOut")) for p in complete])) / max(len(complete),1)
    avg_total = sum(filter(None, [time_diff(p.get("checkin"), p.get("checkout")) for p in complete])) / max(len(complete),1)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Patients Today", str(len(wfp)))
    c2.metric("Avg Total Visit Time", f"{round(avg_total)} min" if complete else "—")
    c3.metric("Avg Wait Room Time", f"{round(avg_wait)} min" if complete else "—", "Goal: <15 min")
    c4.metric("Completed Patients", str(len(complete)))

    st.markdown("---")
    col_a, col_b = st.columns([5, 1])
    with col_b:
        if st.button("⚡ Demo Fill", key="wf_demo"):
            for i, p in enumerate(st.session_state.wf_patients):
                if not p.get("checkin"):
                    base = 8*60 + 30 + i*35
                    p["checkin"] = f"{base//60:02d}:{(base-2)%60:02d}"
                    p["roomed"] = f"{(base+7)//60:02d}:{(base+7)%60:02d}"
                    p["provIn"] = f"{(base+14)//60:02d}:{(base+14)%60:02d}"
                    p["provOut"] = f"{(base+45)//60:02d}:{(base+45)%60:02d}"
                    p["checkout"] = f"{(base+50)//60:02d}:{(base+50)%60:02d}"
            st.rerun()

    st.markdown("**⏱️ Patient Timestamp Tracker**")
    cols = st.columns([1.5, 2.5, 2.5, 1.5, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2])
    headers = ["#", "Patient", "Visit Type", "Provider", "Appt", "Check-In", "MA Roomed", "Prov In", "Prov Out", "Check-Out"]
    for col, h in zip(cols, headers):
        col.markdown(f"**{h}**")

    for i, p in enumerate(st.session_state.wf_patients):
        cols = st.columns([1.5, 2.5, 2.5, 1.5, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2])
        cols[0].markdown(f"**{i+1}**")
        cols[1].markdown(p["name"])
        cols[2].markdown(f"*{p['type'][:20]}*")
        cols[3].markdown(p["provider"])
        cols[4].markdown(p["appt"])
        for j, field in enumerate(["checkin", "roomed", "provIn", "provOut", "checkout"]):
            val = p.get(field, "")
            new_val = cols[5+j].text_input("", value=val, key=f"wf_{p['id']}_{field}", label_visibility="collapsed")
            if new_val != val:
                st.session_state.wf_patients[i][field] = new_val

    if complete:
        st.markdown("---")
        st.markdown("**📊 Stage Duration Summary**")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Avg Wait Room", f"{round(avg_wait)} min", "Goal: <15 min")
        c2.metric("Avg MA Rooming", f"{round(avg_room)} min", "Goal: <10 min")
        c3.metric("Avg Provider Visit", f"{round(avg_prov)} min", "Goal: 20–40 min")
        c4.metric("Avg Total Visit", f"{round(avg_total)} min", "Goal: <60 min")

        st.markdown("**💡 Workflow Insights**")
        if avg_wait > 15:
            st.warning(f"🚨 **Wait room bottleneck:** Avg {round(avg_wait)} min (goal <15 min). Consider texting patients when room is ready to reduce lobby congestion.")
        if avg_room > 10:
            st.warning(f"⚠️ **MA rooming delay:** Avg {round(avg_room)} min. Pre-stage equipment before patient arrival to reduce setup time.")
        if avg_total > 60:
            st.warning(f"⏱️ **Total visit time exceeds goal:** {round(avg_total)} min vs 60 min target.")
        if avg_wait <= 15 and avg_room <= 10 and avg_total <= 60:
            st.success("✅ **Workflow on target!** All stage times within acceptable ranges.")


def page_staffperf():
    st.markdown('<div class="page-title">📈 Staff Performance Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Task completion, portal activity, and productivity by role · March 2026</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Tasks (MTD)", "312")
    c2.metric("Incentive $ Earned (Staff)", "$1,840")
    c3.metric("Chart Prep On-Time", "91%")
    c4.metric("AWV Completion vs Goal", "74%", "Goal: 85%")

    st.markdown("---")
    rows = [{
        "Staff Member": s["name"], "Role": s["role"], "Total Tasks": s["tasks"],
        "TOC Calls": s["toc"], "Chart Preps": s["chartprep"], "Gap Closures": s["gaps"],
        "Points": f"⭐ {s['pts']}", "Incentive Est.": s["est"], "Login": "🟢 Active" if s["login"] else "🔴 Not Today"
    } for s in STAFF]
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**📊 Tasks by Category (All Staff)**")
        cats = ["TOC Calls","Chart Prep","AWV Sched","Gap Closure","Claims"]
        vals = [52, 40, 44, 36, 26]
        fig = go.Figure(go.Bar(x=vals, y=cats, orientation="h", marker_color="#4A2B5C"))
        fig.update_layout(height=200, margin=dict(l=0,r=0,t=10,b=0), plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.markdown("**📅 Daily Portal Login Trend · March**")
        days = [f"Mar {d}" for d in range(14, 21)]
        logins = [14, 13, 14, 12, 15, 14, 14]
        fig2 = go.Figure(go.Bar(x=days, y=logins, marker_color=["#C9AEE0"]*6+["#4A2B5C"]))
        fig2.update_layout(height=200, margin=dict(l=0,r=0,t=10,b=0), plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig2, use_container_width=True)


def page_clinical():
    st.markdown('<div class="page-title">🩻 Clinical Performance</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Dr. Ana Ramirez · AMG Riverside · Patient encounter rates, utilization trends & benchmark comparisons</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([4, 1])
    with col2:
        if st.button("💼 Admin View →", key="clin_to_admin"):
            st.session_state.page = "prov_admin"; st.rerun()

    payer_opts = {"all":"All Payers","anthem":"Anthem MA","blueshield":"Blue Shield MA","lacare":"LA Care","wellcare":"Wellcare MA"}
    payer = st.radio("Payer View:", list(payer_opts.keys()), format_func=lambda x: payer_opts[x], horizontal=True, key="clin_payer")
    pd_data = PAYER_DATA[payer]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Patient Encounters (PMPY)", str(pd_data["encounters"]["pmpy"]))
    c2.metric("ED Admits / 1,000", str(pd_data["ed"]["adK"]), f"Goal: <{pd_data['ed']['goal']}")
    c3.metric("IP Admits / 1,000", str(pd_data["ed"]["ipAdK"]), f"IP ACR: {pd_data['ed']['ipAcr']}%")
    c4.metric("SNF Admits / 1,000", str(pd_data["snf"]["adK"]), f"ALOS: {pd_data['snf']['alos']} days")

    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**👥 Patient Encounter Rate (YTD)**")
        fig = dual_line_chart(pd_data["encounters"]["vals"], pd_data["encounters"]["pcp"],
                               "All Encounters", "PCP Only", "#2E6DA4", "#9B6BC8",
                               pd_data["encounters"]["months"])
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.markdown("**🚑 ED & Inpatient Admits / 1,000**")
        fig2 = dual_line_chart(pd_data["ed"]["ed"], pd_data["ed"]["ip"],
                                "ED Admits/K", "IP Admits/K", "#C0392B", "#6B4080",
                                pd_data["ed"]["months"], goal=pd_data["ed"]["goal"])
        st.plotly_chart(fig2, use_container_width=True)
    with col3:
        st.markdown("**🛏 SNF Admits / 1,000**")
        fig3 = mini_line_chart(pd_data["snf"]["adKvals"], "SNF Admits/K",
                                goal=pd_data["snf"]["goalAdK"], color="#D4821A",
                                months=pd_data["snf"]["months"])
        st.plotly_chart(fig3, use_container_width=True)

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**📊 Performance vs Benchmark**")
        metrics_data = [
            ("AWV Completion Rate", pd_data["awvRate"], pd_data["awvGoal"], "#2E6DA4", "%"),
            ("ED Admits / 1,000", pd_data["ed"]["adK"], pd_data["ed"]["goal"], "#C0392B", "/K"),
        ]
        for name, val, goal, color, unit in metrics_data:
            st.markdown(f"**{name}:** {val}{unit} (Goal: {goal}{unit})")
            fig_b = go.Figure(go.Bar(x=[val], orientation="h", marker_color=color,
                                     name=name, width=0.4))
            fig_b.add_vline(x=goal, line_dash="dash", line_color="#2E8B57")
            fig_b.update_layout(height=60, margin=dict(l=0,r=50,t=0,b=0),
                                 showlegend=False, plot_bgcolor="white", paper_bgcolor="white",
                                 xaxis=dict(showgrid=False, showticklabels=False),
                                 yaxis=dict(showticklabels=False))
            st.plotly_chart(fig_b, use_container_width=True)

        st.markdown(f"""<div class="ai-box">
        <strong>💡 Peer Ranking · {pd_data.get('label','')}:</strong><br>
        AWV Rate: {pd_data['awvRank']} in your ACO cohort<br>
        Star Rating: {pd_data['starRank']} in your IPA<br>
        {'Closing the AWV gap = ~$' + str(round((pd_data['awvGoal']-pd_data['awvRate'])*pd_data['lives']/100*112)) + ' additional incentive potential.' if pd_data['awvRate'] < pd_data['awvGoal'] else '✅ AWV rate on target for this payer. Focus on RAF specificity to drive shared savings.'}
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("**🏆 Peer Ranking Summary**")
        st.markdown(f"*Against 47 providers in your IPA/ACO — {pd_data.get('label','')}*")
        rank_items = [
            ("AWV Completion", f"{pd_data['awvRate']}%", pd_data["awvRank"]),
            ("Star Rating", f"{pd_data['starRating']}⭐", pd_data["starRank"]),
            ("RAF Score", str(pd_data["raf"]), "#8 of 47" if pd_data["raf"] > 1.2 else "#28 of 47"),
            ("ED Admits/K", str(pd_data["ed"]["adK"]), "Top Quartile" if pd_data["ed"]["adK"] < pd_data["ed"]["goal"] else "Below Median"),
        ]
        for label_, val, rank in rank_items:
            st.markdown(f"**{label_}:** {val} — *{rank}*")


def page_prov_admin():
    st.markdown('<div class="page-title">💼 Administrative & Financial Performance</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Dr. Ana Ramirez · AMG Riverside · Attribution, AWV rates, incentive dollars & payer program performance</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([4, 1])
    with col2:
        if st.button("🩻 Clinical View →", key="admin_to_clin"):
            st.session_state.page = "clinical"; st.rerun()

    payer_opts = {"all":"All Payers","anthem":"Anthem MA","blueshield":"Blue Shield MA","lacare":"LA Care","wellcare":"Wellcare MA"}
    payer = st.radio("Payer View:", list(payer_opts.keys()), format_func=lambda x: payer_opts[x], horizontal=True, key="admin_payer")
    pd_data = PAYER_DATA[payer]

    PAYER_INCENTIVES = [
        {"payer":"Anthem MA","lives":890,"awvRate":78,"awvEarned":4200,"hccEarned":2100,"sharedSavings":2800,"total":9100,"potential":14200,"pct":64},
        {"payer":"Blue Shield MA","lives":620,"awvRate":71,"awvEarned":2800,"hccEarned":1400,"sharedSavings":1200,"total":5400,"potential":10800,"pct":50},
        {"payer":"Wellcare MA","lives":320,"awvRate":76,"awvEarned":1640,"hccEarned":820,"sharedSavings":980,"total":3440,"potential":5600,"pct":61},
        {"payer":"LA Care","lives":510,"awvRate":68,"awvEarned":1800,"hccEarned":900,"sharedSavings":600,"total":3300,"potential":8200,"pct":40},
    ]
    total_earned = sum(p["total"] for p in PAYER_INCENTIVES)
    total_potential = sum(p["potential"] for p in PAYER_INCENTIVES)
    pct_earned = round(total_earned/total_potential*100)

    st.markdown(f"""<div class="incentive-hero">
      <div><div style="font-size:11px;text-transform:uppercase;letter-spacing:1.2px;opacity:.6;margin-bottom:4px">Total Incentive Dollars · YTD 2026</div>
      <div style="font-size:42px;font-weight:700;line-height:1">${total_earned:,}</div>
      <div style="font-size:13px;opacity:.65;margin-top:4px">of ${total_potential:,} potential across all payers · {pct_earned}% captured</div></div>
    </div>""", unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Patient Attribution", str(pd_data["lives"]) if payer != "all" else "2,340")
    c2.metric("AWV Rate", f"{pd_data['awvRate']}%", f"Goal: {pd_data['awvGoal']}% · Rank: {pd_data['awvRank']}")
    c3.metric("HCC RAF Score", str(pd_data["raf"]), f"Goal: {pd_data['rafGoal']} · Peer: {pd_data['rafPeer']}")
    c4.metric("Star Rating", f"{pd_data['starRating']} ⭐", f"Goal: {pd_data['starGoal']} · Rank: {pd_data['starRank']}")

    st.markdown("---")
    st.markdown("**💰 Provider Incentives — Breakdown by Payer**")
    show_pi = PAYER_INCENTIVES if payer == "all" else [p for p in PAYER_INCENTIVES if payer in p["payer"].lower().replace(" ","")]
    rows = [{
        "Payer": p["payer"], "Attribution": f"{p['lives']:,}", "AWV Rate": f"{p['awvRate']}%",
        "AWV Earned": f"${p['awvEarned']:,}", "HCC Earned": f"${p['hccEarned']:,}",
        "Shared Savings": f"${p['sharedSavings']:,}", "Total Earned": f"${p['total']:,}",
        "Potential": f"${p['potential']:,}", "% Captured": f"{p['pct']}%"
    } for p in show_pi]
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**✅ AWV Completion Trend**")
        fig = mini_line_chart([58,62,65,68,71,pd_data["awvRate"]], "AWV %", goal=pd_data["awvGoal"], color="#2E6DA4")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.markdown("**🧠 HCC RAF Score Trend**")
        fig2 = mini_line_chart([1.08,1.12,1.18,1.22,1.28,pd_data["raf"]], "RAF", goal=pd_data["rafGoal"], color="#4A2B5C")
        st.plotly_chart(fig2, use_container_width=True)
    with col3:
        st.markdown("**⭐ Star Rating Trend**")
        fig3 = mini_line_chart([2.6,2.7,2.9,3.0,3.1,pd_data["starRating"]], "Stars", goal=pd_data["starGoal"], color="#D4821A")
        st.plotly_chart(fig3, use_container_width=True)

    st.markdown("---")
    st.markdown("**💡 Maximize Your Incentive — Opportunities**")
    opportunities = [
        ("✅", "Complete 28 remaining AWVs this quarter", "All Payers", f"${28*100:,}"),
        ("🧠", "Improve ICD-10 specificity on 22 diabetic patients (E11.9 → E11.65)", "Anthem MA", "$3,200"),
        ("📋", "Close 14 remaining quality gaps (Provider-level)", "Blue Shield MA", "$1,400"),
        ("💊", "Statin prescriptions for 6 ASCVD patients — measure gap", "LA Care", "$600"),
    ]
    for icon, label_, pay, est in opportunities:
        col1, col2 = st.columns([5, 1])
        col1.markdown(f"**{icon} {label_}**  \n*{pay} · Estimated value: **{est}***")
        col2.button("Open →", key=f"opp_{label_[:15]}")


def page_mso():
    st.markdown('<div class="page-title">🏢 MSO Operations Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">High-level visibility across all markets · Q1 2026 · Astrana MSO Admin</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Active Practices", "124", "4 markets")
    c2.metric("Total Attributed Lives", "142K")
    c3.metric("Portal Active Users (30d)", "89%", "True task activity")
    c4.metric("Incentive $ Earned YTD", "$2.1M", "of $8.4M potential")

    st.markdown("---")
    st.markdown("**🗺️ Market Performance · Q1 2026**")
    markets = [
        {"Market":"Southern California","Sub":"LA / Inland Empire","Practices":48,"Lives":"62K","AWV Rate":"78%","Star Avg":"3.6⭐","Portal Use":"94%","Incentive":"$920K"},
        {"Market":"Connecticut (NE)","Sub":"Hartford / Bridgeport","Practices":22,"Lives":"28K","AWV Rate":"61%","Star Avg":"3.1⭐","Portal Use":"76%","Incentive":"$380K"},
        {"Market":"DMV Region (NE)","Sub":"DC / Maryland / Virginia","Practices":31,"Lives":"35K","AWV Rate":"66%","Star Avg":"3.3⭐","Portal Use":"81%","Incentive":"$520K"},
        {"Market":"Maryland MDPCP","Sub":"Baltimore / PG County","Practices":23,"Lives":"17K","AWV Rate":"54%","Star Avg":"2.9⭐","Portal Use":"68%","Incentive":"$280K"},
    ]
    df = pd.DataFrame(markets)
    st.dataframe(df, use_container_width=True, hide_index=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**🚨 Intervention Needed**")
        st.error("**Maryland MDPCP — AWV Rate: 54%**  \n23 practices, 17K lives · Q1 target was 65% · 11% gap")
        if st.button("View Maryland Practices", key="mso_md"):
            st.info("Drilling into Maryland practices...")
        st.warning("**Connecticut — Portal Adoption: 76%**  \nRoster data issues persisting — 4 practices flagged")
        if st.button("View Connecticut Practices", key="mso_ct"):
            st.info("Drilling into Connecticut practices...")
    with col2:
        st.markdown("**📊 Portal Usage by Role**")
        usage = [("MAs Daily Login","89%"),("Front Desk AWV Tool","76%"),("Providers Dashboard","61%"),
                 ("Mgrs Using Reports","83%"),("Billers Using Claims","42%"),("Attestations On-Time","94%")]
        for label_, val in usage:
            st.markdown(f"**{val}** — {label_}")


def page_incentiveadmin():
    st.markdown('<div class="page-title">⚙️ Incentive Rule Configuration</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Market leads set annual incentive rules · Budget-constrained by PMPM · Payer-agnostic point system</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Annual Budget", "$8.4M", "All markets & contracts")
    c2.metric("Task Library", "48 tasks", "Weighted by impact")
    c3.metric("Active Rules", "31", "Market/contract combos")

    st.markdown("---")
    st.markdown("**⚙️ Task Point Library**")
    tasks = [
        {"Task":"AWV Completed (G0438/G0439)","Role":"All Roles","Base Pts":10,"Impact":"High","Dollar Value":"$20–$100","Status":"Active ✓"},
        {"Task":"TOC Call — Patient Contacted","Role":"MA","Base Pts":3,"Impact":"High","Dollar Value":"$6–$15","Status":"Active ✓"},
        {"Task":"Quality Gap Closed w/ Evidence","Role":"MA","Base Pts":5,"Impact":"High","Dollar Value":"$10–$25","Status":"Active ✓"},
        {"Task":"Chart Prep Complete (by appt time)","Role":"MA","Base Pts":2,"Impact":"Medium","Dollar Value":"$4–$10","Status":"Active ✓"},
        {"Task":"AWV Scheduled (Front Desk)","Role":"Front Desk","Base Pts":1,"Impact":"Medium","Dollar Value":"$2–$5","Status":"Active ✓"},
        {"Task":"Roster Attestation Completed","Role":"Office Mgr","Base Pts":5,"Impact":"Medium","Dollar Value":"$10–$25","Status":"Active ✓"},
        {"Task":"HCC Code Documented in EHR","Role":"Provider","Base Pts":8,"Impact":"High","Dollar Value":"$16–$40","Status":"Active ✓"},
        {"Task":"PHQ-9 Depression Screen Completed","Role":"MA","Base Pts":3,"Impact":"Medium","Dollar Value":"$6–$15","Status":"Active ✓"},
    ]
    st.dataframe(pd.DataFrame(tasks), use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("**🗺️ Market Budget Allocation 2026**")
    budgets = [
        {"Market":"Southern CA","PMPM":"$12","Attribution":"62K lives","Budget":"~$744K","Program":"ACO REACH"},
        {"Market":"Connecticut","PMPM":"$10","Attribution":"28K lives","Budget":"~$280K","Program":"MSSP ACO"},
        {"Market":"DMV Region","PMPM":"$11","Attribution":"35K lives","Budget":"~$385K","Program":"Mixed"},
        {"Market":"Maryland MDPCP","PMPM":"$15","Attribution":"17K lives","Budget":"~$255K","Program":"MDPCP"},
    ]
    c1, c2, c3, c4 = st.columns(4)
    for col, b in zip([c1,c2,c3,c4], budgets):
        with col:
            st.markdown(f"""<div class="portal-card">
            <h4>{b['Market']}</h4>
            <div style="font-size:22px;font-weight:700;color:#4A2B5C;margin-bottom:4px">{b['PMPM']} PMPM</div>
            <div style="font-size:11px;color:#7A7068">{b['Attribution']}</div>
            <div style="font-size:11px;color:#7A7068">Budget: {b['Budget']}</div>
            <div style="font-size:11px;color:#7A7068">{b['Program']}</div>
            </div>""", unsafe_allow_html=True)
            st.button(f"Edit {b['Market']} Rules", key=f"inc_edit_{b['Market']}")


def page_provision():
    st.markdown('<div class="page-title">🔑 Practice Provisioning</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Set up roles, user access, and workflow views per practice</div>', unsafe_allow_html=True)

    practices = [
        {"name":"AMG Riverside","mkt":"Southern CA","ehr":"Elation","status":"Active","users":9},
        {"name":"Desert Valley Medical Group","mkt":"Southern CA","ehr":"Athena","status":"Active","users":6},
        {"name":"Hartford Family Practice","mkt":"Connecticut","ehr":"ECW","status":"Onboarding","users":3},
        {"name":"Bridgeport Internal Medicine","mkt":"Connecticut","ehr":"Epic","status":"Active","users":7},
    ]
    search = st.text_input("🔍 Search practice...", key="prov_search")
    st.button("+ Add New Practice", key="prov_add")

    for p in practices:
        if search and search.lower() not in p["name"].lower():
            continue
        with st.expander(f"{p['name']} — {p['status']}", expanded=False):
            col1, col2, col3, col4 = st.columns(4)
            col1.markdown(f"**Market**  \n{p['mkt']}")
            col2.markdown(f"**EHR**  \n{p['ehr']}")
            col3.markdown(f"**Users**  \n{p['users']}")
            col4.markdown(f"**Data Sync**  \n✅ Active")
            c1, c2, c3 = st.columns(3)
            c1.button(f"⚙️ Configure Roles", key=f"prov_roles_{p['name']}")
            c2.button(f"🗺️ Market Settings", key=f"prov_mkt_{p['name']}")
            c3.button(f"📊 Usage Report", key=f"prov_rpt_{p['name']}")


def page_resources():
    st.markdown('<div class="page-title">📚 Resources & Training</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Training videos, templates, assessments, and clinical guides</div>', unsafe_allow_html=True)

    resources = [
        ("🎥","Portal Training Videos","Role-specific walkthrough videos for every staff role","Watch Now"),
        ("📄","Assessment Templates","PHQ-9, HRA, SDOH screening, Mini-Cog, fall risk tools","Download"),
        ("📚","VBC Education Library","AWV coding guides, HCC tips, Stars optimization","Browse"),
        ("📋","AWV Quick Reference","G0438/G0439/G0402 billing codes, required elements cheat sheet","View"),
        ("🤖","AI Coding Assistant","Submit charts for AI-powered HCC capture suggestions","Open Tool"),
        ("📊","HEDIS Measure Guides","Evidence requirements for each quality measure","View Guides"),
    ]
    cols = st.columns(3)
    for i, (ico, title, desc, btn) in enumerate(resources):
        with cols[i % 3]:
            st.markdown(f"""<div class="portal-card" style="text-align:center;padding:20px">
            <div style="font-size:32px;margin-bottom:8px">{ico}</div>
            <div style="font-weight:700;font-size:13px;margin-bottom:4px">{title}</div>
            <div style="font-size:11px;color:#7A7068;margin-bottom:14px">{desc}</div>
            </div>""", unsafe_allow_html=True)
            st.button(btn, key=f"res_{title[:10]}", use_container_width=True)


# ─────────────────────────────────────────────
# ROUTER
# ─────────────────────────────────────────────
def main():
    render_sidebar()
    page = st.session_state.page

    pages = {
        "welcome": page_welcome,
        "dashboard": page_dashboard,
        "clinical": page_clinical,
        "prov_admin": page_prov_admin,
        "toc": page_toc,
        "chartprep": page_chartprep,
        "schedule": page_schedule,
        "awv": page_awv,
        "quality": page_quality,
        "utilization": page_utilization,
        "members": page_members,
        "claims": page_claims,
        "attestation": page_attestation,
        "wftracker": page_wftracker,
        "staffperf": page_staffperf,
        "mso": page_mso,
        "incentiveadmin": page_incentiveadmin,
        "provision": page_provision,
        "resources": page_resources,
    }

    fn = pages.get(page, page_welcome)
    fn()


if __name__ == "__main__":
    main()
