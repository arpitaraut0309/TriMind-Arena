
import streamlit as st
from agents import MODEL, get_all_answers
from judges import (
    generate_discussion,
    judge_answers,
    generate_final_answer,
)


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="TriMind | AI Arena",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =====================================================
# SESSION STATE
# =====================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "page" not in st.session_state:
    st.session_state.page = "🏠 Study Arena"


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown(
    """
    <style>
    .stApp {
        background-color: #0b1020;
        color: #eef2ff;
    }

    [data-testid="stSidebar"] {
        background-color: #10182b;
        border-right: 1px solid #27334d;
    }

    [data-testid="stChatMessage"] {
        border: 1px solid #27334d;
        border-radius: 14px;
        padding: 14px;
        margin-bottom: 12px;
    }

    .stChatInput textarea {
        background-color: #151f35 !important;
        color: #eef2ff !important;
    }

    div[data-testid="stExpander"] {
        border: 1px solid #27334d;
        border-radius: 12px;
    }

    .stButton button {
        border-radius: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def render_assistant_message(message, index):
    """Display an assistant response and optional details."""

    if message.get("is_error"):
        st.error(message["content"])
        return

    st.markdown(message["content"])

    # Explore the three agent perspectives
    answers = message.get("answers", {})

    if answers:
        with st.expander("🧠 Explore Agent Perspectives"):

            for name, answer in answers.items():
                st.markdown(f"### {name}")
                st.markdown(answer)
                st.divider()

    # Optional explanation
    discussion = message.get("discussion", "")
    judgment = message.get("judgment", "")

    if discussion or judgment:
        with st.expander("💡 Why this answer?"):

            st.caption(
                "A concise summary of how the agents' "
                "responses were compared and evaluated."
            )

            if discussion:
                st.markdown("### Agent Comparison")
                st.markdown(discussion)

            if judgment:
                st.markdown("### Evaluation Summary")
                st.markdown(judgment)

    # Download individual response
    st.download_button(
        label="⬇️ Download Answer",
        data=message["content"],
        file_name=f"trimind_answer_{index}.txt",
        mime="text/plain",
        key=f"download_answer_{index}",
    )


def render_chat_history():
    """Display all messages in the current conversation."""

    for index, message in enumerate(st.session_state.messages):

        if message["role"] == "user":

            with st.chat_message("user", avatar="👤"):
                st.markdown(message["content"])

        else:

            with st.chat_message("assistant", avatar="🧠"):
                render_assistant_message(message, index)


def create_transcript():
    """Create a downloadable conversation transcript."""

    transcript = []

    for message in st.session_state.messages:

        if message["role"] == "user":
            transcript.append(
                f"USER:\n{message['content']}"
            )

        else:
            transcript.append(
                f"TRIMIND:\n{message['content']}"
            )

    return "\n\n" + ("\n\n" + "-" * 50 + "\n\n").join(transcript)


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("# 🧠 TriMind")
    st.caption("Multi-Agent Intelligence")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "🏠 Study Arena",
            "📚 Session Results",
            "ℹ️ About TriMind",
        ],
        key="page",
    )

    st.divider()

    st.markdown("### Your AI Team")

    st.markdown(
        """
        **🔬 Expert Agent**

        Provides accurate and informative answers.

        **🧐 Critical Thinker**

        Examines assumptions and identifies gaps.

        **⚙️ Practical Solver**

        Focuses on actionable solutions.
        """
    )

    st.divider()

    st.caption(f"Model: {MODEL}")

    if st.button(
        "＋ New Chat",
        use_container_width=True,
    ):
        st.session_state.messages = []
        st.rerun()

    st.caption("TriMind AI Arena | 2026")


# =====================================================
# STUDY ARENA
# =====================================================

if page == "🏠 Study Arena":

    # Hero section
    st.html(
        """
        <div style="
            text-align:center;
            padding:30px 10px 25px 10px;
        ">

            <div style="
                color:#a5b4fc;
                font-size:13px;
                font-weight:700;
                letter-spacing:4px;
                margin-bottom:15px;
            ">
                ✦ MULTI-AGENT INTELLIGENCE
            </div>

            <h1 style="
                color:#eef2ff;
                font-size:48px;
                font-weight:800;
                margin-bottom:15px;
            ">
                Think smarter.<br>
                Learn deeper.
            </h1>

            <p style="
                color:#9aa9c4;
                font-size:17px;
                line-height:1.8;
                max-width:750px;
                margin:auto;
            ">
                One question. Three AI perspectives.
                A moderator compares responses, a judge evaluates
                them, and TriMind synthesizes the strongest insights
                into one useful answer.
            </p>

        </div>
        """
    )

    st.divider()

    # Welcome screen
    if not st.session_state.messages:

        st.html(
            """
            <div style="
                background:linear-gradient(
                    135deg,
                    #171f3c,
                    #182d45
                );
                border:1px solid #34415e;
                border-radius:18px;
                padding:35px 20px;
                text-align:center;
                margin:25px 0;
            ">

                <div style="font-size:42px;">
                    🧠
                </div>

                <h2 style="
                    color:#eef2ff;
                    margin-top:15px;
                ">
                    Welcome to TriMind
                </h2>

                <p style="
                    color:#9aa9c4;
                    font-size:16px;
                ">
                    Start a conversation with your
                    three-agent AI team.
                </p>

            </div>
            """
        )

        st.markdown("### What would you like to explore?")

        st.caption(
            "Ask questions, solve problems, learn concepts, "
            "or continue with follow-up questions."
        )

    # Display previous conversation
    render_chat_history()

    # Chat input
    prompt = st.chat_input(
        "Ask TriMind anything..."
    )

    if prompt and prompt.strip():

        clean_question = prompt.strip()

        # Preserve previous conversation for context
        history_for_ai = [
            {
                "role": message["role"],
                "content": message["content"],
            }
            for message in st.session_state.messages
            if not message.get("is_error")
        ]

        # Add current user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": clean_question,
            }
        )

        # Show current question
        with st.chat_message("user", avatar="👤"):
            st.markdown(clean_question)

        # Generate the response
        try:

            with st.spinner(
                "TriMind is thinking..."
            ):

                # Step 1: Three agents generate answers
                answers = get_all_answers(
                    clean_question,
                    history_for_ai,
                )

                # Step 2: Moderator compares answers
                discussion = generate_discussion(
                    clean_question,
                    answers,
                    history_for_ai,
                )

                # Step 3: Judge evaluates answers
                judgment = judge_answers(
                    clean_question,
                    answers,
                    discussion,
                    history_for_ai,
                )

                # Step 4: Final synthesis
                final_answer = generate_final_answer(
                    clean_question,
                    answers,
                    discussion,
                    judgment,
                    history_for_ai,
                )

            # Save complete result
            assistant_message = {
                "role": "assistant",
                "content": final_answer,
                "answers": answers,
                "discussion": discussion,
                "judgment": judgment,
            }

            st.session_state.messages.append(
                assistant_message
            )

        except Exception as error:

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": (
                        "I couldn't complete your request. "
                        f"Please try again.\n\nDetails: {error}"
                    ),
                    "is_error": True,
                }
            )

        # Refresh to display the completed response
        st.rerun()


# =====================================================
# SESSION RESULTS
# =====================================================

elif page == "📚 Session Results":

    st.title("📚 Session Results")

    st.caption(
        "Review the questions and answers from your current session."
    )

    messages = st.session_state.messages

    user_questions = [
        message for message in messages
        if message["role"] == "user"
    ]

    assistant_answers = [
        message for message in messages
        if message["role"] == "assistant"
        and not message.get("is_error")
    ]

    col1, col2 = st.columns(2)

    col1.metric(
        "Questions Asked",
        len(user_questions),
    )

    col2.metric(
        "Answers Generated",
        len(assistant_answers),
    )

    st.divider()

    if messages:

        render_chat_history()

        st.divider()

        st.download_button(
            label="⬇️ Download Complete Conversation",
            data=create_transcript(),
            file_name="trimind_conversation.txt",
            mime="text/plain",
            use_container_width=True,
        )

    else:

        st.info(
            "No conversations yet. Start asking questions "
            "in the Study Arena!"
        )


# =====================================================
# ABOUT TRIMIND
# =====================================================

elif page == "ℹ️ About TriMind":

    st.title("ℹ️ About TriMind")

    st.markdown(
        """
        ## Think smarter. Learn deeper.

        TriMind is a multi-agent AI system designed to
        generate more useful answers through collaboration
        between three specialized AI agents.

        ### 🧠 How TriMind Works

        **1. Expert Agent**

        Generates an informative and relevant response.

        **2. Critical Thinker**

        Evaluates assumptions, identifies gaps, and
        considers alternative perspectives.

        **3. Practical Solver**

        Focuses on practical solutions and actionable steps.

        **4. Discussion Moderator**

        Compares the three responses and identifies
        agreements, differences, and useful insights.

        **5. Judge Agent**

        Evaluates the responses based on correctness,
        relevance, reasoning, usefulness, and completeness.

        **6. Final Synthesis**

        Combines the strongest supported insights into
        one clear and useful answer.

        ---

        ### ✨ Key Features

        - Three-agent collaboration
        - Context-aware follow-up conversations
        - Optional agent perspectives
        - Explainable answer summaries
        - Downloadable answers
        - Session-based conversation history

        ---

        ### Technology

        - Python
        - Streamlit
        - Google Gemini API
        - Parallel execution using ThreadPoolExecutor

        ---

        **TriMind | Multi-Agent AI Arena**
        """
    )

    st.caption(
        "Built to make AI responses more collaborative, "
        "useful, and transparent."
    )
