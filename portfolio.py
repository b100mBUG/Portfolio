import streamlit as st

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Were Fidel Castro | Portfolio",
    page_icon="🔱",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Global CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Rajdhani:wght@300;400;500;600;700&family=Orbitron:wght@400;700;900&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background-color: #010a0e !important;
    color: #c9f0ff !important;
    font-family: 'Rajdhani', sans-serif !important;
}

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse 80% 50% at 50% -10%, rgba(0,255,255,0.07) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 80%, rgba(0,100,255,0.05) 0%, transparent 60%),
        #010a0e !important;
}

/* Hide Streamlit chrome */
#MainMenu, footer, header, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"] { display: none !important; }

/* Scrollbar */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: #010a0e; }
::-webkit-scrollbar-thumb { background: #00ffe7; border-radius: 2px; }

/* ── Typography ── */
.orbitron { font-family: 'Orbitron', monospace !important; }
.mono     { font-family: 'Share Tech Mono', monospace !important; }
.rajdhani { font-family: 'Rajdhani', sans-serif !important; }

/* ── Hero Section ── */
.hero-wrapper {
    position: relative;
    padding: 80px 0 60px;
    text-align: center;
    overflow: hidden;
}

.hero-grid-line {
    position: absolute;
    left: 0; right: 0; top: 0; bottom: 0;
    background-image:
        linear-gradient(rgba(0,255,231,0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,255,231,0.03) 1px, transparent 1px);
    background-size: 40px 40px;
    pointer-events: none;
}

.hero-tag {
    display: inline-block;
    font-family: 'Share Tech Mono', monospace;
    font-size: 11px;
    color: #00ffe7;
    letter-spacing: 4px;
    text-transform: uppercase;
    border: 1px solid rgba(0,255,231,0.3);
    padding: 4px 16px;
    margin-bottom: 24px;
    background: rgba(0,255,231,0.05);
}

.hero-name {
    font-family: 'Orbitron', monospace;
    font-size: clamp(36px, 6vw, 72px);
    font-weight: 900;
    line-height: 1.05;
    color: #ffffff;
    text-transform: uppercase;
    letter-spacing: 2px;
    text-shadow:
        0 0 20px rgba(0,255,231,0.4),
        0 0 60px rgba(0,255,231,0.15);
}

.hero-name span {
    color: #00ffe7;
    text-shadow:
        0 0 10px #00ffe7,
        0 0 30px rgba(0,255,231,0.6),
        0 0 80px rgba(0,255,231,0.3);
}

.hero-tagline {
    font-family: 'Rajdhani', sans-serif;
    font-size: clamp(16px, 2.5vw, 22px);
    font-weight: 300;
    color: rgba(201,240,255,0.7);
    letter-spacing: 3px;
    margin-top: 16px;
    text-transform: uppercase;
}

.hero-divider {
    width: 120px;
    height: 1px;
    background: linear-gradient(90deg, transparent, #00ffe7, transparent);
    margin: 32px auto;
}

.hero-contact {
    display: flex;
    justify-content: center;
    gap: 32px;
    flex-wrap: wrap;
    margin-top: 8px;
}

.hero-contact a {
    font-family: 'Share Tech Mono', monospace;
    font-size: 12px;
    color: rgba(0,255,231,0.7);
    text-decoration: none;
    letter-spacing: 2px;
    transition: color 0.2s;
    display: flex;
    align-items: center;
    gap: 6px;
}

.hero-contact a:hover { color: #00ffe7; }

/* ── Section Headers ── */
.section-header {
    display: flex;
    align-items: center;
    gap: 16px;
    margin-bottom: 40px;
    margin-top: 20px;
}

.section-header-line {
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(0,255,231,0.4), transparent);
}

.section-title {
    font-family: 'Orbitron', monospace;
    font-size: 13px;
    font-weight: 700;
    color: #00ffe7;
    letter-spacing: 5px;
    text-transform: uppercase;
    white-space: nowrap;
}

.section-number {
    font-family: 'Share Tech Mono', monospace;
    font-size: 11px;
    color: rgba(0,255,231,0.4);
    letter-spacing: 2px;
}

/* ── About Section ── */
.about-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 40px;
    align-items: start;
}

.about-text {
    font-family: 'Rajdhani', sans-serif;
    font-size: 18px;
    font-weight: 400;
    line-height: 1.8;
    color: rgba(201,240,255,0.8);
}

.about-text strong {
    color: #00ffe7;
    font-weight: 600;
}

.stat-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
}

