from agents import get_all_answers
from judges import discuss_answers, judge_answers, generate_final_answer

question = "Should college students learn Artificial Intelligence?"


print("\nGenerating answers from three AI agents...\n")


# GET THREE INDEPENDENT ANSWERS

answers = get_all_answers(question)


print("=" * 60)
print("EXPERT AGENT")
print("=" * 60)
print(answers["Expert"])


print("\n" + "=" * 60)
print("CRITICAL THINKER")
print("=" * 60)
print(answers["Critical Thinker"])


print("\n" + "=" * 60)
print("PRACTICAL SOLVER")
print("=" * 60)
print(answers["Practical Solver"])

# DISCUSSION

print("\n" + "=" * 60)
print("AGENT DISCUSSION")
print("=" * 60)


discussion = discuss_answers(
    question,
    answers
)


print(discussion)

# JUDGE

print("\n" + "=" * 60)
print("JUDGE RESULT")
print("=" * 60)


judge_result = judge_answers(
    question,
    answers,
    discussion
)


print(judge_result)

# FINAL ANSWER

print("\n" + "=" * 60)
print("FINAL ANSWER")
print("=" * 60)


final_answer = generate_final_answer(
    question,
    answers,
    discussion,
    judge_result
)


print(final_answer)