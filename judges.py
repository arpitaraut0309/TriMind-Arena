
from agents import generate_text, format_history


def _format_answers(answers: dict) -> str:
    """Format agent answers for the moderator and judge."""

    return "\n\n".join(
        f"### {name}\n{answer}"
        for name, answer in answers.items()
    )


def _build_context(question: str, conversation_history: list) -> str:
    """Build conversation context for the analysis pipeline."""

    history = format_history(conversation_history or [])

    return f"""
PREVIOUS CONVERSATION:
{history}

LATEST USER MESSAGE:
{question}
"""


def generate_discussion(
    question: str,
    answers: dict,
    conversation_history: list = None,
) -> str:
    """Compare the three agents' answers using conversation context."""

    if not question.strip() or not answers:
        raise ValueError(
            "A question and agent answers are required."
        )

    formatted_answers = _format_answers(answers)
    context = _build_context(question, conversation_history)

    prompt = f"""
You are the Discussion Moderator of TriMind AI Arena.

{context}

THREE AGENT ANSWERS:
{formatted_answers}

Write a concise comparison using these sections:

1. Agreement: The main point shared by the agents.
2. Differences: Only meaningful differences.
3. Strengths and gaps: One brief point for each agent where useful.
4. Best combined approach: The key takeaway.

INSTRUCTIONS:
- Understand the latest question using previous conversation.
- Discuss only the actual answers above.
- Do not invent disagreement or weaknesses.
- Do not declare a winner based only on writing style or response length.
- Keep the discussion around 100-150 words unless necessary.
"""

    return generate_text(prompt)


def judge_answers(
    question: str,
    answers: dict,
    discussion: str,
    conversation_history: list = None,
) -> str:
    """Evaluate agent responses using consistent criteria."""

    if not answers:
        raise ValueError("Agent answers are required.")

    formatted_answers = _format_answers(answers)
    context = _build_context(question, conversation_history)

    prompt = f"""
You are the Judge Agent of TriMind AI Arena.

{context}

AGENT ANSWERS:
{formatted_answers}

MODERATOR DISCUSSION:
{discussion}

Evaluate all three agents using these criteria:

- Correctness
- Relevance
- Reasoning
- Practical usefulness
- Completeness

Give each criterion a score out of 10.
Calculate each agent's average and present the results compactly in a table.

Add:
- One-sentence justification per agent.
- Identify the strongest answer, or state that results are close.

INSTRUCTIONS:
- Judge substance, not length or writing style.
- Do not claim to verify facts you have not verified.
- Evaluate relevance to the latest user message.
- Use previous conversation to understand the question.
- Do not reward an answer for being longer.

Keep the evaluation concise, normally under 180 words.
"""

    return generate_text(prompt)


def generate_final_answer(
    question: str,
    answers: dict,
    discussion: str,
    judgment: str,
    conversation_history: list = None,
) -> str:
    """Synthesize a direct answer using the pipeline findings."""

    formatted_answers = _format_answers(answers)
    context = _build_context(question, conversation_history)

    prompt = f"""
You are the Final Synthesis Agent of TriMind AI Arena.

{context}

AGENT ANSWERS:
{formatted_answers}

MODERATOR DISCUSSION:
{discussion}

JUDGE EVALUATION:
{judgment}

Produce one clear, useful final answer to the LATEST USER MESSAGE.

REQUIREMENTS:
- Understand follow-up questions using previous conversation.
- Answer the latest question directly.
- Combine the strongest relevant and supported insights.
- Usually keep the answer around 80-160 words.
- Use short paragraphs or 3-6 useful bullets where appropriate.
- Include examples only when useful.
- Preserve important details and caveats.
- Resolve differences where possible.
- Mention meaningful uncertainty briefly.
- Do not copy agent responses one after another.
- Do not repeat the moderator report.
- Never claim something is correct merely because the judge gave it a high score.
- Do not answer an earlier question unless it is needed to answer the latest one.

Use simple, understandable language.
"""

    return generate_text(prompt)
