from typing import Literal

from pydantic import BaseModel, Field


ApprovalStatus = Literal["pending", "approved", "rejected"]


class SessionState(BaseModel):
    project_idea: str = ""
    intake_notes: list[str] = Field(default_factory=list)
    outline_markdown: str = ""
    outline_feedback: str = ""
    final_markdown: str = ""
