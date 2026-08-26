from pydantic import BaseModel, Field


class IssueList(BaseModel):
    issues: list[str] = Field(
        min_length=1,
        description=(
            "A list of distinct technical support issues found "
            "in the user's message."
        ),
    )