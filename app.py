
import streamlit as st

from agents import MODEL, get_all_answers
from judges import (
    generate_discussion,
    judge_answers,
    generate_final_answer,
)

st.set_page_config(
    page_title="TriMind | AI Study Arena",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- CUSTOM DESIGN ----------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    .stApp {
        background: #0b1020;
        color: #eef2ff;
        font-family: 'Inter', sans-serif;
    }

    [data-testid="stHeader"] {
        background: rgba(11, 16, 32, 0.85);
    }

    [data-testid="stSidebar"] {
        background: #11182b;
        border-right: 1px solid #26304a;
    }

    .hero {
        padding: 30px;
        border-radius: 24px;
        background: linear-gradient(120deg, #20265a 0%, #35265f 55%, #153e59 100%);
        border: 1px solid #484b83;
        margin-bottom: 25px;
    }

    .eyebrow {
        color: #b9b7ff;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-size: 12px;
        font-weight: 700;
    }

    .hero h1 {
        color: white;
        font-size: clamp(30px, 4vw, 46px);
        font-weight: 800;
        margin: 12px 0;
        line-height: 1.15;
    }

    .hero p {
        color: #d4d9f5;
        font-size: 16px;
        line-height: 1.7;
        max-width: 720px;
    }

    .section-label {
        color: #a5b4fc;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin: 18px 0 8px;
    }

    .agent-card {
        background: #131c30;
        border: 1px solid #2a3652;
        border-radius: 16px;
        padding: 19px;
        min-height: 155px;
        margin-bottom: 10px;
    }

    .agent-icon {
        font-size: 25px;
        margin-bottom: 10px;
    }

    .agent-card h3 {
        color: #f1f5ff;
        font-size: 17px;
        margin: 4px 0 8px;
    }

    .agent-card p {
        color: #aebbd3;
        font-size: 13px;
        line-height: 1.6;
        margin-bottom: 0;
    }

    .answer-card {
        background: #121b2e;
        border: 1px solid #344363;
        border-left: 4px solid #8b7cff;
        border-radius: 16px;
        padding: 22px;
        margin: 12px 0 20px;
    }

    .small-muted {
        color: #9aa9c4;
        font-size: 12px;
    }

    div[data-testid="stForm"] {
        background: #111a2d;
        border: 1px solid #293650;
        border-radius: 18px;
        padding: 22px;
    }

    div.stButton > button[kind="primary"],
    div[data-testid="stFormSubmitButton"] button {
        background: linear-gradient(90deg, #7467f0, #5b83f5);
        color: white;
        border: none;
        border-radius: 10px;
        font-weight: 700;
        min-height: 46px;
    }

    div[data-testid="stDownloadButton"] button {
        border-radius: 10px;
        border: 1px solid #6675c9;
    }

    [data-testid="stExpander"] {
        background: #111a2d;
        border: 1px solid #293650;
        border-radius: 12px;
    }

    [data-testid="stMetric"] {
        background: #131c30;
        border: 1px solid #293650;
        border-radius: 13px;
        padding: 15px;
    }

    hr {
        border-color: #293650;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("## 🧠 TriMind")
    st.caption("MULTI-AGENT AI WORKSPACE")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["🏠 Study Arena", "📚 Session Results", "ℹ️ About TriMind"],
        label_visibility="visible",
    )

    st.divider()

    st.markdown("### ⚙️ System")
    st.markdown("🟢 Application interface loaded")
    st.caption(f"Configured model: {MODEL}")

    st.divider()
    st.caption("Think smarter. Learn deeper.")
    st.caption("TriMind Study Arena · Academic AI")

# ---------- HERO ----------
st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">✦ Multi-Agent Intelligence</div>
        <h1>Think smarter.<br>Learn deeper.</h1>
        <p>
            One question. Three AI perspectives. A moderator to compare
            responses, a judge to evaluate them, and a final answer
            that brings the strongest insights together.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- AGENT OVERVIEW ----------
if page == "🏠 Study Arena":
    st.markdown(
        '<div class="section-label">YOUR AI TEAM</div>',
        unsafe_allow_html=True,
    )

    agent_columns = st.columns(3)

    agent_info = [
        (
            "🎓",
            "Expert Agent",
            "Builds a clear, structured response with key concepts and explanations.",
        ),
        (
            "🔎",
            "Critical Thinker",
            "Examines reasoning, assumptions, and potential weaknesses.",
        ),
        (
            "🛠️",
            "Practical Solver",
            "Focuses on practical steps, examples, and applicable solutions.",
        ),
    ]

    for column, (icon, name, description) in zip(
        agent_columns, agent_info
    ):
        with column:
            st.markdown(
                f"""
                <div class="agent-card">
                    <div class="agent-icon">{icon}</div>
                    <h3>{name}</h3>
                    <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        """
        <div class="small-muted">
            + Moderator compares the responses &nbsp; · &nbsp;
            + Judge evaluates &nbsp; · &nbsp;
            + Final answer synthesizes insights
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### ✨ What would you like to explore?")
    st.caption(
        "Ask an academic question, understand a concept, or solve a problem."
    )

    with st.form("question_form"):
        question = st.text_area(
            "YOUR QUESTION",
            placeholder=(
                "Example: Explain neural networks with a simple example..."
            ),
            height=130,
            max_chars=5000,
        )

        submitted = st.form_submit_button(
            "🚀  Run TriMind Analysis",
            type="primary",
            use_container_width=True,
        )

    if submitted:
        clean_question = question.strip()

        if not clean_question:
            st.warning("Please enter a question before starting.")
            st.stop()

        st.session_state.pop("trimind_result", None)

        try:
            with st.status(
                "TriMind is analyzing your question...",
                expanded=True,
            ) as status:
                st.write("① Three AI agents are generating responses...")
                answers = get_all_answers(clean_question)

                st.write("② Moderator is comparing the responses...")
                discussion = generate_discussion(clean_question, answers)

                st.write("③ Judge is evaluating the responses...")
                judgment = judge_answers(
                    clean_question,
                    answers,
                    discussion,
                )

                st.write("④ Synthesizing the final answer...")
                final_answer = generate_final_answer(
                    clean_question,
                    answers,
                    discussion,
                    judgment,
                )

                st.session_state["trimind_result"] = {
                    "question": clean_question,
                    "answers": answers,
                    "discussion": discussion,
                    "judgment": judgment,
                    "final_answer": final_answer,
                }

                status.update(
                    label="Analysis completed successfully!",
                    state="complete",
                    expanded=False,
                )

        except Exception as exc:
            st.error(f"Analysis failed: {exc}")
            st.info(
                "If this mentions quota or rate limits, check your API "
                "quota before running the analysis again."
            )

    result = st.session_state.get("trimind_result")

    if result:
        st.divider()
        st.markdown("## 💎 Your Synthesized Answer")
        st.caption("GENERATED BY THE TRIMIND ANALYSIS PIPELINE")

        st.markdown(
            f"""
            <div class="answer-card">
                <div class="eyebrow">✦ Final Response</div>
                <p style="color:#dbe4ff; margin-top:12px;">
                    {result["question"]}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(result["final_answer"])

        st.download_button(
            label="⬇️ Download Final Answer",
            data=result["final_answer"],
            file_name="trimind_final_answer.txt",
            mime="text/plain",
        )

        st.divider()
        st.markdown("## 🔬 Explore the Analysis")

        tab_agents, tab_moderator, tab_judge = st.tabs(
            [
                "🤖 Agent Responses",
                "💬 Moderator",
                "⚖️ Judge",
            ]
        )

        with tab_agents:
            for name, answer in result["answers"].items():
                with st.expander(f"🤖 {name}"):
                    st.markdown(answer)

        with tab_moderator:
            st.markdown(result["discussion"])

        with tab_judge:
            st.markdown(result["judgment"])

elif page == "📚 Session Results":
    st.markdown("## 📚 Session Results")
    result = st.session_state.get("trimind_result")

    if result:
        st.markdown("### Latest question")
        st.write(result["question"])
        st.markdown("### Final answer")
        st.markdown(result["final_answer"])

        st.download_button(
            "⬇️ Download answer",
            data=result["final_answer"],
            file_name="trimind_final_answer.txt",
            mime="text/plain",
        )
    else:
        st.info(
            "Your results will appear here after you complete an analysis "
            "in this session."
        )

elif page == "ℹ️ About TriMind":
    st.markdown("## ℹ️ About TriMind Study Arena")
    st.write(
        "TriMind is a multi-agent AI study assistant that combines "
        "three specialized perspectives with a moderator and judge."
    )

    st.markdown("### How it works")
    st.markdown(
        """
        1. **Ask:** Submit an academic or general question.
        2. **Analyze:** Three specialized agents independently respond.
        3. **Discuss:** The moderator compares their responses.
        4. **Evaluate:** The judge assesses the responses.
        5. **Synthesize:** The final answer combines useful insights.
        """
    )

    st.warning(
        "AI responses and judge evaluations can still contain errors. "
        "Verify important information with reliable sources."
    )

# ---------- FOOTER ----------
st.divider()
st.markdown(
    f"""
    <div style="text-align:center; padding:10px 0 20px;">
        <div style="color:#a5b4fc; font-weight:700;">
            🧠 TriMind AI Arena
        </div>
        <div class="small-muted">
            Multi-Agent Study Assistance · Model: {MODEL}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
