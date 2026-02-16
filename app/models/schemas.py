from pydantic import BaseModel, Field
from typing import Optional, Union


class ResumeComparisonRequest(BaseModel):
    job_description: str = Field(..., description="Job description text")

class MatchDetail(BaseModel):
    resume_element: str
    job_description_element: str

class RecommendationResponse(BaseModel):
    # Union[str, list[str]] handles cases where Gemini sends a paragraph 
    # instead of a list for recommendations (as seen in your error)
    recommendations: Union[list[str], str] = Field(..., description="List of recommendations")
    summary: str = Field(..., description="Summary of the comparison")
    
    # Union[str, MatchDetail] allows for BOTH simple strings 
    # and the complex objects Gemini is currently sending
    key_matches: list[Union[str, MatchDetail]] = Field(..., description="Key matches")
    missing_elements: list[Union[str, MatchDetail]] = Field(..., description="Missing elements")


class HealthResponse(BaseModel):
    status: str
    message: str
