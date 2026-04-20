from fastapi import APIRouter
from pydantic import BaseModel

from services.agent_tools import run_forecast_explanation_tool, run_trend_question_tool


# NOTES:
# APIRouter groups related endpoints together.
# This file handles AI-agent-related routes, such as asking questions
# about forecast results or getting plain-English explanations.
router = APIRouter(prefix="/agent", tags=["Agent"])


class ForecastSummary(BaseModel):
    """
    NOTES:
    This class defines the structure of the forecast summary data
    that the frontend or another route will send to the agent.

    BaseModel comes from Pydantic and is used for validation.
    That means FastAPI checks whether the incoming data matches
    this format before the route uses it.
    """
    trend: str
    slope: float
    intercept: float
    uncertainty_std: float
    rows_used: int


class AgentExplanationRequest(BaseModel):
    """
    NOTES:
    This class defines the expected request body for asking the agent
    to explain a forecast result.

    It includes:
    - a question from the user
    - the forecast summary data the agent should use
    """
    question: str
    summary: ForecastSummary


@router.get("/")
def agent_home():
    """
    NOTES:
    This is a simple test route to confirm the agent routes are working.
    Visiting /agent/ will return a small status message.
    """
    return {
        "message": "Agent routes are running."
    }


@router.post("/explain")
def explain_forecast(request: AgentExplanationRequest):
    """
    NOTES:
    This route gives a plain-English explanation of the forecast.

    The user sends:
    - a question
    - summary values from the forecast

    This route passes that information into an agent tool function,
    which returns an explanation based on the forecast data.
    """
    try:
        response = run_forecast_explanation_tool(
            question=request.question,
            summary=request.summary.dict()
        )

        return {
            "question": request.question,
            "response": response
        }

    except Exception as e:
        return {
            "error": str(e)
        }


@router.post("/trend")
def ask_trend_question(request: AgentExplanationRequest):
    """
    NOTES:
    This route is focused specifically on trend-related questions.

    Example questions:
    - Is the data going up or down?
    - Is the trend strong?
    - What does the slope mean?

    It uses a separate tool function so the project stays organized.
    """
    try:
        response = run_trend_question_tool(
            question=request.question,
            summary=request.summary.dict()
        )

        return {
            "question": request.question,
            "response": response
        }

    except Exception as e:
        return {
            "error": str(e)
        }