
import os
from concurrent.futures import ThreadPoolExecutor, as_completed

from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")

if not API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY is missing. Add it to your .env file."
    )

client = genai.Client(api_key=API_KEY)


def generate_text(prompt: str) -> str:
    """Generate text without repeatedly retrying quota failures."""
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
        )

        result = response.text
        if not result or not result.strip():
            raise RuntimeError("The AI model returned an empty response.")

        return result.strip()

    except Exception as exc:
        message = str(exc)
        upper_message = message.upper()

        if (
            "429" in message
            or "RESOURCE_EXHAUSTED" in upper_message
            or "QUOTA" in upper_message
        ):
            raise RuntimeError(
                "Gemini quota or rate limit reached. "
                "Stop and check your Google AI Studio quota before retrying."
            ) from exc

        raise RuntimeError(f"Gemini API request failed: {message}") from exc


def ask_agent(role: str, question: str) -> str:
    """Ask one agent to answer the user's actual question."""
    prompt = f"""
You are the {role} in TriMind AI Arena.

USER QUESTION:
{question}

Instructions:
- Answer the user's question directly.
- Do not ask for the question again; it is included above.
- Do not introduce yourself or describe your role.
- Give useful reasoning, relevant examples, and a clear conclusion.
- If the question is ambiguous, state any reasonable assumption.
- Do not invent facts.
"""
    return generate_text(prompt)


def get_all_answers(question: str) -> dict:
    """Generate answers from the three agents in parallel."""
    if not question or not question.strip():
        raise ValueError("Please enter a question before starting.")

    roles = [
        "Expert Agent",
        "Critical Thinker",
        "Practical Solver",
    ]

    answers = {}

    with ThreadPoolExecutor(max_workers=3) as executor:
        future_to_role = {
            executor.submit(ask_agent, role, question.strip()): role
            for role in roles
        }

        for future in as_completed(future_to_role):
            role = future_to_role[future]
            answers[role] = future.result()

    # Return answers in a consistent order.
    return {role: answers[role] for role in roles}
