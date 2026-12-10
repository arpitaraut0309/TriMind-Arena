import streamlit as st

from agents import MODEL, get_all_answers
from judges import generate_discussion, judge_answers, generate_final_answer

st.set_page_config(
    page_title="TriMind Arena | Multi-Agent AI Workspace",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- VISUAL SYSTEM ----------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

    :root {
        --bg: #090d19;
        --panel: #11182a;
        --panel-soft: #151e33;
        --border: rgba(160, 174, 220, .15);
        --muted: #9ba8c7;
        --text: #edf1ff;
        --purple: #9a8cff;
        --blue: #70a7ff;
    }
    .stApp {
        background: radial-gradient(ellipse at 80% -10%, rgba(91, 75, 190, .19), transparent 38%), var(--bg);
        color: var(--text);
        font-family: 'DM Sans', sans-serif;
    }
    [data-testid="stHeader"] { background: rgba(9, 13, 25, .72); }
    [data-testid="stSidebar"] {
        background: #0d1424;
        border-right: 1px solid var(--border);
    }
    [data-testid="stSidebar"] > div { padding-top: 1.6rem; }
    h1, h2, h3 { font-family: 'Space Grotesk', sans-serif !important; letter-spacing: -.035em; }
    h1 { color: #fff; }
    p, label, li { line-height: 1.7; }
    .brand-lockup { display:flex; align-items:center; gap:11px; margin-bottom:4px; }
    .brand-mark {
        width:42px; height:42px; display:flex; align-items:center; justify-content:center;
        border-radius:14px; font-size:0;
        background:linear-gradient(145deg, #7969ee, #377ecb);
        box-shadow:0 8px 28px rgba(105, 94, 226, .25);
        position:relative;
    }
    .brand-mark:after { content:"T"; color:#fff; font:700 21px 'Space Grotesk',sans-serif; }
    .brand-name { font:700 22px 'Space Grotesk',sans-serif; color:#fff; }
    .brand-sub { color:var(--muted); font-size:10px; letter-spacing:.16em; font-weight:700; }
    .hero {
        position:relative; overflow:hidden; padding:34px 36px; border-radius:25px;
        background:linear-gradient(115deg, rgba(40,43,91,.97), rgba(43,35,88,.94) 52%, rgba(20,62,91,.96));
        border:1px solid rgba(166,157,255,.25); margin:8px 0 27px;
        box-shadow:0 18px 55px rgba(0,0,0,.18);
    }
    .hero:after {
        content:''; position:absolute; right:5%; top:-95px; width:260px; height:260px;
        border:1px solid rgba(255,255,255,.06); border-radius:50%;
        box-shadow:0 0 0 28px rgba(255,255,255,.018), 0 0 0 58px rgba(255,255,255,.012);
        pointer-events:none;
    }
    .eyebrow { color:#c6c0ff; font-size:11px; font-weight:800; letter-spacing:.19em; text-transform:uppercase; }
    .hero h1 { font-size:clamp(34px,4.5vw,53px); line-height:1.08; margin:13px 0 12px; }
    .hero p { color:#d5dcf8; max-width:690px; font-size:15px; margin:0; }
    .section-kicker { color:#aaa5ff; font-size:11px; font-weight:800; letter-spacing:.17em; text-transform:uppercase; margin:20px 0 10px; }
    .agent-card {
        min-height:160px; padding:20px; border-radius:18px;
        background:linear-gradient(150deg, rgba(23,33,56,.98), rgba(16,24,42,.98));
        border:1px solid var(--border); transition:transform .18s ease,border-color .18s ease;
    }
    .agent-card:hover { transform:translateY(-3px); border-color:rgba(154,140,255,.5); }
    .agent-icon { width:38px;height:38px;display:flex;align-items:center;justify-content:center;
        border-radius:11px;background:rgba(143,130,255,.13);color:#c6c0ff;
        font:700 13px 'Space Grotesk',sans-serif;margin-bottom:14px; }
    .agent-card h3 { color:#f4f5ff; font-size:17px; margin:0 0 7px; }
    .agent-card p { color:#aab6d1; font-size:13px; margin:0; }
    .pipeline-note { color:#9eaccb; font-size:12px; padding:10px 2px 2px; }
    div[data-testid="stForm"] {
        background:linear-gradient(145deg, rgba(19,28,48,.98), rgba(14,22,39,.98));
        border:1px solid var(--border); border-radius:20px; padding:22px;
    }
    textarea, input { border-radius:12px !important; }
    div.stButton > button[kind="primary"], div[data-testid="stFormSubmitButton"] button {
        background:linear-gradient(100deg,#7969ed,#4e8ee8); color:white; border:0;
        border-radius:12px; min-height:47px; font-weight:700;
        box-shadow:0 8px 24px rgba(91,111,224,.2);
    }
    div.stButton > button[kind="primary"]:hover, div[data-testid="stFormSubmitButton"] button:hover {
        border:0; filter:brightness(1.08); transform:translateY(-1px);
    }
    div[data-testid="stDownloadButton"] button {
        border:1px solid rgba(154,140,255,.4); border-radius:11px; background:#151d32;
        color:#e9e8ff; font-weight:600;
    }
    [data-testid="stExpander"], [data-testid="stTabs"] [data-baseweb="tab-list"] {
        background:#111a2c; border-radius:13px;
    }
    [data-testid="stMetric"] { background:#131d32; border:1px solid var(--border); border-radius:15px; padding:14px; }
    [data-testid="stMetricLabel"] { color:#aab6d1; }
    [data-testid="stAlert"] { border-radius:13px; }
    hr { border-color:var(--border); }
    .result-heading { color:#c4bcff; font-size:11px; font-weight:800; letter-spacing:.16em; text-transform:uppercase; }
    .question-chip { background:#151f36; border:1px solid var(--border); border-radius:14px; padding:15px 17px; color:#dce4ff; }
    .footer { text-align:center; color:#7f8dab; font-size:11px; padding:14px 0 24px; }
    @media (max-width: 700px) { .hero {padding:25px 22px;} .agent-card {min-height:0;} }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- SESSION STATE ----------
if "trimind_result" not in st.session_state:
    st.session_state.trimind_result = None
if "trimind_history" not in st.session_state:
    st.session_state.trimind_history = []

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown(
        """
        <div class="brand-lockup">
            <div class="brand-mark"></div>
            <div><div class="brand-name">TriMind</div><div class="brand-sub">MULTI-AGENT AI ARENA</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.divider()
    page = st.radio(
        "WORKSPACE",
        ["Study Arena", "Session History", "About TriMind"],
        format_func=lambda item: {
            "Study Arena": "Study Arena",
            "Session History": "Session History",
            "About TriMind": "About TriMind",
        }[item],
        label_visibility="collapsed",
    )
    st.divider()
    st.markdown("**SYSTEM STATUS**")
    st.caption("Interface ready")
    st.caption(f"Model · `{MODEL}`")
    st.divider()
    st.caption("Think smarter. Learn deeper.")
    st.caption("Built for curious minds.")

# ---------- HERO ----------
st.markdown(
    """
    <section class="hero">
        <div class="eyebrow">Multi-agent intelligence</div>
        <h1>One question.<br>Three perspectives.</h1>
        <p>Bring different ways of thinking together. TriMind's specialist agents
        explore your question, a moderator compares their insights, and a judge
        evaluates the responses before a final answer is synthesized.</p>
    </section>
    """,
    unsafe_allow_html=True,
)

if page == "Study Arena":
    st.markdown('<div class="section-kicker">MEET YOUR AI TEAM</div>', unsafe_allow_html=True)
    agent_info = [
        ("01", "Expert Agent", "Explains the core concepts with clear, structured knowledge."),
        ("02", "Critical Thinker", "Challenges assumptions and checks the strength of the reasoning."),
        ("03", "Practical Solver", "Turns ideas into useful steps, examples and applications."),
    ]
    columns = st.columns(3, gap="medium")
    for col, (icon, name, description) in zip(columns, agent_info):
        with col:
            st.markdown(
                f'<div class="agent-card"><div class="agent-icon">{icon}</div>'
                f'<h3>{name}</h3><p>{description}</p></div>',
                unsafe_allow_html=True,
            )
    st.markdown(
        '<div class="pipeline-note">Moderator compares responses &nbsp; · &nbsp; '
        'Judge evaluates quality &nbsp; · &nbsp; Final synthesis combines the strongest insights</div>',
        unsafe_allow_html=True,
    )

    st.markdown("### What are we thinking about today?")
    st.caption("Ask a concept, explore an idea, or work through a problem.")
    with st.form("question_form", clear_on_submit=False):
        question = st.text_area(
            "YOUR QUESTION",
            placeholder="e.g. Explain how a neural network learns, using a simple everyday example...",
            height=125,
            max_chars=5000,
            label_visibility="visible",
        )
        left, right = st.columns([1, 3])
        with left:
            submitted = st.form_submit_button("Analyse with TriMind", type="primary", use_container_width=True)
        with right:
            st.caption("Your question is processed by three independent agents.")

    if submitted:
        clean_question = question.strip()
        if not clean_question:
            st.warning("Enter a question first, and TriMind will take it from there.")
        else:
            st.session_state.trimind_result = None
            try:
                with st.status("TriMind is working through your question…", expanded=True) as status:
                    st.write("**01 · Independent perspectives** — Three agents are preparing responses.")
                    answers = get_all_answers(clean_question)
                    st.write("**02 · Moderator discussion** — Comparing agreements and differences.")
                    discussion = generate_discussion(clean_question, answers)
                    st.write("**03 · Judge evaluation** — Assessing relevance, reasoning and completeness.")
                    judgment = judge_answers(clean_question, answers, discussion)
                    st.write("**04 · Final synthesis** — Bringing the strongest supported insights together.")
                    final_answer = generate_final_answer(clean_question, answers, discussion, judgment)
                    result = {
                        "question": clean_question,
                        "answers": answers,
                        "discussion": discussion,
                        "judgment": judgment,
                        "final_answer": final_answer,
                    }
                    st.session_state.trimind_result = result
                    st.session_state.trimind_history.insert(0, result)
                    status.update(label="Your TriMind analysis is ready.", state="complete", expanded=False)
            except Exception as exc:
                st.error(f"Analysis could not be completed: {exc}")
                st.info("Check your Gemini API key, model access and available API quota before trying again.")

    result = st.session_state.trimind_result
    if result:
        st.divider()
        st.markdown('<div class="result-heading">YOUR SYNTHESIZED RESPONSE</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="question-chip">{__import__("html").escape(result["question"])}</div>', unsafe_allow_html=True)
        st.markdown(result["final_answer"])
        st.download_button(
            "↓  Download final answer",
            data=result["final_answer"],
            file_name="trimind_final_answer.txt",
            mime="text/plain",
        )
        st.markdown("### Behind the answer")
        agent_tab, moderator_tab, judge_tab = st.tabs(["Agent perspectives", "Moderator", "Judge"])
        with agent_tab:
            for name, answer in result["answers"].items():
                with st.expander(name, expanded=False):
                    st.markdown(answer)
        with moderator_tab:
            st.markdown(result["discussion"])
        with judge_tab:
            st.markdown(result["judgment"])

elif page == "Session History":
    st.markdown("### Your recent sessions")
    history = st.session_state.trimind_history
    if not history:
        st.info("Your completed analyses will appear here during this app session.")
    else:
        st.caption(f"{len(history)} analysis session(s) in this app session.")
        for index, item in enumerate(history):
            with st.expander(item["question"], expanded=(index == 0)):
                st.markdown(item["final_answer"])
                st.download_button(
                    "↓ Download this answer",
                    data=item["final_answer"],
                    file_name=f"trimind_answer_{index + 1}.txt",
                    mime="text/plain",
                    key=f"history_download_{index}",
                )
        if st.button("Clear session history", type="secondary"):
            st.session_state.trimind_history = []
            st.session_state.trimind_result = None
            st.rerun()

elif page == "About TriMind":
    st.markdown("### Intelligence through multiple perspectives")
    st.write(
        "TriMind Arena is a multi-agent AI study workspace. Instead of relying on one response, "
        "it gathers three independent perspectives, compares them, evaluates their strengths, "
        "and synthesizes a final response."
    )
    st.markdown("#### How the pipeline works")
    stages = [
        ("01", "Ask", "You submit a question."),
        ("02", "Explore", "Expert, Critical Thinker and Practical Solver respond independently."),
        ("03", "Discuss", "The moderator identifies agreements, differences and gaps."),
        ("04", "Evaluate", "The judge scores the responses against shared criteria."),
        ("05", "Synthesize", "A final response combines the strongest supported insights."),
    ]
    for number, title, description in stages:
        st.markdown(f"**{number} · {title}**  \n{description}")
    st.warning("AI-generated responses and evaluations can contain errors. Verify important information with reliable sources.")

st.divider()
st.markdown(
    f'<div class="footer"><b>TriMind Arena</b> &nbsp;·&nbsp; Multi-Agent AI Workspace &nbsp;·&nbsp; {MODEL}</div>',
    unsafe_allow_html=True,
)
