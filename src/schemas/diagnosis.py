from pydantic import BaseModel, Field


class DiagnosisResult(BaseModel):
    diagnosis: str = Field(
        description="A concise diagnosis of the user's technical issue."
    )

    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Confidence in the diagnosis between 0 and 1."
    )