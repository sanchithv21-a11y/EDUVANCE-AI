
import json
import os


PROGRESS_FILE = "memory/progress.json"


def load_progress():

    default_progress = {
        "objectives": [],
        "completed_topics": [],
        "assessment_scores": [],
        "weak_topics": []
    }

    if not os.path.exists(PROGRESS_FILE):
        return default_progress

    try:
        with open(PROGRESS_FILE, "r") as file:
            progress = json.load(file)

        # Ensure all required fields exist
        for key, value in default_progress.items():
            progress.setdefault(key, value)

        return progress

    except (json.JSONDecodeError, OSError):
        return default_progress


def save_progress(progress):

    os.makedirs(
        os.path.dirname(PROGRESS_FILE),
        exist_ok=True
    )

    with open(PROGRESS_FILE, "w") as file:
        json.dump(progress, file, indent=4)


def add_objective(objective):

    progress = load_progress()

    objective = objective.strip()

    if objective and objective not in progress["objectives"]:
        progress["objectives"].append(objective)

    save_progress(progress)


def complete_topic(topic):

    progress = load_progress()

    if topic not in progress["completed_topics"]:
        progress["completed_topics"].append(topic)

    # Remove completed topics from weak topics
    if topic in progress["weak_topics"]:
        progress["weak_topics"].remove(topic)

    save_progress(progress)


def record_assessment(topic, score):

    if not isinstance(score, int) or isinstance(score, bool):
        raise ValueError("Assessment score must be an integer.")

    if score < 0 or score > 5:
        raise ValueError("Assessment score must be between 0 and 5.")

    progress = load_progress()

    progress["assessment_scores"].append({
        "topic": topic,
        "score": score
    })

    save_progress(progress)


def add_weak_topic(topic):
    progress = load_progress()

    if topic not in progress["weak_topics"]:
        progress["weak_topics"].append(topic)

    if topic in progress["completed_topics"]:
        progress["completed_topics"].remove(topic)

    save_progress(progress)
