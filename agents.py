import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from dotenv import load_dotenv
from google import genai



# LOAD ENVIRONMENT VARIABLES


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )



# GEMINI CLIENT


client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.6-flash"



# AGENT PERSONAS


EXPERT_PROMPT = """
You are the Expert Agent.

Your role is to provide factual, logical and accurate answers.

Focus on:
- Correct information
- Clear reasoning
- Relevant facts
- Avoid unsupported claims

Give a clear and well-structured answer.
"""


CRITIC_PROMPT = """
You are the Critical Thinker Agent.

Your role is to critically analyze the question.

Focus on:
- Identifying assumptions
- Finding weaknesses
- Finding possible mistakes
- Considering alternative viewpoints
- Challenging weak reasoning

Do not blindly agree.
Give a balanced and logical answer.
"""


PRACTICAL_PROMPT = """
You are the Practical Problem Solver Agent.

Your role is to provide realistic and useful solutions.

Focus on:
- Real-world applicability
- Feasibility
- Practical recommendations
- Actionable suggestions
- User needs

Prefer solutions that can actually be implemented.
"""



# ASK ONE AGENT


def ask_agent(agent_name, question, instruction):

    max_retries = 3

    for attempt in range(max_retries):

        try:
            print(
                f"[{agent_name}] Attempt {attempt + 1}/{max_retries}"
            )

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=question,
                config={
                    "system_instruction": instruction
                }
            )

            if response and response.text:
                return {
                    "agent": agent_name,
                    "answer": response.text
                }

            return {
                "agent": agent_name,
                "answer": "No response generated."
            }

        except Exception as e:

            print(
                f"[{agent_name}] Error: {e}"
            )

            if attempt < max_retries - 1:

                print(
                    f"[{agent_name}] Retrying in 3 seconds..."
                )

                time.sleep(3)

            else:

                print(
                    f"[{agent_name}] Failed after 3 attempts."
                )

                return {
                    "agent": agent_name,
                    "answer": "Unable to generate an answer."
                }



# GET ALL ANSWERS


def get_all_answers(question):

    print("\n")
    print("=" * 60)
    print("TRIMIND AI ARENA")
    print("=" * 60)

    print("\nQuestion:")
    print(question)

    print("\nSending question to all agents simultaneously...\n")

    agents = [
        (
            "Expert Agent",
            EXPERT_PROMPT
        ),
        (
            "Critical Thinker",
            CRITIC_PROMPT
        ),
        (
            "Practical Solver",
            PRACTICAL_PROMPT
        )
    ]

    answers = {}

    
    # PARALLEL EXECUTION
    

    with ThreadPoolExecutor(max_workers=3) as executor:

        futures = {
            executor.submit(
                ask_agent,
                agent_name,
                question,
                instruction
            ): agent_name

            for agent_name, instruction in agents
        }

        for future in as_completed(futures):

            result = future.result()

            agent_name = result["agent"]
            answer = result["answer"]

            answers[agent_name] = answer

    
    # DISPLAY RESULTS

    print("\n")
    print("=" * 60)
    print("INITIAL AGENT ANSWERS")
    print("=" * 60)

    print("\n EXPERT AGENT")
    print("-" * 40)
    print(answers["Expert Agent"])

    print("\n CRITICAL THINKER")
    print("-" * 40)
    print(answers["Critical Thinker"])

    print("\n PRACTICAL SOLVER")
    print("-" * 40)
    print(answers["Practical Solver"])

    return answers