.stat-box {
    border: 1px solid rgba(0,255,231,0.15);
    background: rgba(0,255,231,0.03);
    padding: 20px;
    position: relative;
    overflow: hidden;
}

.stat-box::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 3px; height: 100%;
    background: #00ffe7;
}

.stat-number {
    font-family: 'Orbitron', monospace;
    font-size: 32px;
    font-weight: 900;
    color: #00ffe7;
    line-height: 1;
    text-shadow: 0 0 20px rgba(0,255,231,0.5);
}

.stat-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 10px;
    color: rgba(201,240,255,0.5);
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-top: 6px;
}

/* ── Skills ── */
.skills-container {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
}

.skill-pill {
    font-family: 'Share Tech Mono', monospace;
    font-size: 12px;
    letter-spacing: 1.5px;
    padding: 8px 18px;
    border: 1px solid rgba(0,255,231,0.25);
    background: rgba(0,255,231,0.04);
    color: rgba(201,240,255,0.85);
    transition: all 0.2s;
    position: relative;
    overflow: hidden;
}

.skill-pill::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0;
    width: 100%; height: 1px;
    background: #00ffe7;
    transform: scaleX(0);
    transform-origin: left;
    transition: transform 0.3s;
}

.skill-pill:hover {
    border-color: #00ffe7;
    color: #00ffe7;
    background: rgba(0,255,231,0.08);
    box-shadow: 0 0 15px rgba(0,255,231,0.1);
}

.skill-pill:hover::after { transform: scaleX(1); }

/* ── Project Cards ── */
.projects-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
    gap: 24px;
}

.project-card {
    border: 1px solid rgba(0,255,231,0.12);
    background: rgba(0,255,231,0.02);
    padding: 28px;
    position: relative;
    overflow: hidden;
    transition: all 0.3s;
}

.project-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, #00ffe7, transparent);
    opacity: 0;
    transition: opacity 0.3s;
}

.project-card:hover {
    border-color: rgba(0,255,231,0.35);
    background: rgba(0,255,231,0.05);
    box-shadow:
        0 0 30px rgba(0,255,231,0.06),
        inset 0 0 30px rgba(0,255,231,0.02);
    transform: translateY(-2px);
}

.project-card:hover::before { opacity: 1; }

.project-card-corner {
    position: absolute;
    top: 0; right: 0;
    width: 20px; height: 20px;
    border-top: 2px solid #00ffe7;
    border-right: 2px solid #00ffe7;
}

.project-type-badge {
    font-family: 'Share Tech Mono', monospace;
    font-size: 9px;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #00ffe7;
    opacity: 0.6;
    margin-bottom: 12px;
}

.project-name {
    font-family: 'Orbitron', monospace;
    font-size: 16px;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 10px;
    letter-spacing: 1px;
}

.project-desc {
    font-family: 'Rajdhani', sans-serif;
    font-size: 15px;
    font-weight: 400;
    color: rgba(201,240,255,0.65);
    line-height: 1.6;
    margin-bottom: 16px;
}

.project-tech-row {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

.project-tech-tag {
    font-family: 'Share Tech Mono', monospace;
    font-size: 10px;
    letter-spacing: 1px;
    color: rgba(0,255,231,0.7);
    border: 1px solid rgba(0,255,231,0.2);
    padding: 3px 10px;
    background: rgba(0,255,231,0.04);
}

.status-dot {
    display: inline-block;
    width: 6px; height: 6px;
    border-radius: 50%;
    background: #00ffe7;
    box-shadow: 0 0 6px #00ffe7;
    margin-right: 8px;
    animation: pulse-dot 2s infinite;
}

@keyframes pulse-dot {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.3; }
}

.live-badge {
    font-family: 'Share Tech Mono', monospace;
    font-size: 9px;
    letter-spacing: 2px;
    color: #00ffe7;
    display: flex;
    align-items: center;
    margin-bottom: 8px;
}

/* ── Timeline / Education ── */
.timeline-item {
    display: grid;
    grid-template-columns: 120px 1fr;
    gap: 24px;
    padding: 24px 0;
    border-bottom: 1px solid rgba(0,255,231,0.08);
    position: relative;
}

