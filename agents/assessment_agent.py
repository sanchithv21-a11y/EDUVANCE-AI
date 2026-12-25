
from config import client, MODEL
from pydantic import BaseModel
from typing import List


class AssessmentResult(BaseModel):
    score: int
    total_questions: int
    passed: bool
    correct_answers: List[str]
    incorrect_answers: List[str]
    knowledge_gaps: List[str]
    recommendations: List[str]
    feedback: str


def generate_questions(topic: str):

    prompt = f"""
    You are the Assessment Agent of EDUVANCE AI.

    Generate 5 beginner-friendly questions about:
    {topic}

    Requirements:
    - Include conceptual and practical questions.
    - Use clear language.
    - Number the questions.
    - Do not provide the answers.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content


def evaluate_answers(topic: str, questions: str, answers: str):

    prompt = f"""
    You are EDUVANCE AI's Assessment Evaluator.

    Topic: {topic}

    Questions:
    {questions}

    Student Answers:
    {answers}

    Evaluate all 5 answers carefully.

    Return the evaluation in valid JSON format.

    The JSON must contain:
    - score (integer out of 5)
    - total_questions (integer, 5)
    - passed (boolean, true if score is 3 or higher)
    - correct_answers (list of strings)
    - incorrect_answers (list of strings)
    - knowledge_gaps (list of strings)
    - recommendations (list of strings)
    - feedback (string)

    Award marks fairly based on the correctness of each answer.
    Do not mark unanswered questions as correct.
    Return only the JSON object.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        response_format={"type": "json_object"}
    )

    return AssessmentResult.model_validate_json(
        response.choices[0].message.content
    )
