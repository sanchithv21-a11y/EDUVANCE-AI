
from memory.progress_tracker import (
    load_progress,
    add_objective,
    complete_topic,
    record_assessment,
    add_weak_topic
)

# Store student progress
add_objective("Learn Python programming")
complete_topic("Python Functions")
record_assessment("Python Functions", 4)
add_weak_topic("Python Recursion")

# Display saved progress
progress = load_progress()

print("\nEDUVANCE AI - STUDENT PROGRESS")
print("=" * 40)

print(progress)