.timeline-item::before {
    content: '';
    position: absolute;
    left: 110px;
    top: 0; bottom: 0;
    width: 1px;
    background: rgba(0,255,231,0.15);
}

.timeline-year {
    font-family: 'Share Tech Mono', monospace;
    font-size: 11px;
    letter-spacing: 2px;
    color: rgba(0,255,231,0.5);
    padding-top: 4px;
    text-align: right;
}

.timeline-dot {
    position: absolute;
    left: 106px; top: 28px;
    width: 8px; height: 8px;
    border: 1px solid #00ffe7;
    background: #00ffe7;
    box-shadow: 0 0 10px #00ffe7;
}

.timeline-title {
    font-family: 'Orbitron', monospace;
    font-size: 14px;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: 1px;
    margin-bottom: 6px;
}

.timeline-sub {
    font-family: 'Rajdhani', sans-serif;
    font-size: 15px;
    color: rgba(201,240,255,0.6);
    letter-spacing: 1px;
}

/* ── Contact Section ── */
.contact-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
    gap: 20px;
}

.contact-card {
    border: 1px solid rgba(0,255,231,0.15);
    background: rgba(0,255,231,0.02);
    padding: 24px;
    text-align: center;
    transition: all 0.3s;
    position: relative;
    overflow: hidden;
}

.contact-card::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0;
    width: 100%; height: 2px;
    background: #00ffe7;
    transform: scaleX(0);
    transition: transform 0.3s;
}

.contact-card:hover {
    border-color: rgba(0,255,231,0.4);
    background: rgba(0,255,231,0.05);
    box-shadow: 0 0 20px rgba(0,255,231,0.08);
}

.contact-card:hover::after { transform: scaleX(1); }

.contact-icon { font-size: 28px; margin-bottom: 12px; }

.contact-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 10px;
    letter-spacing: 3px;
    color: rgba(0,255,231,0.5);
    text-transform: uppercase;
    margin-bottom: 8px;
}

.contact-value {
    font-family: 'Rajdhani', sans-serif;
    font-size: 15px;
    font-weight: 500;
    color: rgba(201,240,255,0.85);
    word-break: break-all;
}

/* ── Nav ── */
.nav-bar {
    display: flex;
    justify-content: center;
    gap: 8px;
    padding: 16px 0 8px;
    flex-wrap: wrap;
}

.nav-item {
    font-family: 'Share Tech Mono', monospace;
    font-size: 11px;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: rgba(201,240,255,0.45);
    padding: 6px 20px;
    border: 1px solid rgba(0,255,231,0.08);
    cursor: default;
    transition: all 0.2s;
}

.nav-item:hover, .nav-item.active {
    color: #00ffe7;
    border-color: rgba(0,255,231,0.3);
    background: rgba(0,255,231,0.05);
}

/* ── Footer ── */
.footer {
    text-align: center;
    padding: 40px 0;
    border-top: 1px solid rgba(0,255,231,0.08);
    margin-top: 60px;
}

.footer-text {
    font-family: 'Share Tech Mono', monospace;
    font-size: 11px;
    letter-spacing: 3px;
    color: rgba(0,255,231,0.3);
    text-transform: uppercase;
}

/* ── Utility ── */
.spacer { margin: 60px 0; }
.spacer-sm { margin: 30px 0; }

.glitch-line {
    width: 100%;
    height: 1px;
    background: linear-gradient(90deg,
        transparent 0%,
        rgba(0,255,231,0.08) 20%,
        rgba(0,255,231,0.25) 50%,
        rgba(0,255,231,0.08) 80%,
        transparent 100%);
    margin: 48px 0;
}

.highlight-box {
    border-left: 2px solid #00ffe7;
    padding: 16px 24px;
    background: rgba(0,255,231,0.04);
    margin: 16px 0;
}

.highlight-text {
    font-family: 'Rajdhani', sans-serif;
    font-size: 16px;
    color: rgba(201,240,255,0.75);
    line-height: 1.7;
}

