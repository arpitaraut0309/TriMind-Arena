import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("Gemini_API_KEY")

client = genai.Client(api_key=api_key)


DISCUSSION_PROMPT = """
You are the Discussion Moderator of a multi-agent AI Arena.

Three AI agents have independently answered the same question.

Your task is to conduct a structured debate analysis.

Analyze the responses carefully.

Your analysis MUST contain these sections:

1. AGREEMENT
What ideas do the agents agree on?

2. DISAGREEMENT
Where do the agents have different opinions?

3. STRONGEST ARGUMENTS
Identify the strongest argument from each agent.

4. WEAKNESSES
Identify weaknesses, missing information or questionable reasoning.

5. BEST COMBINED APPROACH
Explain which ideas from the three agents should be combined
to create the strongest final answer.

6. PRELIMINARY WINNER
Based only on the quality of reasoning, identify which agent
currently appears strongest.

Be objective.
Do not choose an agent simply because of its persona.
"""


def discuss_answers(question, answers):

    discussion_input = f"""
ORIGINAL QUESTION:
{question}


==============================
EXPERT AGENT
==============================
{answers["Expert"]}


==============================
CRITICAL THINKER
==============================
{answers["Critical Thinker"]}


==============================
PRACTICAL SOLVER
==============================
{answers["Practical Solver"]}


Now analyze and moderate the discussion.
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=discussion_input,
        config={
            "system_instruction": DISCUSSION_PROMPT
        }
    )

    return response.text

JUDGE_PROMPT = """
You are the Judge Agent in a multi-agent AI Arena.

Three AI agents answered the same question.

Your job is to objectively evaluate their answers.

Evaluate each agent on these five criteria:

1. Correctness
2. Relevance
3. Reasoning
4. Practicality
5. Completeness

Give each criterion a score from 0 to 10.

Then calculate the average score for each agent.

Finally:

- Identify the winner
- Explain why the winner is better
- Mention important strengths of the other agents

Do NOT choose a winner based on the agent's persona.
Judge only the quality of the answer.

Return the result in a clear structured format.
"""


def judge_answers(question, answers, discussion):

    judge_input = f"""
ORIGINAL QUESTION:
{question}


==============================
EXPERT ANSWER
==============================
{answers["Expert"]}


==============================
CRITICAL THINKER ANSWER
==============================
{answers["Critical Thinker"]}


==============================
PRACTICAL SOLVER ANSWER
==============================
{answers["Practical Solver"]}


==============================
DISCUSSION ANALYSIS
==============================
{discussion}


Now evaluate all three agents and select the best answer.
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=judge_input,
        config={
            "system_instruction": JUDGE_PROMPT
        }
    )

    return response.text

FINAL_PROMPT = """
You are the Final Answer Agent in TriMind Arena.

You have received:
- The original user question
- Three independent AI answers
- A discussion between the agents
- The Judge's evaluation

Your task is to create the best possible final answer for the user.

Rules:

1. Use the strongest and most accurate information from all agents.
2. Give more importance to arguments supported by the discussion and judge.
3. Do not blindly copy the winning agent.
4. Remove weak, repetitive or irrelevant information.
5. If the agents disagree, resolve the disagreement logically.
6. Do not mention internal agent discussions unless necessary.
7. Give a clear, natural and useful answer.

The final response should feel like one high-quality answer,
not a collection of three AI responses.
"""


def generate_final_answer(question, answers, discussion, judge_result):

    final_input = f"""
ORIGINAL QUESTION:
{question}


==============================
EXPERT ANSWER
==============================
{answers["Expert"]}


==============================
CRITICAL THINKER ANSWER
==============================
{answers["Critical Thinker"]}


==============================
PRACTICAL SOLVER ANSWER
==============================
{answers["Practical Solver"]}


==============================
DISCUSSION
==============================
{discussion}


==============================
JUDGE RESULT
==============================
{judge_result}


Now create the final answer for the user.
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=final_input,
        config={
            "system_instruction": FINAL_PROMPT
        }
    )

    return response.text