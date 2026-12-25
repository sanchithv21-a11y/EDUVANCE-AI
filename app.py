
import streamlit as st

st.set_page_config(
    page_title="EDUVANCE AI",
    page_icon="🎓",
    layout="wide"
)

# ==================================================
# NAVIGATION CALLBACK
# ==================================================

def open_recommended_lesson():

    topic = st.session_state["recommended_topic_to_open"]

    st.session_state["workspace_topic"] = topic
    st.session_state["navigation"] = "Learning Workspace"


# ==================================================
# HEADER
# ==================================================

st.title("🎓 EDUVANCE AI")
st.subheader("Autonomous Learning & Research Agent")
st.write("Learn smarter. Think deeper. Grow independently.")

st.divider()


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a section",
    [
        "Dashboard",
        "Learning Planner",
        "Learning Workspace",
        "Assessment",
        "Progress Tracker"
    ],
    key="navigation"
)


# ==================================================
# DASHBOARD
# ==================================================

if page == "Dashboard":

    from memory.progress_tracker import load_progress

    st.header("Welcome to EDUVANCE AI")

    st.write(
        "Your intelligent learning companion "
        "for personalized education."
    )

    progress = load_progress()

    objectives = progress.get("objectives", [])
    completed_topics = progress.get("completed_topics", [])
    assessment_scores = progress.get("assessment_scores", [])

    total_objectives = len(set(objectives))
    total_completed = len(completed_topics)
    total_assessments = len(assessment_scores)

    average_score = (
        sum(item["score"] for item in assessment_scores)
        / total_assessments
        if total_assessments else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Learning Objectives", total_objectives)
    col2.metric("Completed Topics", total_completed)
    col3.metric("Assessments", total_assessments)
    col4.metric("Average Score", f"{average_score:.2f}/5")

    st.divider()

    st.subheader("🚀 Continue Your Learning")

    if objectives:
        st.info(f"Latest Objective: {objectives[-1]}")
    else:
        st.info("Create your first learning objective!")

    st.subheader("📈 Recent Assessment Activity")

    if assessment_scores:

        for assessment in assessment_scores[-3:]:
            st.write(
                f"**{assessment['topic']}** — "
                f"{assessment['score']}/5"
            )

    else:
        st.info("No assessment activity yet.")


# ==================================================
# LEARNING PLANNER
# ==================================================

elif page == "Learning Planner":

    from agents.planner import create_learning_plan
    from memory.progress_tracker import add_objective

    st.header("🎯 Learning Planner")

    objective = st.text_input(
        "What would you like to learn?"
    )

    if st.button("Generate Learning Plan"):

        if objective.strip():

            try:

                with st.spinner("Creating your learning plan..."):

                    plan = create_learning_plan(objective)

                add_objective(objective)

                st.success("Learning plan generated successfully!")

                st.subheader("Your Learning Objective")
                st.write(plan.objective)

                st.subheader("Topics")

                for index, topic in enumerate(plan.topics, start=1):
                    st.write(f"{index}. {topic}")

                st.subheader("Estimated Duration")
                st.write(plan.estimated_duration)

                st.subheader("Expected Learning Outcome")
                st.write(plan.learning_outcome)

            except Exception as error:

                st.error(f"Unable to generate learning plan: {error}")

        else:

            st.warning("Please enter a learning objective.")


# ==================================================
# LEARNING WORKSPACE
# ==================================================

elif page == "Learning Workspace":

    from tools.resource_researcher import find_resources
    from agents.content_generator import generate_learning_content

    st.header("📚 Learning Workspace")

    topic = st.text_input(
        "Enter a topic to explore",
        key="workspace_topic"
    )

    if st.button("Start Learning"):

        if topic.strip():

            try:

                with st.spinner("Researching learning resources..."):

                    resources = find_resources(topic)

                with st.spinner("Generating your lesson..."):

                    content = generate_learning_content(topic)

                st.success("Your learning workspace is ready!")

                st.subheader("📚 Learning Resources")
                st.markdown(resources)

                st.divider()

                st.subheader("🎓 Learning Lesson")
                st.markdown(content)

            except Exception as error:

                st.error(f"Unable to create learning workspace: {error}")

        else:

            st.warning("Please enter a topic.")


# ==================================================
# ASSESSMENT
# ==================================================

elif page == "Assessment":

    from agents.assessment_agent import (
        generate_questions,
        evaluate_answers
    )

    from agents.adaptive_agent import determine_next_step

    from memory.progress_tracker import (
        record_assessment,
        add_weak_topic,
        complete_topic
    )

    st.header("📝 Assessment Center")

    st.write("Test your understanding of each learning topic.")

    topic = st.text_input(
        "Enter the topic for assessment"
    )

    # ----------------------------------------------
    # GENERATE QUESTIONS
    # ----------------------------------------------

    if st.button("Generate Questions"):

        if topic.strip():

            try:

                with st.spinner("Generating your assessment..."):

                    questions = generate_questions(topic)

                st.session_state["assessment_topic"] = topic
                st.session_state["assessment_questions"] = questions

                # Clear previous answers and results
                for i in range(1, 6):
                    st.session_state.pop(f"answer_{i}", None)

                st.session_state.pop("assessment_result", None)
                st.session_state.pop("adaptive_decision", None)
                st.session_state.pop("assessment_saved", None)

                st.success("Assessment generated successfully!")

            except Exception as error:

                st.error(f"Unable to generate assessment: {error}")

        else:

            st.warning("Please enter a topic.")

    # ----------------------------------------------
    # DISPLAY QUESTIONS AND COLLECT ANSWERS
    # ----------------------------------------------

    if "assessment_questions" in st.session_state:

        st.divider()

        st.subheader("📚 Your Questions")

        st.markdown(
            st.session_state["assessment_questions"]
        )

        with st.form("assessment_form"):

            st.subheader("✍️ Submit Your Answers")

            answers = []

            for i in range(1, 6):

                answer = st.text_area(
                    f"Answer {i}",
                    key=f"answer_{i}"
                )

                answers.append(
                    f"Question {i}: {answer}"
                )

            submitted = st.form_submit_button(
                "Submit Assessment"
            )

            if submitted:

                if not all(
                    answer.split(": ", 1)[1].strip()
                    for answer in answers
                ):

                    st.warning("Please answer all five questions.")

                else:

                    try:

                        with st.spinner("Evaluating your answers..."):

                            evaluation = evaluate_answers(
                                st.session_state["assessment_topic"],
                                st.session_state["assessment_questions"],
                                "\n".join(answers)
                            )

                        st.session_state["assessment_result"] = evaluation

                        # Save assessment only once
                        record_assessment(
                            st.session_state["assessment_topic"],
                            evaluation.score
                        )

                        st.session_state["assessment_saved"] = True

                        # Update learning progress
                        if evaluation.passed:

                            complete_topic(
                                st.session_state["assessment_topic"]
                            )

                        else:

                            add_weak_topic(
                                st.session_state["assessment_topic"]
                            )

                        # ----------------------------------
                        # ADAPTIVE LEARNING DECISION
                        # ----------------------------------

                        with st.spinner(
                            "Analyzing your learning progress..."
                        ):

                            adaptive_decision = determine_next_step(
                                topic=st.session_state["assessment_topic"],
                                score=evaluation.score,
                                knowledge_gaps=evaluation.knowledge_gaps,
                                recommendations=evaluation.recommendations
                            )

                        st.session_state["adaptive_decision"] = adaptive_decision

                        st.success("Assessment evaluated successfully!")

                    except Exception as error:

                        st.error(f"Unable to process assessment: {error}")

    # ----------------------------------------------
    # DISPLAY ASSESSMENT RESULTS
    # ----------------------------------------------

    if "assessment_result" in st.session_state:

        evaluation = st.session_state["assessment_result"]

        st.divider()

        st.subheader("📊 Assessment Results")

        st.metric(
            "Your Score",
            f"{evaluation.score}/{evaluation.total_questions}"
        )

        if evaluation.passed:
            st.success("🎉 You passed this assessment!")
        else:
            st.warning("This topic needs further revision.")

        st.subheader("✅ Correct Answers")

        if evaluation.correct_answers:
            for answer in evaluation.correct_answers:
                st.write("- ", answer)
        else:
            st.write("No correct answers recorded.")

        st.subheader("❌ Incorrect Answers")

        if evaluation.incorrect_answers:
            for answer in evaluation.incorrect_answers:
                st.write("- ", answer)
        else:
            st.write("No incorrect answers recorded.")

        st.subheader("🧠 Knowledge Gaps")

        if evaluation.knowledge_gaps:
            for gap in evaluation.knowledge_gaps:
                st.write("- ", gap)
        else:
            st.write("No major knowledge gaps identified.")

        st.subheader("💡 Recommendations")

        if evaluation.recommendations:
            for recommendation in evaluation.recommendations:
                st.write("- ", recommendation)
        else:
            st.write("No additional recommendations.")

        st.subheader("🤖 AI Feedback")

        st.write(evaluation.feedback)

        # ----------------------------------------------
        # ADAPTIVE LEARNING RECOMMENDATION
        # ----------------------------------------------

        if "adaptive_decision" in st.session_state:

            decision = st.session_state["adaptive_decision"]

            st.divider()

            st.subheader("🧠 Adaptive Learning Recommendation")

            if decision.decision == "REVISE":
                st.warning("Revision recommended.")
            else:
                st.success("You are ready to proceed!")

            st.write("**Current Topic:**", decision.current_topic)

            st.write(
                "**Recommended Next Topic:**",
                decision.next_learning_topic
            )

            st.write("**Reason:**", decision.reason)

            st.subheader("📌 Recommended Learning Actions")

            for action in decision.learning_actions:
                st.write("- ", action)

            # ------------------------------------------
            # START RECOMMENDED LESSON
            # ------------------------------------------

            st.session_state["recommended_topic_to_open"] = (
                decision.next_learning_topic
            )

            st.divider()

            st.subheader("🚀 Continue Your Learning")

            st.button(
                "Start Recommended Lesson",
                on_click=open_recommended_lesson
            )


# ==================================================
# PROGRESS TRACKER
# ==================================================

elif page == "Progress Tracker":

    from memory.progress_tracker import load_progress

    st.header("📊 Your Learning Progress")

    progress = load_progress()

    objectives = progress.get("objectives", [])
    completed_topics = progress.get("completed_topics", [])
    assessment_scores = progress.get("assessment_scores", [])
    weak_topics = progress.get("weak_topics", [])

    total_objectives = len(set(objectives))
    total_completed = len(completed_topics)
    total_assessments = len(assessment_scores)

    average_score = (
        sum(item["score"] for item in assessment_scores)
        / total_assessments
        if total_assessments else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Learning Objectives", total_objectives)
    col2.metric("Completed Topics", total_completed)
    col3.metric("Assessments", total_assessments)
    col4.metric("Average Score", f"{average_score:.2f}/5")

    st.divider()

    st.subheader("🎯 Learning Objectives")

    if objectives:

        for objective in dict.fromkeys(objectives):
            st.write("•", objective)

    else:

        st.info("No learning objectives recorded yet.")

    st.divider()

    st.subheader("✅ Completed Topics")

    if completed_topics:

        for topic in completed_topics:
            st.write("•", topic)

    else:

        st.info("No completed topics yet.")

    st.divider()

    st.subheader("📝 Assessment History")

    if assessment_scores:

        for index, assessment in enumerate(
            assessment_scores, start=1
        ):

            st.write(
                f"{index}. **{assessment['topic']}** "
                f"— {assessment['score']}/5"
            )

    else:

        st.info("No assessments recorded yet.")

    st.divider()

    st.subheader("🧠 Topics Requiring Revision")

    if weak_topics:

        for topic in weak_topics:
            st.warning(topic)

    else:

        st.success("No topics currently marked for revision.")