/* Streamlit element overrides */
div[data-testid="stVerticalBlock"] > div { background: transparent !important; }
.stTabs [data-baseweb="tab-list"] {
    background: transparent !important;
    gap: 8px;
    border-bottom: 1px solid rgba(0,255,231,0.15) !important;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 11px !important;
    letter-spacing: 3px !important;
    text-transform: uppercase !important;
    color: rgba(201,240,255,0.45) !important;
    background: transparent !important;
    border: none !important;
    padding: 10px 20px !important;
}
.stTabs [aria-selected="true"] {
    color: #00ffe7 !important;
    border-bottom: 2px solid #00ffe7 !important;
}
.stTabs [data-baseweb="tab-panel"] { padding-top: 32px !important; }
</style>
""", unsafe_allow_html=True)

# ── DATA ───────────────────────────────────────────────────────────────────────

BACKENDS = [
    {
        "name": "TeleTuition",
        "desc": "Backend for a full-scale educational video sharing platform. Handles content delivery, user management, and course workflows.",
        "tech": ["FastAPI", "PostgreSQL", "SQLAlchemy", "JWT", "Render"],
        "type": "Education Platform",
    },
    {
        "name": "CheckMate",
        "desc": "Backend for remote sales data collection — empowering salesmen to log, submit and track deals from the field in real time.",
        "tech": ["FastAPI", "PostgreSQL", "SQLAlchemy", "JWT", "Rate Limiting"],
        "type": "Sales Intelligence",
    },
    {
        "name": "NextDoor",
        "desc": "Location-aware house rental discovery backend. Finds available rental properties closest to a user's current location.",
        "tech": ["FastAPI", "PostgreSQL", "Geolocation", "Pagination", "Neon"],
        "type": "Real Estate",
    },
    {
        "name": "ShopUp",
        "desc": "Backend for an online window-shopping and price comparison engine. Aggregates listings and compares prices across stores.",
        "tech": ["FastAPI", "SQLAlchemy", "PostgreSQL", "JWT", "Render"],
        "type": "E-Commerce",
    },
]

MOBILE_APPS = [
    {
        "name": "NeptuneHMS",
        "desc": "A fully-fledged Hospital Management System. Manages patients, doctors, appointments, billing, and medical records.",
        "tech": ["KivyMD 2.0.1", "MD3", "FastAPI Backend", "PostgreSQL"],
        "type": "Healthcare",
        "platform": "Desktop",
    },
    {
        "name": "NeptunePOS",
        "desc": "A fully-fledged Point of Sale system for retail stores. Handles inventory, sales, receipts, and reporting.",
        "tech": ["KivyMD 2.0.1", "MD3", "SQLite", "Reporting"],
        "type": "Retail",
        "platform": "Desktop (.exe)",
    },
    {
        "name": "NextDoor Mobile",
        "desc": "Mobile client for the NextDoor rental platform. Browse, filter, and contact landlords for nearby houses.",
        "tech": ["KivyMD 2.0.1", "MD3", "NextDoor API", "Geolocation"],
        "type": "Real Estate",
        "platform": "Android (.apk)",
    },
    {
        "name": "CheckMate Mobile",
        "desc": "Field sales collection tool. Salesmen submit visit reports, deal statuses, and client notes directly from their phones.",
        "tech": ["KivyMD 2.0.1", "MD3", "CheckMate API", "JWT"],
        "type": "Sales",
        "platform": "Android (.apk)",
    },
    {
        "name": "CheckMate Admin",
        "desc": "Admin dashboard for the CheckMate ecosystem. Managers monitor team performance, deals, and field activity in real time.",
        "tech": ["KivyMD 2.0.1", "MD3", "CheckMate API", "Analytics"],
        "type": "Admin Dashboard",
        "platform": "Desktop (.exe)",
    },
    {
        "name": "ShopUp Mobile",
        "desc": "Mobile window-shopping app. Browse products across stores and instantly compare prices before making a purchase.",
        "tech": ["KivyMD 2.0.1", "MD3", "ShopUp API", "Search"],
        "type": "E-Commerce",
        "platform": "Android (.apk)",
    },
]

DATA_PROJECTS = [
    {
        "name": "SimpleDataPipeline",
        "desc": "An interactive data cleaning pipeline. Upload messy CSVs or Excel files, apply transformations, and export clean data — no code required.",
        "tech": ["Streamlit", "Pandas", "OpenPyXL", "NumPy"],
        "type": "Data Engineering",
    },
    {
        "name": "Clinic Analytics Dashboard",
        "desc": "A comprehensive analytics dashboard for medical clinics. Visualises patient trends, appointment volumes, and revenue metrics.",
        "tech": ["Streamlit", "Pandas", "Plotly", "SQL"],
        "type": "Healthcare Analytics",
    },
]

SKILLS = {
    "Backend": ["Python", "FastAPI", "SQLAlchemy", "PostgreSQL", "JWT Auth", "Rate Limiting", "Pagination", "REST APIs", "Neon DB", "Render"],
    "Frontend / Mobile": ["KivyMD 2.0.1", "Material Design 3", "Android APK", "Desktop (.exe)", "Responsive UI"],
    "Data": ["Pandas", "SQL", "Streamlit", "Data Cleaning", "Excel / CSV", "Data Visualization", "Plotly"],
    "Tools": ["Git", "GitHub", "Postman", "VS Code", "Linux CLI"],
}

# ── LAYOUT ─────────────────────────────────────────────────────────────────────
MAX_W = 1100

def section_header(number, title):
    st.markdown(f"""
    <div class="section-header">
        <span class="section-number">{number}</span>
        <span class="section-title">{title}</span>
        <div class="section-header-line"></div>
    </div>
    """, unsafe_allow_html=True)

def project_card(p, show_platform=False):
    platform_html = f'<div class="live-badge"><span class="status-dot"></span>{p.get("platform","LIVE")}</div>' if show_platform else '<div class="live-badge"><span class="status-dot"></span>LIVE ON RENDER</div>'
    tech_tags = "".join([f'<span class="project-tech-tag">{t}</span>' for t in p["tech"]])
    st.markdown(f"""
    <div class="project-card">
        <div class="project-card-corner"></div>
        <div class="project-type-badge">{p["type"]}</div>
        {platform_html}
        <div class="project-name">{p["name"]}</div>
        <div class="project-desc">{p["desc"]}</div>
        <div class="project-tech-row">{tech_tags}</div>
    </div>
    """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# HERO
# ═══════════════════════════════════════════════════════════════════════════════
_, hero_col, _ = st.columns([1, 10, 1])
with hero_col:
    st.markdown("""
    <div class="hero-wrapper">
        <div class="hero-grid-line"></div>
        <div class="hero-tag">⚡ Portfolio v1.0 — 2026</div>
        <div class="hero-name">Were <span>Fidel</span> Castro</div>
        <div class="hero-tagline">Python Fullstack Developer &nbsp;|&nbsp; Data Scientist</div>
        <div class="hero-divider"></div>
        <div class="hero-contact">
            <a href="mailto:werecastro2006@gmail.com">✉ werecastro2006@gmail.com</a>
            <a href="https://github.com/b100mBUG" target="_blank">⌥ github.com/b100mBUG</a>
            <a href="#">◈ Egerton University — CS, Year 1</a>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# MAIN CONTENT
