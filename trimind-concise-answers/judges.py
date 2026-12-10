
from agents import generate_text


def _format_answers(answers: dict) -> str:
    """Format the agents' answers for the moderator and judge."""
    return "\n\n".join(
        f"### {name}\n{answer}"
        for name, answer in answers.items()
    )


def generate_discussion(question: str, answers: dict) -> str:
    """Compare the three agents' answers."""
    if not question.strip() or not answers:
        raise ValueError("A question and agent answers are required.")

    formatted_answers = _format_answers(answers)

    prompt = f"""
You are the Discussion Moderator of TriMind AI Arena.

USER QUESTION:
{question}

THREE AGENT ANSWERS:
{formatted_answers}

Write a concise comparison using these sections:
1. Agreement: the main point shared by the agents.
2. Differences: only meaningful differences; say "No major disagreement" when appropriate.
3. Strengths and gaps: one brief point for each agent where useful.
4. Best combined approach: the key takeaway.

Keep the whole discussion to about 100-150 words unless the question genuinely requires more.
Discuss only the actual answers above. Do not invent disagreement or weaknesses.
Do not declare a winner based only on writing style or response length.
"""
    return generate_text(prompt)


def judge_answers(
    question: str,
    answers: dict,
    discussion: str,
) -> str:
    """Evaluate each agent against consistent criteria."""
    formatted_answers = _format_answers(answers)

    prompt = f"""
You are the Judge Agent of TriMind AI Arena.

USER QUESTION:
{question}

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

Give each criterion a score out of 10, calculate each agent's average, and present the results compactly in a table.
Add only a one-sentence justification per agent and identify the strongest answer, or state that the results are close.
Keep the evaluation concise (normally under 180 words).

Judge substance, not length, confidence, or writing style. Do not claim to verify facts you have not verified. Do not reward an answer for being longer.
"""
    return generate_text(prompt)


def generate_final_answer(
    question: str,
    answers: dict,
    discussion: str,
    judgment: str,
) -> str:
    """Synthesize a direct answer using the pipeline's findings."""
    formatted_answers = _format_answers(answers)

    prompt = f"""
You are the Final Synthesis Agent of TriMind AI Arena.

ORIGINAL USER QUESTION:
{question}

AGENT ANSWERS:
{formatted_answers}

MODERATOR DISCUSSION:
{discussion}

JUDGE EVALUATION:
{judgment}

Produce one clear, useful final answer to the ORIGINAL USER QUESTION.

Requirements:
- Answer the original question directly in concise, clear language.
- Usually keep the answer to about 80-160 words; use more only when the question requires it.
- Combine only the strongest, relevant and supported insights from the agents.
- Prefer short paragraphs or 3-6 useful bullets. Avoid filler, repetition, lengthy introductions, and generic closing remarks.
- Include an example only when it materially improves understanding.
- Preserve essential details, steps, and caveats; do not sacrifice accuracy or completeness just to meet a word target.
- Resolve differences where possible and mention meaningful uncertainty briefly.
- Do not copy the three agent answers one after another or repeat the moderator report.
- Never claim something is correct merely because the judge gave it a high score.
"""
    return generate_text(prompt)
