
from agents.planner import create_learning_plan
from tools.resource_researcher import find_resources
from agents.content_generator import generate_learning_content
from agents.assessment_agent import generate_questions, evaluate_answers

from memory.progress_tracker import (
    add_objective,
    complete_topic,
    record_assessment,
    add_weak_topic
)


def run_learning_session(objective: str, max_topics=1):

    print("\nEDUVANCE AI - AUTONOMOUS LEARNING SESSION")
    print("=" * 50)

    try:
        # STEP 1: Generate learning plan
        print("\n[1] Creating learning plan...")

        plan = create_learning_plan(objective)
        add_objective(objective)

        print("\nLearning Plan Created!")
        print("Objective:", plan.objective)
        print("Estimated Duration:", plan.estimated_duration)

        # STEP 2: Process topics
        for index, topic in enumerate(plan.topics[:max_topics], start=1):

            print(f"\n{'=' * 50}")
            print(f"TOPIC {index}: {topic}")
            print("=" * 50)

            # STEP 3: Research resources
            print("\n[2] Researching learning resources...")
            resources = find_resources(topic)
            print(resources)

            # STEP 4: Generate lesson
            print("\n[3] Generating learning content...")
            content = generate_learning_content(topic)
            print(content)

            # STEP 5: Generate assessment
            print("\n[4] Generating assessment...")
            questions = generate_questions(topic)
            print(questions)

            answers_list = []

            print("\nPlease answer all 5 questions:")

            for question_number in range(1, 6):
                answer = input(f"\nAnswer {question_number}: ")
                answers_list.append(
                    f"Question {question_number}: {answer}"
                )

            answers = "\n".join(answers_list)

            # STEP 6: Evaluate answers
            print("\n[5] Evaluating your answers...")

            evaluation = evaluate_answers(
                topic,
                questions,
                answers
            )

            print("\nASSESSMENT RESULTS")
            print("=" * 40)

            print(
                f"Score: {evaluation.score}/"
                f"{evaluation.total_questions}"
            )

            print("Passed:", evaluation.passed)

            record_assessment(topic, evaluation.score)

            print("\nKnowledge Gaps:")
            for gap in evaluation.knowledge_gaps:
                print("-", gap)

            print("\nRecommendations:")
            for recommendation in evaluation.recommendations:
                print("-", recommendation)

            print("\nFeedback:")
            print(evaluation.feedback)

            # STEP 7: Make a learning decision
            if evaluation.passed:

                complete_topic(topic)
                print("\nDecision: Topic completed!")
                print("Progress saved successfully.")

            else:

                add_weak_topic(topic)
                print("\nDecision: Topic needs revision.")
                print("Revision recommendations saved.")

        print("\nEDUVANCE AI SESSION COMPLETED!")

    except KeyboardInterrupt:
        print("\n\nLearning session interrupted by user.")

    except Exception as error:
        print("\nAn error occurred during the learning session:")
        print(error)