# ═══════════════════════════════════════════════════════════════════════════════
_, main, _ = st.columns([1, 10, 1])
with main:

    # ── NAV TABS ────────────────────────────────────────────────────────────────
    tab_about, tab_backend, tab_apps, tab_data, tab_contact = st.tabs([
        "ABOUT",
        "BACKEND APIS",
        "APPS",
        "DATA PROJECTS",
        "CONTACT",
    ])

    # ══════════════════════════════════════════════════════
    # TAB 1 — ABOUT
    # ══════════════════════════════════════════════════════
    with tab_about:
        section_header("01", "ABOUT ME")

        st.markdown("""
        <div class="about-grid">
            <div>
                <div class="about-text">
                    I'm a <strong>Year 1 Computer Science student</strong> at Egerton University with a
                    production-level portfolio that goes far beyond the classroom.
                    <br><br>
                    I build <strong>end-to-end systems</strong> — from blazing-fast FastAPI backends
                    running live on Render with real PostgreSQL databases, to polished
                    Android APKs and desktop apps using KivyMD's Material Design 3.
                    <br><br>
                    I don't just write code — I <strong>ship products</strong>.
                    Seven live backends. Five Android apps. Two desktop applications.
                    All connected. All production-ready.
                </div>
            </div>
            <div>
                <div class="stat-grid">
                    <div class="stat-box">
                        <div class="stat-number">7</div>
                        <div class="stat-label">Live Backends</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-number">5</div>
                        <div class="stat-label">Android APKs</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-number">2</div>
                        <div class="stat-label">Desktop Apps</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-number">3+</div>
                        <div class="stat-label">Data Projects</div>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="glitch-line"></div>', unsafe_allow_html=True)

        section_header("02", "SKILLS & STACK")

        for category, skills in SKILLS.items():
            st.markdown(f"""
            <div style="margin-bottom: 24px;">
                <div style="font-family: 'Share Tech Mono', monospace; font-size: 10px;
                            letter-spacing: 3px; color: rgba(0,255,231,0.5);
                            text-transform: uppercase; margin-bottom: 12px;">
                    {category}
                </div>
                <div class="skills-container">
                    {"".join([f'<span class="skill-pill">{s}</span>' for s in skills])}
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('<div class="glitch-line"></div>', unsafe_allow_html=True)

        section_header("03", "EDUCATION")

        st.markdown("""
        <div class="timeline-item">
            <div class="timeline-year">2025 — NOW</div>
            <div>
                <div class="timeline-dot"></div>
                <div class="timeline-title">BSc. Computer Science</div>
                <div class="timeline-sub">Egerton University &nbsp;·&nbsp; Year 1</div>
            </div>
        </div>
        <div style="margin-bottom: 40px;"></div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="highlight-box">
            <div class="highlight-text">
                While they are still learning syntax, I'm deploying
                full-stack applications to production — building real tools that solve real problems.
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════
    # TAB 2 — BACKEND APIs
    # ══════════════════════════════════════════════════════
    with tab_backend:
        section_header("04", "FASTAPI BACKENDS")

        st.markdown("""
        <div class="highlight-box" style="margin-bottom: 32px;">
            <div class="highlight-text">
                All backends are <strong style="color:#00ffe7;">live on Render</strong>,
                backed by <strong style="color:#00ffe7;">PostgreSQL on Neon</strong>,
                secured with <strong style="color:#00ffe7;">JWT authentication</strong>,
                and built with rate limiting + pagination as standard.
            </div>
        </div>
        """, unsafe_allow_html=True)

        cols = st.columns(2)
        for i, p in enumerate(BACKENDS):
            with cols[i % 2]:
                project_card(p)
                st.markdown("<div style='margin-bottom:16px'></div>", unsafe_allow_html=True)

        st.markdown('<div class="glitch-line"></div>', unsafe_allow_html=True)

        st.markdown("""
        <div style="display:flex; flex-wrap:wrap; gap:32px; justify-content:center; padding: 20px 0;">
            <div style="text-align:center;">
                <div style="font-family:'Orbitron',monospace; font-size:28px; font-weight:900; color:#00ffe7; text-shadow: 0 0 20px rgba(0,255,231,0.5);">JWT</div>
                <div style="font-family:'Share Tech Mono',monospace; font-size:10px; letter-spacing:2px; color:rgba(201,240,255,0.45); margin-top:6px;">AUTHENTICATION</div>
            </div>
            <div style="text-align:center;">
                <div style="font-family:'Orbitron',monospace; font-size:28px; font-weight:900; color:#00ffe7; text-shadow: 0 0 20px rgba(0,255,231,0.5);">NEON</div>
                <div style="font-family:'Share Tech Mono',monospace; font-size:10px; letter-spacing:2px; color:rgba(201,240,255,0.45); margin-top:6px;">POSTGRESQL</div>
            </div>
            <div style="text-align:center;">
                <div style="font-family:'Orbitron',monospace; font-size:28px; font-weight:900; color:#00ffe7; text-shadow: 0 0 20px rgba(0,255,231,0.5);">RENDER</div>
                <div style="font-family:'Share Tech Mono',monospace; font-size:10px; letter-spacing:2px; color:rgba(201,240,255,0.45); margin-top:6px;">DEPLOYMENT</div>
            </div>
            <div style="text-align:center;">
                <div style="font-family:'Orbitron',monospace; font-size:28px; font-weight:900; color:#00ffe7; text-shadow: 0 0 20px rgba(0,255,231,0.5);">ORM</div>
                <div style="font-family:'Share Tech Mono',monospace; font-size:10px; letter-spacing:2px; color:rgba(201,240,255,0.45); margin-top:6px;">SQLALCHEMY</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════
    # TAB 3 — APPS
    # ══════════════════════════════════════════════════════
    with tab_apps:
        section_header("05", "MOBILE & DESKTOP APPS")

        st.markdown("""
        <div class="highlight-box" style="margin-bottom: 32px;">
            <div class="highlight-text">
                Built with <strong style="color:#00ffe7;">KivyMD 2.0.1</strong> using
                <strong style="color:#00ffe7;">Material Design 3</strong>.
                Apps ship as <strong style="color:#00ffe7;">Android APKs</strong> and
                <strong style="color:#00ffe7;">Windows .exe</strong> binaries —
                all connected to live FastAPI backends.
            </div>
        </div>
        """, unsafe_allow_html=True)

        cols = st.columns(2)
        for i, p in enumerate(MOBILE_APPS):
            with cols[i % 2]:
                project_card(p, show_platform=True)
                st.markdown("<div style='margin-bottom:16px'></div>", unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════
    # TAB 4 — DATA PROJECTS
    # ══════════════════════════════════════════════════════
    with tab_data:
        section_header("06", "DATA PROJECTS")

        st.markdown("""
        <div class="highlight-box" style="margin-bottom: 32px;">
            <div class="highlight-text">
                Data pipelines and analytics dashboards built with
                <strong style="color:#00ffe7;">Python, Pandas, SQL, and Streamlit</strong>.
                From raw messy CSVs to clean, interactive visual insights.
            </div>
        </div>
        """, unsafe_allow_html=True)

        cols = st.columns(2)
        for i, p in enumerate(DATA_PROJECTS):
            with cols[i % 2]:
                tech_tags = "".join([f'<span class="project-tech-tag">{t}</span>' for t in p["tech"]])
                st.markdown(f"""
                <div class="project-card">
                    <div class="project-card-corner"></div>
                    <div class="project-type-badge">{p["type"]}</div>
                    <div class="project-name">{p["name"]}</div>
                    <div class="project-desc">{p["desc"]}</div>
                    <div class="project-tech-row">{tech_tags}</div>
                </div>
                """, unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════
    # TAB 5 — CONTACT
    # ══════════════════════════════════════════════════════
    with tab_contact:
        section_header("07", "GET IN TOUCH")

        st.markdown("""
        <div style="text-align:center; margin-bottom: 40px;">
            <div style="font-family:'Rajdhani',sans-serif; font-size:20px;
                        color:rgba(201,240,255,0.65); letter-spacing:2px; line-height:1.8;">
                Open to <span style="color:#00ffe7;">internships</span>,
                <span style="color:#00ffe7;">freelance contracts</span>,
                and <span style="color:#00ffe7;">collaborations</span>.<br>
                Let's build something that matters.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="contact-grid">
            <div class="contact-card">
                <div class="contact-icon">✉</div>
                <div class="contact-label">Email</div>
                <div class="contact-value">werecastro2006@gmail.com</div>
            </div>
            <div class="contact-card">
                <div class="contact-icon">⌥</div>
                <div class="contact-label">GitHub</div>
                <div class="contact-value">github.com/b100mBUG</div>
            </div>
            <div class="contact-card">
                <div class="contact-icon">◈</div>
                <div class="contact-label">University</div>
                <div class="contact-value">Egerton University<br>BSc. Computer Science</div>
            </div>
            <div class="contact-card">
                <div class="contact-icon">◉</div>
                <div class="contact-label">Location</div>
                <div class="contact-value">Kenya 🇰🇪<br>Open to Remote</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="glitch-line"></div>', unsafe_allow_html=True)

        st.markdown("""
        <div class="highlight-box" style="text-align:center;">
            <div class="highlight-text" style="text-align:center;">
                <strong style="color:#00ffe7;">Available for internships starting April 2026.</strong><br>
                Backend development · Mobile apps · Data analytics · Full-stack systems
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── FOOTER ──────────────────────────────────────────────────────────────────
    st.markdown("""
    <div class="footer">
        <div class="footer-text">
            ⚡ Were Fidel Castro &nbsp;·&nbsp; Built with Streamlit &nbsp;·&nbsp; 2026
        </div>
    </div>
    """, unsafe_allow_html=True)
