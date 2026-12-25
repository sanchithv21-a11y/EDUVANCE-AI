
from agents.adaptive_agent import determine_next_step


decision = determine_next_step(
    topic="Python Functions",
    score=5,
    knowledge_gaps=[],

    recommendations=[
        "Practice defining functions",
        "Study parameters and return values"
    ]
)

print("\nEDUVANCE AI - ADAPTIVE LEARNING")
print("=" * 40)

print("Decision:", decision.decision)
print("Current Topic:", decision.current_topic)
print("Next Learning Topic:", decision.next_learning_topic)
print("Reason:", decision.reason)

print("\nLearning Actions:")

for action in decision.learning_actions:
    print("-", action)
