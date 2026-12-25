
from pydantic import BaseModel
from typing import List
from config import client, MODEL


class LearningPlan(BaseModel):
    objective: str
    topics: List[str]
    estimated_duration: str
    learning_outcome: str


def create_learning_plan(objective: str) -> LearningPlan:

    prompt = f"""
    You are the Learning Planner of EDUVANCE AI.

    Create a structured learning plan for:
    {objective}
    
    Return the result in valid JSON format.

    The JSON must contain these fields:
    - objective
    - topics (list of strings)
    - estimated_duration
    - learning_outcome

    Requirements:
    - Divide the objective into logically ordered topics.
    - Start with prerequisites where necessary.
    - Keep the plan appropriate for a beginner.
    - Provide a realistic estimated duration.
    - State the expected learning outcome.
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

    return LearningPlan.model_validate_json(
        response.choices[0].message.content
    )
