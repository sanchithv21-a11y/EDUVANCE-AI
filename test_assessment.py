
from agents.assessment_agent import generate_questions, evaluate_answers

topic = "Python Functions"

print("EDUVANCE AI - ASSESSMENT")
print("=" * 40)

# Generate questions only once
questions = generate_questions(topic)

print("\nASSESSMENT QUESTIONS")
print(questions)

# Collect answers
answers_list = []

print("\nPlease answer all 5 questions:")

for i in range(1, 6):
    answer = input(f"\nAnswer {i}: ")
    answers_list.append(f"Question {i}: {answer}")

answers = "\n".join(answers_list)

# Evaluate using the SAME questions
print("\nEvaluating your answers...")

evaluation = evaluate_answers(
    topic,
    questions,
    answers
)

# Display results
print("\nASSESSMENT RESULTS")
print("=" * 40)

print(f"Score: {evaluation.score}/{evaluation.total_questions}")
print(f"Passed: {evaluation.passed}")

print("\nKnowledge Gaps:")
for gap in evaluation.knowledge_gaps:
    print("-", gap)

print("\nRecommendations:")
for recommendation in evaluation.recommendations:
    print("-", recommendation)

print("\nFeedback:")
print(evaluation.feedback)
