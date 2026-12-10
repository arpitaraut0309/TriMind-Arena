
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

Write a balanced discussion with these sections:
1. Areas of agreement
2. Areas of disagreement
3. Strongest arguments from each agent
4. Weaknesses, missing information, or assumptions
5. Best combined approach

Discuss the actual answers above. Do not invent disagreement if there is none.
Do not declare a winner based only on writing style.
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

Evaluate all three agents using:
- Correctness
- Relevance to the question
- Quality of reasoning
- Practical usefulness
- Completeness

Give each criterion a score out of 10 for each agent.
Calculate each agent's average score out of 10.
Explain the scores briefly and identify the strongest answer.

Judge the substance of the answers, not just their length or style.
Do not claim to verify facts you have not verified.
If the agents are similarly strong, say so.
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
- Answer the original question directly.
- Combine the strongest supported insights from the agents.
- Resolve differences where possible and mention meaningful uncertainty.
- Do not copy the three agent answers one after another.
- Do not include agent introductions or repeat the moderator report.
- Use headings or bullets when they improve readability.
- Never claim something is correct merely because the judge gave it a high score.
"""
    return generate_text(prompt)
