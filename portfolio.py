"""
Hitik Mehuriya — Portfolio
Run: streamlit run portfolio_responsive.py
"""
import streamlit as st

st.set_page_config(
    page_title="Hitik Mehuriya | API v1.0",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;600;700&family=Syne:wght@400;700;800&display=swap');

html, body, [class*="css"], .stApp {
    background-color: #0a0c0f !important;
    color: #c9d4e0 !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 13px !important;
}

#MainMenu, footer, header { visibility: hidden; }

.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}

[data-testid="stVerticalBlock"] { gap: 0 !important; }
[data-testid="stVerticalBlockBorderWrapper"] { padding: 0 !important; margin: 0 !important; }
.stMarkdown { margin: 0 !important; padding: 0 !important; }
.stMarkdown p { margin: 0 !important; }

div[data-testid="stHorizontalBlock"] { gap: 12px !important; }
div[data-testid="stHorizontalBlock"] > div { padding: 0 !important; }

/* ── TOP BAR ── */
.topbar {
    position: sticky;
    top: 0;
    z-index: 999;
    background: rgba(10,12,15,0.96);
    border-bottom: 1px solid #1e2730;
    padding: 14px 48px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    backdrop-filter: blur(12px);
    flex-wrap: wrap;
    gap: 10px;
}
.topbar-left { display: flex; align-items: center; gap: 14px; }
.api-badge {
    background: #f59e0b;
    color: #0a0c0f;
    font-size: 10px;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 3px;
    letter-spacing: 0.08em;
}
.topbar-title {
    font-family: 'Syne', sans-serif;
    font-size: 17px;
    font-weight: 800;
    color: #e8edf5;
}
.topbar-sub { font-size: 11px; color: #4a5568; }
.topbar-nav { display: flex; gap: 4px; flex-wrap: wrap; }
.nav-link {
    font-size: 11px;
    color: #4a5568;
    padding: 5px 12px;
    border-radius: 4px;
    border: 1px solid transparent;
    cursor: pointer;
    text-decoration: none;
    transition: all 0.2s;
}
.nav-link:hover { color: #f59e0b !important; border-color: #263040; background: rgba(245,158,11,0.08); }
a.nav-link, a.nav-link:link, a.nav-link:visited,
.topbar a, .topbar a:link, .topbar a:visited {
    color: #4a5568 !important;
    text-decoration: none !important;
    font-size: 11px !important;
    font-family: 'JetBrains Mono', monospace !important;
}
a.nav-link:hover, .topbar a:hover {
    color: #f59e0b !important;
    text-decoration: none !important;
}
.nav-link .method { color: #22d3a0; margin-right: 4px; }
.nav-link .method-post-nav { color: #f59e0b; margin-right: 4px; }
.status-pill {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    color: #22d3a0;
    border: 1px solid #0f6b50;
    padding: 4px 12px;
    border-radius: 100px;
    background: rgba(34,211,160,0.06);
    white-space: nowrap;
}
.status-dot {
    width: 7px; height: 7px;
    border-radius: 50%;
    background: #22d3a0;
    animation: pulse 2s infinite;
    display: inline-block;
    flex-shrink: 0;
}
@keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.25} }

/* ── SECTIONS ── */
.section-wrap {
    max-width: 1100px;
    margin: 0 auto;
    padding: 64px 48px;
    border-bottom: 1px solid #1e2730;
}

/* ── HERO ── */
.hero-wrap {
    max-width: 1100px;
    margin: 0 auto;
    padding: 80px 48px 64px;
    border-bottom: 1px solid #1e2730;
}
.hero-label {
    font-size: 11px;
    color: #f59e0b;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 10px;
}
.hero-label::before { content: ''; display:inline-block; width:20px; height:1px; background:#f59e0b; }
.hero-name {
    font-family: 'Syne', sans-serif;
    font-size: 80px;
    font-weight: 800;
    line-height: 1;
    letter-spacing: -0.03em;
    color: #e8edf5;
    margin-bottom: 10px;
}
.hero-name span { color: #f59e0b; }
.hero-tagline {
    font-size: 13px;
    color: #4a5568;
    max-width: 480px;
    margin-bottom: 36px;
    line-height: 1.7;
}
.hero-tagline em { color: #22d3a0; font-style: normal; }

/* ── JSON BLOCK ── */
.json-block {
    background: #0f1318;
    border: 1px solid #1e2730;
    border-radius: 8px;
    padding: 20px 24px;
    position: relative;
    overflow: hidden;
    margin-bottom: 20px;
    overflow-x: auto;
}
.json-block::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, #f59e0b, transparent);
    opacity: 0.4;
}
.json-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 14px;
    padding-bottom: 12px;
    border-bottom: 1px solid #1e2730;
    font-size: 12px;
    flex-wrap: wrap;
}
.method-get {
    background: rgba(96,165,250,0.12);
    color: #60a5fa;
    border: 1px solid rgba(96,165,250,0.3);
    padding: 3px 8px;
    border-radius: 3px;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.05em;
}
.method-post {
    background: rgba(34,211,160,0.12);
    color: #22d3a0;
    border: 1px solid rgba(34,211,160,0.3);
    padding: 3px 8px;
    border-radius: 3px;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.05em;
}
.json-path { color: #4a5568; }
.json-path span { color: #c9d4e0; }
.status-200 { color: #22d3a0; margin-left: auto; font-size: 11px; }

.json-body {
    font-family: 'JetBrains Mono', monospace;
    font-size: 12px;
    line-height: 1.9;
    background: transparent;
    overflow-x: auto;
}
.jl { display: block; white-space: nowrap; }
.jl-i1 { padding-left: 24px; }
.jl-i2 { padding-left: 48px; }
.jp { color: #6b7a8d; }
.jk { color: #6b7a8d; }
.js { color: #fbbf24; }
.jn { color: #a78bfa; }
.jb { color: #22d3a0; }

/* ── STAT CARDS ── */
.stats-row {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    margin-top: 20px;
}
.stat-card {
    background: #0f1318;
    border: 1px solid #1e2730;
    border-radius: 8px;
    padding: 20px 22px;
    transition: border-color 0.2s;
}
.stat-card:hover { border-color: #92600a; }
.stat-val {
    font-family: 'Syne', sans-serif;
    font-size: 34px;
    font-weight: 800;
    color: #f59e0b;
    line-height: 1;
    margin-bottom: 4px;
}
.stat-label { font-size: 10px; color: #4a5568; text-transform: uppercase; letter-spacing: 0.08em; }

/* ── SECTION HEADER ── */
.section-header { display: flex; align-items: center; gap: 16px; margin-bottom: 36px; }
.endpoint-label {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #0f1318;
    border: 1px solid #263040;
    border-radius: 6px;
    padding: 8px 16px;
    font-size: 13px;
    color: #c9d4e0;
    white-space: nowrap;
}
.section-line { flex: 1; height: 1px; background: #1e2730; min-width: 20px; }

/* ── EXP CARD ── */
.exp-card {
    background: #0f1318;
    border: 1px solid #1e2730;
    border-left: 3px solid #f59e0b;
    border-radius: 8px;
    padding: 24px 26px;
    margin-bottom: 14px;
    transition: transform 0.2s;
}
.exp-card:hover { transform: translateX(4px); }
.exp-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 12px;
    flex-wrap: wrap;
    gap: 8px;
}
.exp-company {
    font-family: 'Syne', sans-serif;
    font-size: 16px;
    font-weight: 700;
    color: #e8edf5;
    margin-bottom: 4px;
}
.exp-role { font-size: 11px; color: #f59e0b; letter-spacing: 0.05em; margin-top: 2px; }
.exp-date {
    font-size: 10px;
    color: #4a5568;
    border: 1px solid #1e2730;
    padding: 3px 8px;
    border-radius: 4px;
    text-align: right;
    white-space: nowrap;
}
.exp-bullets {
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 6px;
    margin-bottom: 16px;
    padding: 0;
}
.exp-bullets li {
    font-size: 12px;
    color: #6b7a8d;
    line-height: 1.7;
    padding-left: 16px;
    position: relative;
}
.exp-bullets li::before {
    content: '▸';
    color: #f59e0b;
    position: absolute;
    left: 0;
}
.exp-bullets li strong { color: #22d3a0; font-weight: 400; }

/* ── TAG ── */
.tag {
    display: inline-block;
    font-size: 10px;
    padding: 2px 8px;
    border-radius: 3px;
    border: 1px solid #263040;
    color: #6b7a8d;
    margin: 3px 2px;
    letter-spacing: 0.04em;
}
.tag-row { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 12px; }
.tag-amber { border-color: #92600a; color: #f59e0b; background: rgba(245,158,11,0.08); }
.tag-green { border-color: #0f6b50; color: #22d3a0; background: rgba(34,211,160,0.07); }
.tag-blue  { border-color: rgba(96,165,250,0.3); color: #60a5fa; background: rgba(96,165,250,0.07); }

/* ── PROJECT CARD ── */
.proj-card {
    background: #0f1318;
    border: 1px solid #1e2730;
    border-radius: 8px;
    padding: 22px;
    transition: all 0.2s;
}
.proj-card:hover { border-color: #92600a; background: #141920; }
.proj-name {
    font-family: 'Syne', sans-serif;
    font-size: 15px;
    font-weight: 700;
    color: #e8edf5;
    margin-bottom: 8px;
}
.proj-name.amber { color: #f59e0b; }
.proj-card-header {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 8px;
}
.proj-badge {
    font-size: 9px;
    padding: 2px 7px;
    border-radius: 3px;
    white-space: nowrap;
    flex-shrink: 0;
    align-self: flex-start;
}
.proj-desc { font-size: 11px; color: #4a5568; line-height: 1.7; margin-bottom: 14px; }

/* ── SKILLS ── */
.skills-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 12px; }
.skill-group {
    background: #0f1318;
    border: 1px solid #1e2730;
    border-radius: 8px;
    padding: 18px 20px;
    transition: border-color 0.2s;
}
.skill-group:hover { border-color: #263040; }
.skill-group-label {
    font-size: 10px;
    color: #f59e0b;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 12px;
    padding-bottom: 8px;
    border-bottom: 1px solid #1e2730;
}
.skill-list { display: flex; flex-wrap: wrap; gap: 5px; }

/* ── EDUCATION ── */
.edu-card {
    background: #0f1318;
    border: 1px solid #1e2730;
    border-left: 3px solid #22d3a0;
    border-radius: 8px;
    padding: 22px 26px;
    margin-bottom: 14px;
    transition: transform 0.2s;
}
.edu-card:hover { transform: translateX(4px); }
.edu-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 8px;
    flex-wrap: wrap;
    gap: 8px;
}
.edu-degree {
    font-family: 'Syne', sans-serif;
    font-size: 15px;
    font-weight: 700;
    color: #e8edf5;
    margin-bottom: 4px;
}
.edu-school { font-size: 11px; color: #22d3a0; letter-spacing: 0.04em; margin-bottom: 6px; }
.edu-meta { font-size: 11px; color: #6b7a8d; }
.edu-gpa {
    font-family: 'Syne', sans-serif;
    font-size: 22px;
    font-weight: 800;
    color: #22d3a0;
    text-align: right;
    line-height: 1;
}
.edu-gpa-label { font-size: 9px; color: #4a5568; text-transform: uppercase; letter-spacing: 0.08em; text-align: right; margin-top: 2px; }

/* ── CONTACT ── */
.contact-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.contact-card {
    background: #0f1318;
    border: 1px solid #1e2730;
    border-radius: 8px;
    padding: 20px 24px;
    display: flex;
    align-items: center;
    gap: 14px;
    transition: all 0.2s;
    text-decoration: none;
    cursor: pointer;
}
.contact-card:hover { border-color: #92600a; background: rgba(245,158,11,0.04); }
a.contact-card, a.contact-card:link, a.contact-card:visited {
    color: #c9d4e0 !important;
    text-decoration: none !important;
}
a.contact-card:hover { text-decoration: none !important; }
.contact-val { color: #c9d4e0 !important; text-decoration: none !important; font-size: 13px; }
.contact-label { color: #4a5568 !important; text-decoration: none !important; font-size: 10px; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 2px; }
.contact-icon {
    width: 38px; height: 38px;
    background: #141920;
    border: 1px solid #263040;
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
    flex-shrink: 0;
}

/* ── PROMPT LINE ── */
.prompt { font-size: 12px; color: #4a5568; margin-bottom: 10px; word-break: break-all; }
.prompt .ps1  { color: #22d3a0; }
.prompt .host { color: #f59e0b; }
.prompt .cmd  { color: #c9d4e0; }

/* ── FOOTER ── */
.footer { text-align: center; padding: 32px; font-size: 11px; color: #4a5568; }
.footer span { color: #f59e0b; }

/* ── CURSOR ── */
.cursor {
    display: inline-block;
    width: 3px;
    height: 0.9em;
    background: #f59e0b;
    margin-left: 3px;
    vertical-align: middle;
    animation: blink 1s step-end infinite;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0} }

/* ── WIP CARD ── */
.proj-card-wip {
    background: #0f1318;
    border: 1px solid #1e2730;
    border-radius: 8px;
    padding: 22px;
    transition: all 0.2s;
}
.proj-card-wip:hover { border-color: #92600a; background: rgba(245,158,11,0.04); }
.proj-badge-wip {
    font-size: 9px;
    padding: 2px 7px;
    border-radius: 3px;
    background: rgba(245,158,11,0.2);
    color: #f59e0b;
    border: 1px solid #92600a;
    white-space: nowrap;
    flex-shrink: 0;
}

/* ═══════════════════════════════════════════
   RESPONSIVE BREAKPOINTS
   ═══════════════════════════════════════════ */

/* Tablet: ≤ 900px */
@media (max-width: 900px) {
    .topbar {
        padding: 12px 24px;
        flex-direction: column;
        align-items: flex-start;
        gap: 12px;
    }
    .topbar-nav { gap: 2px; }
    .nav-link { padding: 4px 8px; font-size: 10px !important; }

    .hero-wrap { padding: 48px 24px 48px; }
    .hero-name { font-size: 56px; }
    .section-wrap { padding: 48px 24px; }

    .stats-row { grid-template-columns: repeat(2, 1fr); }
    .skills-grid { grid-template-columns: repeat(2, 1fr); }
    .contact-grid { grid-template-columns: 1fr 1fr; }

    .projects-outer { padding: 48px 24px 0; }
    .projects-bottom-border { padding: 0 24px; }
    div[data-testid="stHorizontalBlock"] { padding: 0 24px !important; }
}

/* Mobile: ≤ 600px */
@media (max-width: 600px) {
    .topbar {
        padding: 10px 16px;
    }
    .topbar-nav { display: none; } /* hide nav on very small screens */
    .status-pill { font-size: 10px; padding: 3px 8px; }

    .hero-wrap { padding: 32px 16px 40px; }
    .hero-name { font-size: 40px; letter-spacing: -0.02em; }
    .hero-tagline { font-size: 12px; }
    .section-wrap { padding: 36px 16px; }

    .stats-row { grid-template-columns: repeat(2, 1fr); gap: 8px; }
    .stat-val { font-size: 26px; }

    .skills-grid { grid-template-columns: 1fr; }
    .contact-grid { grid-template-columns: 1fr; }

    .exp-card { padding: 16px; }
    .exp-company { font-size: 14px; }
    .edu-card { padding: 16px; }
    .edu-degree { font-size: 13px; }

    .projects-outer { padding: 36px 16px 0; }
    .projects-bottom-border { padding: 0 16px; }
    div[data-testid="stHorizontalBlock"] { padding: 0 16px !important; flex-direction: column !important; }
    div[data-testid="stHorizontalBlock"] > div { width: 100% !important; }

    .json-body { font-size: 10px; }
    .jl-i1 { padding-left: 14px; }
    .jl-i2 { padding-left: 28px; }

    .proj-card, .proj-card-wip { padding: 16px; }
    .proj-name { font-size: 13px; }
}
</style>
""", unsafe_allow_html=True)

# ─── TOP BAR ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="topbar">
  <div class="topbar-left">
    <span class="api-badge">API</span>
    <div>
      <div class="topbar-title">Hitik Mehuriya</div>
      <div class="topbar-sub">OpenAPI 1.0 · Backend Engineer</div>
    </div>
  </div>
  <nav class="topbar-nav">
    <a class="nav-link" href="#about"><span class="method">GET</span>/about</a>
    <a class="nav-link" href="#experience"><span class="method">GET</span>/experience</a>
    <a class="nav-link" href="#projects"><span class="method">GET</span>/projects</a>
    <a class="nav-link" href="#skills"><span class="method">GET</span>/skills</a>
    <a class="nav-link" href="#education"><span class="method">GET</span>/education</a>
    <a class="nav-link" href="#contact"><span class="method-post-nav">POST</span>/contact</a>
  </nav>
  <div class="status-pill">
    <span class="status-dot"></span>
    200 OK · Available for hire
  </div>
</div>
""", unsafe_allow_html=True)

# ─── HERO / ABOUT ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap" id="about">
  <div class="hero-label">GET /about · 200 OK</div>
  <div class="hero-name">Hitik<br><span>Mehuriya</span><span class="cursor"></span></div>
  <div class="hero-tagline">
    Backend engineer focused on <em>scalable REST APIs</em>, <em>database optimization</em>,
    and <em>MLOps data pipelines</em>. Seeking New Grad roles in backend &amp; distributed systems.
  </div>

  <div class="prompt">
    <span class="ps1">hitik</span>@<span class="host">carleton</span> ~
    <span class="cmd" id="typing-cmd"></span><span class="cursor" id="typing-cursor"></span>
  </div>

  <div class="json-block">
    <div class="json-header">
      <span class="method-get">GET</span>
      <span class="json-path">/api/<span>about</span></span>
      <span class="status-200">&#10003; 200 OK &middot; 12ms</span>
    </div>
<div class="json-body">
  <div class="jl">{</div>
  <div class="jl jl-i1"><span class="jk">"name"</span><span class="jp">:</span>               <span class="js">"Hitik Mehuriya"</span><span class="jp">,</span></div>
  <div class="jl jl-i1"><span class="jk">"status"</span><span class="jp">:</span>             <span class="js">"Seeking New Grad Backend / Data Platform roles"</span><span class="jp">,</span></div>
  <div class="jl jl-i1"><span class="jk">"location"</span><span class="jp">:</span>           <span class="js">"Ontario, Canada"</span><span class="jp">,</span></div>
  <div class="jl jl-i1"><span class="jk">"education"</span><span class="jp">:</span> {</div>
  <div class="jl jl-i2"><span class="jk">"degree"</span><span class="jp">:</span>           <span class="js">"Masters in Software Engineering"</span><span class="jp">,</span></div>
  <div class="jl jl-i2"><span class="jk">"institution"</span><span class="jp">:</span>      <span class="js">"Carleton University"</span><span class="jp">,</span></div>
  <div class="jl jl-i2"><span class="jk">"gpa"</span><span class="jp">:</span>              <span class="jn">10.55</span><span class="jp">,</span></div>
  <div class="jl jl-i2"><span class="jk">"expected"</span><span class="jp">:</span>         <span class="jn">2026</span></div>
  <div class="jl jl-i1">}<span class="jp">,</span></div>
  <div class="jl jl-i1"><span class="jk">"focus_areas"</span><span class="jp">:</span> [</div>
  <div class="jl jl-i2"><span class="js">"FastAPI &amp; REST API Design"</span><span class="jp">,</span></div>
  <div class="jl jl-i2"><span class="js">"PostgreSQL &amp; Query Optimization"</span><span class="jp">,</span></div>
  <div class="jl jl-i2"><span class="js">"MLOps &amp; Data Pipelines"</span><span class="jp">,</span></div>
  <div class="jl jl-i2"><span class="js">"Distributed Systems"</span></div>
  <div class="jl jl-i1">]<span class="jp">,</span></div>
  <div class="jl jl-i1"><span class="jk">"available"</span><span class="jp">:</span>           <span class="jb">true</span><span class="jp">,</span></div>
  <div class="jl jl-i1"><span class="jk">"open_to_relocation"</span><span class="jp">:</span>  <span class="jb">true</span></div>
  <div class="jl">}</div>
</div>
  </div>

  <div class="stats-row">
    <div class="stat-card"><div class="stat-val">25%</div><div class="stat-label">Query speed improvement · PostgreSQL</div></div>
    <div class="stat-card"><div class="stat-val">20%</div><div class="stat-label">API response time reduction · FastAPI</div></div>
    <div class="stat-card"><div class="stat-val">10K+</div><div class="stat-label">Records migrated · zero data loss</div></div>
    <div class="stat-card"><div class="stat-val">2</div><div class="stat-label">Production internships · India</div></div>
  </div>
</div>
""", unsafe_allow_html=True)

import streamlit.components.v1 as components
components.html("""
<script>
(function() {
  const cmd = 'curl -X GET https://hitik.dev/api/about';
  const speed = 45;
  function typeInto(el, cursor, text, i) {
    if (!el) return;
    if (i <= text.length) {
      el.textContent = text.slice(0, i);
      setTimeout(function() { typeInto(el, cursor, text, i + 1); }, speed);
    } else {
      if (cursor) cursor.style.display = 'none';
    }
  }
  function run() {
    var doc = window.parent.document;
    var el  = doc.getElementById('typing-cmd');
    var cur = doc.getElementById('typing-cursor');
    if (el) {
      el.textContent = '';
      typeInto(el, cur, cmd, 0);
    } else {
      setTimeout(run, 100);
    }
  }
  run();
})();
</script>
""", height=0)

# ─── EXPERIENCE ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-wrap" id="experience">
  <div class="section-header">
    <div class="endpoint-label"><span class="method-get">GET</span> /experience</div>
    <div class="section-line"></div>
  </div>

  <div class="exp-card">
    <div class="exp-top">
      <div>
        <div class="exp-company">Rootle.ai</div>
        <div class="exp-role">&#9889; Software Backend Developer Intern</div>
      </div>
      <div class="exp-date">Jan 2024 &rarr; Jun 2024<br>Gujarat, India</div>
    </div>
    <ul class="exp-bullets">
      <li>Contributed to backend development, building and maintaining REST APIs using <strong>FastAPI and Python</strong> for a production-grade MLOps data versioning platform (Intellica)</li>
      <li>Optimized PostgreSQL via stored procedures &amp; query tuning &rarr; <strong>25% improvement in query response time</strong></li>
      <li>Reduced API response times by <strong>20%</strong> through backend refactoring &amp; efficient data handling</li>
      <li>Managed data migration ensuring database stability &amp; scalability with PostgreSQL, handling <strong>10,000+ records with zero data loss</strong></li>
      <li>Collaborated with a <strong>6&#8211;8 member engineering team</strong>, participating in code reviews and debugging cycles to deliver features on schedule</li>
    </ul>
    <div class="tag-row">
      <span class="tag tag-amber">Python</span>
      <span class="tag tag-amber">FastAPI</span>
      <span class="tag tag-amber">PostgreSQL</span>
      <span class="tag">Streamlit</span>
      <span class="tag">Docker</span>
      <span class="tag">Git</span>
    </div>
  </div>

  <div class="exp-card">
    <div class="exp-top">
      <div>
        <div class="exp-company">Tops Technologies Pvt. Ltd.</div>
        <div class="exp-role">&#128296; Software Developer Intern</div>
      </div>
      <div class="exp-date">Apr 2023 &rarr; Aug 2023<br>Gujarat, India</div>
    </div>
    <ul class="exp-bullets">
      <li>Contributed to designing and developing dynamic e-commerce websites and web applications, fetching APIs and user-friendly dashboards</li>
      <li>Built key frontend components using React.js, enhancing UI responsiveness and cross-browser compatibility, strengthened experience in API integration, authentication, and UI interactivity</li>
      <li>Wrote optimized, modular code for a live COVID-19 case tracker dashboard &rarr; <strong>15% frontend load time improvement</strong></li>
    </ul>
    <div class="tag-row">
      <span class="tag tag-blue">React.js</span>
      <span class="tag tag-blue">JavaScript</span>
      <span class="tag">REST APIs</span>
      <span class="tag">Bootstrap</span>
      <span class="tag">Git</span>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── PROJECTS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
.projects-outer {
    max-width: 1100px;
    margin: 0 auto;
    padding: 64px 48px 0;
}
.projects-bottom-border {
    max-width: 1100px;
    margin: 0 auto;
    padding: 0 48px 0;
    border-bottom: 1px solid #1e2730;
    height: 32px;
}
div[data-testid="stHorizontalBlock"] {
    max-width: 1100px;
    margin: 0 auto !important;
    padding: 0 48px !important;
}
</style>
<div class="projects-outer" id="projects">
  <div class="section-header">
    <div class="endpoint-label"><span class="method-get">GET</span> /projects</div>
    <div class="section-line"></div>
  </div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    <div class="proj-card">
      <div class="proj-card-header">
        <div class="proj-name" style="margin-bottom:0">MLOps Tool — Intellica</div>
        <span class="proj-badge method-get">Python · FastAPI</span>
      </div>
      <div class="proj-desc">Data versioning &amp; visualization pipeline. Automated ingestion, statistical processing, metadata storage in PostgreSQL. Streamlit dashboard with dynamic graphs and dataset version comparison.</div>
      <div class="tag-row">
        <span class="tag tag-amber">FastAPI</span>
        <span class="tag tag-amber">PostgreSQL</span>
        <span class="tag">Streamlit</span>
        <span class="tag">Docker</span>
      </div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="proj-card">
      <div class="proj-card-header">
        <div class="proj-name" style="margin-bottom:0">Lane Detection Pipeline</div>
        <span class="proj-badge method-get">Python · CV</span>
      </div>
      <div class="proj-desc">Computer vision lane detection at 25 FPS using OpenCV. Multi-space color thresholding, Canny edge detection, inverse perspective mapping. 25% consistency improvement under varying lighting.</div>
      <div class="tag-row">
        <span class="tag tag-green">OpenCV</span>
        <span class="tag tag-green">Python</span>
        <span class="tag">Video Processing</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

col3, col4 = st.columns(2)
with col3:
    st.markdown("""
    <div class="proj-card">
      <div class="proj-card-header">
        <div class="proj-name" style="margin-bottom:0">Parking Guidance System</div>
        <span class="proj-badge method-post">Full Stack</span>
      </div>
      <div class="proj-desc">Full-stack parking app with React.js frontend and Python backend. Automates vehicle GPS retrieval and emails coordinates to users. 100% mobile/desktop responsive, 50% reduction in search effort.</div>
      <div class="tag-row">
        <span class="tag tag-blue">React.js</span>
        <span class="tag">Python</span>
        <span class="tag">GPS API</span>
      </div>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown("""
    <div class="proj-card-wip">
      <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:8px">
        <div class="proj-name amber" style="margin-bottom:0">QuerySpy</div>
        <span class="proj-badge-wip">WIP</span>
      </div>
      <div class="proj-desc">Live SQL query analyzer &amp; optimization engine. Paste any SQL — get anti-pattern detection, rewrite suggestions, index recommendations, and before/after benchmarks against a live PostgreSQL DB.</div>
      <div class="tag-row">
        <span class="tag tag-amber">FastAPI</span>
        <span class="tag tag-amber">PostgreSQL</span>
        <span class="tag tag-amber">Streamlit</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="projects-bottom-border"></div>', unsafe_allow_html=True)

# ─── SKILLS ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-wrap" id="skills">
  <div class="section-header">
    <div class="endpoint-label"><span class="method-get">GET</span> /skills</div>
    <div class="section-line"></div>
  </div>
  <div class="skills-grid">
    <div class="skill-group">
      <div class="skill-group-label">// Languages</div>
      <div class="skill-list">
        <span class="tag tag-amber">Python</span>
        <span class="tag tag-amber">SQL</span>
        <span class="tag">JavaScript</span>
      </div>
    </div>
    <div class="skill-group">
      <div class="skill-group-label">// Backend &amp; APIs</div>
      <div class="skill-list">
        <span class="tag tag-amber">FastAPI</span>
        <span class="tag tag-amber">REST APIs</span>
        <span class="tag">Microservices</span>
        <span class="tag">Streamlit</span>
      </div>
    </div>
    <div class="skill-group">
      <div class="skill-group-label">// Databases</div>
      <div class="skill-list">
        <span class="tag tag-green">PostgreSQL</span>
        <span class="tag tag-green">Query Optimization</span>
        <span class="tag tag-green">Stored Procedures</span>
        <span class="tag">Schema Design</span>
      </div>
    </div>
    <div class="skill-group">
      <div class="skill-group-label">// DevOps &amp; Tools</div>
      <div class="skill-list">
        <span class="tag">Docker</span>
        <span class="tag">Kubernetes</span>
        <span class="tag">Git</span>
        <span class="tag">Bitbucket</span>
        <span class="tag">SVN</span>
        <span class="tag">PyCharm</span>
        <span class="tag">DBeaver</span>
        <span class="tag">Linux</span>
      </div>
    </div>
    <div class="skill-group">
      <div class="skill-group-label">// Frontend (Secondary)</div>
      <div class="skill-list">
        <span class="tag tag-blue">React.js</span>
        <span class="tag tag-blue">Tailwind CSS</span>
        <span class="tag tag-blue">Bootstrap</span>
      </div>
    </div>
    <div class="skill-group">
      <div class="skill-group-label">// Soft Skills</div>
      <div class="skill-list">
        <span class="tag">Agile / Scrum</span>
        <span class="tag">Code Reviews</span>
        <span class="tag">Cross-team Collab</span>
      </div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── EDUCATION ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-wrap" id="education">
  <div class="section-header">
    <div class="endpoint-label"><span class="method-get">GET</span> /education</div>
    <div class="section-line"></div>
  </div>

  <div class="edu-card">
    <div class="edu-top">
      <div>
        <div class="edu-degree">M.Eng Electrical &amp; Computer (Software Engineering)</div>
        <div class="edu-school">Carleton University &mdash; Ontario, Canada</div>
        <div class="edu-meta">2024 &ndash; 2026</div>
      </div>
      <div>
        <div class="edu-gpa">10.55<span style="font-size:13px;color:#4a5568">/12</span></div>
        <div class="edu-gpa-label">CGPA</div>
      </div>
    </div>
    <div class="tag-row">
      <span class="tag tag-green">Software Engineering</span>
      <span class="tag tag-green">Distributed Systems</span>
      <span class="tag tag-green">Backend</span>
    </div>
  </div>

  <div class="edu-card">
    <div class="edu-top">
      <div>
        <div class="edu-degree">B.Eng Computer Science Engineering (AI-ML)</div>
        <div class="edu-school">New LJ Institute of Engineering &amp; Technology &mdash; Gujarat, India</div>
        <div class="edu-meta">2020 &ndash; 2024 &middot; Gujarat Technological University</div>
      </div>
      <div>
        <div class="edu-gpa">9.69<span style="font-size:13px;color:#4a5568">/10</span></div>
        <div class="edu-gpa-label">CGPA</div>
      </div>
    </div>
    <div class="tag-row">
      <span class="tag tag-blue">AI / ML</span>
      <span class="tag tag-blue">Computer Science</span>
      <span class="tag">Python</span>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── CONTACT ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-wrap" id="contact">
  <div class="section-header">
    <div class="endpoint-label"><span class="method-post">POST</span> /contact</div>
    <div class="section-line"></div>
  </div>

  <div class="prompt" style="margin-bottom:20px">
    <span class="ps1">hitik</span>@<span class="host">carleton</span> ~
    <span class="cmd">curl -X POST /contact --data '{"intent":"hire_or_collaborate"}'</span>
  </div>

  <div class="contact-grid">
    <a class="contact-card" href="mailto:hitik10702@gmail.com">
      <div class="contact-icon">&#9993;</div>
      <div>
        <div class="contact-label">Email</div>
        <div class="contact-val">hitik10702@gmail.com</div>
      </div>
    </a>
    <a class="contact-card" href="https://linkedin.com/in/hitik-mehuriya" target="_blank">
      <div class="contact-icon">in</div>
      <div>
        <div class="contact-label">LinkedIn</div>
        <div class="contact-val">linkedin.com/in/hitik-mehuriya</div>
      </div>
    </a>
    <a class="contact-card" href="https://github.com/Anonymous-H2R" target="_blank">
      <div class="contact-icon">G</div>
      <div>
        <div class="contact-label">GitHub</div>
        <div class="contact-val">github.com/Anonymous-H2R</div>
      </div>
    </a>
    <div class="contact-card">
      <div class="contact-icon">&#128205;</div>
      <div>
        <div class="contact-label">Location</div>
        <div class="contact-val">Ontario, Canada &#127809;</div>
      </div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
  Hitik Mehuriya &middot; <span>API v1.0</span> &middot; Python &middot; FastAPI &middot; PostgreSQL &middot; Ontario, Canada
</div>
""", unsafe_allow_html=True)