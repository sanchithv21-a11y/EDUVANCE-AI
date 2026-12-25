from agents.planner import create_learning_plan

plan = create_learning_plan(
    "I want to learn Python programming from scratch"
)

print("\nEDUVANCE AI - LEARNING PLAN")
print("=" * 35)

print("Objective:", plan.objective)

print("\nTopics:")
for index, topic in enumerate(plan.topics, start=1):
    print(f"{index}. {topic}")

print("\nDuration:", plan.estimated_duration)
print("Outcome:", plan.learning_outcome)