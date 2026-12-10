
import os
import time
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
    """Generate text with automatic retry for temporary Gemini errors."""

    max_attempts = 3

    for attempt in range(max_attempts):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt,
            )

            result = response.text

            if not result or not result.strip():
                raise RuntimeError(
                    "The AI model returned an empty response."
                )

            return result.strip()

        except Exception as exc:
            message = str(exc)
            upper = message.upper()

            if (
                "429" in message
                or "RESOURCE_EXHAUSTED" in upper
                or "QUOTA" in upper
            ):
                raise RuntimeError(
                    "Gemini quota or rate limit reached. "
                    "Please check your API usage."
                ) from exc

            temporary_error = any(
                error in upper
                for error in [
                    "503",
                    "UNAVAILABLE",
                    "500",
                    "INTERNAL",
                    "502",
                    "504",
                    "TIMEOUT",
                    "TIMED OUT",
                ]
            )

            if temporary_error and attempt < max_attempts - 1:
                wait_time = 2 ** (attempt + 1)
                print(
                    f"Gemini temporarily unavailable. "
                    f"Retrying in {wait_time} seconds..."
                )
                time.sleep(wait_time)
                continue

            if temporary_error:
                raise RuntimeError(
                    "Gemini is temporarily unavailable after "
                    "3 attempts. Please try again later."
                ) from exc

            raise RuntimeError(
                f"Gemini API request failed: {message}"
            ) from exc


def format_history(conversation_history: list) -> str:
    """Format recent conversation messages for agent context."""

    if not conversation_history:
        return "No previous conversation."

    recent_messages = conversation_history[-10:]

    formatted = []

    for message in recent_messages:
        role = message.get("role", "user")
        content = message.get("content", "")

        if content:
            speaker = "User" if role == "user" else "TriMind"
            formatted.append(f"{speaker}: {content}")

    return "\n".join(formatted)


def ask_agent(
    role: str,
    question: str,
    conversation_history: list = None,
) -> str:
    """Generate an agent response using conversation context."""

    history = format_history(conversation_history or [])

    prompt = f"""
You are the {role} in TriMind AI Arena.

PREVIOUS CONVERSATION:
{history}

LATEST USER MESSAGE:
{question}

INSTRUCTIONS:
- Understand the latest message using previous conversation context.
- Answer follow-up questions without asking the user to repeat context.
- If the user refers to an earlier topic, identify that topic from history.
- Answer directly and accurately.
- Keep answers concise, usually 80-140 words.
- Use 3-6 short bullet points when appropriate.
- Avoid unnecessary introductions and conclusions.
- Include examples only when useful.
- Preserve important explanations.
- Never invent facts.
- Do not introduce yourself.
- Use simple, understandable language.
- Prioritize the latest user message.
"""

    return generate_text(prompt)


def get_all_answers(
    question: str,
    conversation_history: list = None,
) -> dict:
    """Get responses from all three agents concurrently."""

    if not question or not question.strip():
        raise ValueError(
            "Please enter a question before starting."
        )

    roles = [
        "Expert Agent",
        "Critical Thinker",
        "Practical Solver",
    ]

    answers = {}

    with ThreadPoolExecutor(max_workers=3) as executor:

        future_to_role = {
            executor.submit(
                ask_agent,
                role,
                question.strip(),
                conversation_history or [],
            ): role
            for role in roles
        }

        for future in as_completed(future_to_role):
            role = future_to_role[future]
            answers[role] = future.result()

    return {
        role: answers[role]
        for role in roles
    }
