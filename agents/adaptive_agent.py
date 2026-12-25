
from pydantic import BaseModel
from typing import List, Literal

from config import client, MODEL


class AdaptiveDecision(BaseModel):

    decision: Literal["REVISE", "PROCEED"]

    current_topic: str

    next_learning_topic: str

    reason: str

    learning_actions: List[str]


def determine_next_step(
    topic: str,
    score: int,
    knowledge_gaps: List[str],
    recommendations: List[str]
) -> AdaptiveDecision:

    prompt = f"""
    You are EDUVANCE AI's Adaptive Learning Agent.

    Your responsibility is to make learning decisions
    based on student assessment performance.

    Current Topic: {topic}

    Assessment Score: {score}/5

    Knowledge Gaps:
    {knowledge_gaps}

    Recommendations:
    {recommendations}

    DECISION RULES:

    1. If the score is below 3:
       - Choose REVISE.
       - Recommend a focused revision topic.
       - Address the identified knowledge gaps.

    2. If the score is 3 or above:
       - Choose PROCEED.
       - Recommend the next logically appropriate topic.
       - Consider the student's current learning objective.

    Return a valid JSON object containing:

    - decision
    - current_topic
    - next_learning_topic
    - reason
    - learning_actions

    Return only the JSON object.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        response_format={"type": "json_object"}
    )

    return AdaptiveDecision.model_validate_json(
        response.choices[0].message.content
    )
