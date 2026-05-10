import streamlit as st
import sys
import io
import time
from contextlib import redirect_stdout

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Research Pipeline",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

:root {
    --bg:        #0a0a0f;
    --surface:   #0d0d12;
    --border:    rgba(255,140,50,0.15);
    --accent:    #ff8c32;
    --accent2:   #ff5a1a;
    --accent3:   #ff8c32;
    --warn:      #ff8c32;
    --text:      #f0ebe0;
    --muted:     #a09890;
    --card-bg:   rgba(255,255,255,0.03);
    --glow:      0 0 24px rgba(255,140,50,.15);
}

/* Global reset */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stHeader"] { background: transparent !important; }

/* Hide default Streamlit chrome */
#MainMenu, footer, [data-testid="stToolbar"] { visibility: hidden; }

/* ── Hero ── */
.hero {
    text-align: center;
    padding: 3.5rem 1rem 2rem;
    position: relative;
}
.hero::before {
    content: '';
    position: absolute;
    inset: 0;
    background: radial-gradient(ellipse 70% 50% at 50% 0%, rgba(56,189,248,.08) 0%, transparent 70%);
    pointer-events: none;
}
.hero-eyebrow {
    font-family: 'JetBrains Mono', monospace;
    font-size: .72rem;
    letter-spacing: .25em;
    color: var(--accent);
    text-transform: uppercase;
    margin-bottom: .6rem;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.8rem, 6vw, 5rem);
    font-weight: 800;
    line-height: 1.0;
    letter-spacing: -0.03em;
    color: #f0ebe0;
    margin: 0 0 1rem;
}
.hero-title span {
    color: #ff8c32;
}
.hero-sub {
    color: var(--muted);
    font-size: 1rem;
    font-weight: 300;
    max-width: 500px;
    margin: 0 auto;
}

/* ── Input card ── */
.input-card {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.8rem 2rem;
    margin: 0 auto 2rem;
    max-width: 740px;
    box-shadow: var(--glow);
}
.input-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #ff8c32;
    font-weight: 500;
    margin-bottom: 0.5rem;
}

/* ── Divider ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,140,50,0.3), transparent);
    margin: 2rem 0;
}

/* Override Streamlit text input */
[data-testid="stTextInput"] input {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,140,50,0.25) !important;
    border-radius: 10px !important;
    color: #f0ebe0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
[data-testid="stTextInput"] input:focus {
    border-color: #ff8c32 !important;
    box-shadow: 0 0 0 3px rgba(255,140,50,0.12) !important;
    outline: none !important;
}

/* ── Run button ── */
[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #ff8c32 0%, #ff5a1a 100%) !important;
    color: #0a0a0f !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.04em !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.7rem 2.2rem !important;
    cursor: pointer !important;
    transition: transform 0.15s, box-shadow 0.15s, opacity 0.15s !important;
    box-shadow: 0 4px 20px rgba(255,140,50,0.3) !important;
    width: 100%;
}
[data-testid="stButton"] > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px rgba(255,140,50,0.4) !important;
    opacity: 0.95 !important;
}
[data-testid="stButton"] > button:active { transform: translateY(0) !important; }

/* ── Pipeline steps ── */
.step-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
    margin: 0 auto 2.5rem;
    max-width: 900px;
}
@media(max-width:700px){ .step-grid { grid-template-columns: 1fr 1fr; } }

.step-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 1.2rem 1rem;
    text-align: center;
    transition: border-color .3s, box-shadow .3s;
    position: relative;
    overflow: hidden;
}
.step-card::after {
    content: '';
    position: absolute;
    inset: 0;
    opacity: 0;
    transition: opacity .4s;
}
.step-card.active  { border-color: rgba(255,140,50,0.4);  box-shadow: 0 0 18px rgba(255,140,50,.2); }
.step-card.done    { border-color: rgba(80,200,120,0.3); box-shadow: 0 0 18px rgba(80,200,120,.15); }
.step-card.active::after { background: radial-gradient(circle at 50% 0%, rgba(255,140,50,.07), transparent 70%); opacity:1; }
.step-card.done::after   { background: radial-gradient(circle at 50% 0%, rgba(80,200,120,.06), transparent 70%); opacity:1; }

