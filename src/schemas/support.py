from pydantic import BaseModel, Field


class SupportResponse(BaseModel):
    issue: str = Field(
        description="Short name of the user's issue."
    )

    likely_cause: str = Field(
        description="Concise explanation of the most likely cause."
    )

    recommended_actions: list[str] = Field(
        description="Clear actionable troubleshooting steps."
    )

    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Confidence in the proposed solution."
    )

    escalation_needed: bool = Field(
        description="Whether the issue should be escalated to human support."
    )