.step-icon { font-size: 1.6rem; margin-bottom: .4rem; }
.step-num  {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    font-weight: 500;
    letter-spacing: 0.15em;
    color: #ff8c32;
    text-transform: uppercase;
    margin-bottom: 0.2rem;
    opacity: 0.7;
}
.step-name {
    font-weight: 500;
    font-size: .88rem;
    color: var(--text);
}
.step-status {
    font-family: 'JetBrains Mono', monospace;
    font-size: .68rem;
    margin-top: .4rem;
    color: var(--muted);
}
.step-card.active  .step-status { color: var(--accent); }
.step-card.done    .step-status { color: var(--accent3); }

/* ── Result panels ── */
.result-panel {
    background: rgba(255,255,255,0.025);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 1.8rem 2rem;
    margin-bottom: 1.5rem;
    max-width: 900px;
    margin-left: auto;
    margin-right: auto;
    animation: fadeUp .4s ease both;
}
@keyframes fadeUp {
    from { opacity:0; transform:translateY(14px); }
    to   { opacity:1; transform:translateY(0); }
}
.panel-header {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    margin-bottom: 1rem;
    padding-bottom: 0.7rem;
    border-bottom: 1px solid rgba(255,140,50,0.15);
}
.panel-icon { font-size: 1.2rem; }
.panel-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    font-weight: 700;
    color: #f0ebe0;
}
.panel-badge {
    margin-left: auto;
    font-family: 'JetBrains Mono', monospace;
    font-size: .65rem;
    letter-spacing: .1em;
    padding: .18rem .65rem;
    border-radius: 999px;
    text-transform: uppercase;
}
.badge-search  { background: rgba(255,140,50,.12);  color: #ff8c32; }
.badge-read    { background: rgba(255,140,50,.12); color: #ff8c32; }
.badge-writer  { background: rgba(255,140,50,.12);  color: #ff8c32; }
.badge-critic  { background: rgba(255,140,50,.12);  color: #ff8c32; }

.panel-content {
    font-size: 0.92rem;
    line-height: 1.8;
    color: #cdc8bf;
    white-space: pre-wrap;
    font-family: 'DM Sans', sans-serif;
}

/* ── Final report special styling ── */
.result-panel.report-panel {
    border-color: rgba(255,140,50,0.2);
    box-shadow: 0 0 28px rgba(255,140,50,.1);
}
.result-panel.critic-panel {
    border-color: rgba(80,200,120,0.2);
    box-shadow: 0 0 28px rgba(80,200,120,.08);
}

/* ── Spinner override ── */
[data-testid="stSpinner"] { color: #ff8c32 !important; }

/* ── Expander override ── */
[data-testid="stExpander"] {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)


# ── Hero ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-eyebrow">Multi-Agent AI System</div>
  <h1 class="hero-title">Research<span>Mind</span></h1>
  <div class="hero-sub">
    Four specialized AI agents collaborate — searching, scraping, writing,
    and critiquing — to deliver a polished research report on any topic.
  </div>
</div>
""", unsafe_allow_html=True)


# ── Session state ──────────────────────────────────────────────────────────────
for key in ["running", "done", "state", "current_step"]:
    if key not in st.session_state:
        st.session_state[key] = False if key != "state" else {}
if "current_step" not in st.session_state:
    st.session_state.current_step = 0


# ── Step tracker helper ────────────────────────────────────────────────────────
STEPS = [
    ("🔍", "Search Agent",  "Finds sources"),
    ("📖", "Read Agent",    "Scrapes content"),
    ("✍️",  "Writer Chain", "Drafts report"),
    ("🎯", "Critic Chain",  "Reviews & scores"),
]

def render_steps(active: int = -1, done_up_to: int = -1):
    cards = ""
    for i, (icon, name, desc) in enumerate(STEPS):
        if i < done_up_to:
            cls, status = "done", "✓ complete"
        elif i == active:
            cls, status = "active", "⟳ running…"
        else:
            cls, status = "", "waiting"
        cards += f"""
        <div class="step-card {cls}">
          <div class="step-icon">{icon}</div>
          <div class="step-num">Step {i+1}</div>
          <div class="step-name">{name}</div>
          <div class="step-status">{status}</div>
        </div>"""
    st.markdown(f'<div class="step-grid">{cards}</div>', unsafe_allow_html=True)


# ── Input card ─────────────────────────────────────────────────────────────────
st.markdown('<div class="input-card">', unsafe_allow_html=True)
st.markdown('<div class="input-label">Research Topic</div>', unsafe_allow_html=True)
topic = st.text_input(
    label="topic",
    label_visibility="collapsed",
    placeholder="e.g.  Quantum computing breakthroughs in 2025",
    key="topic_input",
)
run_btn = st.button("🚀  Run Research Pipeline", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)


# ── Pipeline execution ─────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        st.session_state.running = True
        st.session_state.done = False
        st.session_state.state = {}

        step_ph   = st.empty()   # for the step grid
        result_ph = st.empty()   # accumulated results

        from pipeline import build_search_agent, build_read_agent, writer_chain, critic_chain

        results_html = ""

        def show_results(html):
            result_ph.markdown(html, unsafe_allow_html=True)

        # ── Step 1: Search ────────────────────────────────────────────────
        with step_ph.container():
            render_steps(active=0, done_up_to=0)

        with st.spinner("Search agent is hunting for sources…"):
            from agents import build_search_agent
            search_agent  = build_search_agent()
            search_result = search_agent.invoke({
                "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
            })
            search_content = search_result["messages"][-2].content
            st.session_state.state["search_result"] = search_content

        results_html += f"""
        <div class="result-panel">
          <div class="panel-header">
            <span class="panel-icon">🔍</span>
            <span class="panel-title">Search Results</span>
            <span class="panel-badge badge-search">Search Agent</span>
          </div>
          <div class="panel-content">{search_content}</div>
        </div>"""
        show_results(results_html)

        # ── Step 2: Read ──────────────────────────────────────────────────
        with step_ph.container():
            render_steps(active=1, done_up_to=1)

        with st.spinner("Read agent is scraping the top URL…"):
            from agents import build_read_agent
            read_agent  = build_read_agent()
            read_result = read_agent.invoke({
                "messages": [("user",
                    f"Based on the following search results about '{topic}', "
                    f"pick the most relevant URL and scrape it for deeper content.\n\n"
                    f"Search Results:\n{search_content[:800]}"
                )]
            })
            read_content = read_result["messages"][-1].content
            st.session_state.state["read_result"] = read_content

        results_html += f"""
        <div class="result-panel">
          <div class="panel-header">
            <span class="panel-icon">📖</span>
            <span class="panel-title">Scraped Content</span>
            <span class="panel-badge badge-read">Read Agent</span>
          </div>
          <div class="panel-content">{read_content}</div>
        </div>"""
        show_results(results_html)

        # ── Step 3: Writer ────────────────────────────────────────────────
        with step_ph.container():
            render_steps(active=2, done_up_to=2)

        with st.spinner("Writer chain is drafting your report…"):
            from agents import writer_chain
            research_combined = (
                f"Search Results:\n{search_content}\n\n"
                f"Detailed Scraped Content:\n{read_content}"
            )
            report = writer_chain.invoke({
                "topic": topic,
                "research": research_combined,
            })
            st.session_state.state["report"] = report

        results_html += f"""
        <div class="result-panel report-panel">
          <div class="panel-header">
            <span class="panel-icon">✍️</span>
            <span class="panel-title">Research Report</span>
            <span class="panel-badge badge-writer">Writer Chain</span>
          </div>
          <div class="panel-content">{report}</div>
        </div>"""
        show_results(results_html)
        
        # ── Download button ──
        import time
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="⬇️  Download Report (.md)",
                data=report,
                file_name=f"research_report_{int(time.time())}.md",
                mime="text/markdown",
                use_container_width=True
            )

        # ── Step 4: Critic ────────────────────────────────────────────────
        with step_ph.container():
            render_steps(active=3, done_up_to=3)

        with st.spinner("Critic chain is reviewing the report…"):
            from agents import critic_chain
            feedback = critic_chain.invoke({"report": report})
            st.session_state.state["feedback"] = feedback

        results_html += f"""
        <div class="result-panel critic-panel">
          <div class="panel-header">
            <span class="panel-icon">🎯</span>
            <span class="panel-title">Critic Feedback</span>
            <span class="panel-badge badge-critic">Critic Chain</span>
          </div>
          <div class="panel-content">{feedback}</div>
        </div>"""
        show_results(results_html)

        # ── All done ──────────────────────────────────────────────────────
        with step_ph.container():
            render_steps(active=-1, done_up_to=4)

        st.session_state.running = False
        st.session_state.done    = True
        st.success("✅  Pipeline complete! All 4 steps finished successfully.")


# ── Idle state (no run yet) ────────────────────────────────────────────────────
elif not st.session_state.done:
    render_steps()
    st.markdown("""
    <div style="text-align:center; color:#a09890; font-size:.88rem; margin-top:1rem;">
        Enter a topic above and hit <b style="color:#ff8c32">Run</b> to start the pipeline.
    </div>
    """, unsafe_allow_html=True)