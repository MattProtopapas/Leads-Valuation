"""Pydantic models for lead data validation."""

from pydantic import BaseModel, Field, EmailStr, field_validator
from datetime import datetime
from typing import Optional


class Lead(BaseModel):
    """Validation model for lead data."""

    lead_id: int = Field(..., description="Unique lead identifier")
    first_name: str = Field(..., min_length=1, description="Lead first name")
    last_name: str = Field(..., min_length=1, description="Lead last name")
    email: EmailStr = Field(..., description="Lead email address")
    company: str = Field(..., min_length=1, description="Company name")
    industry: str = Field(..., min_length=1, description="Industry sector")
    phone: str = Field(..., min_length=10, description="Contact phone number")
    city: str = Field(..., min_length=1, description="City")
    state: str = Field(..., min_length=2, max_length=2, description="State code (2 letters)")
    country: str = Field(..., min_length=1, description="Country name")
    annual_revenue: float = Field(..., gt=0, description="Company annual revenue in USD")
    employee_count: int = Field(..., gt=0, description="Number of employees")
    lead_source: str = Field(..., description="Source where lead came from")
    created_date: datetime = Field(..., description="Date lead was created")

    @field_validator('state')
    @classmethod
    def validate_state_code(cls, v):
        """Ensure state code is uppercase."""
        return v.upper()

    @field_validator('lead_source')
    @classmethod
    def validate_lead_source(cls, v):
        """Ensure lead source is not empty."""
        return v.strip()

    class Config:
        """Pydantic config."""
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class LeadBatch(BaseModel):
    """Validation model for a batch of leads."""

    leads: list[Lead]
    batch_count: int = Field(..., gt=0, description="Total number of leads in batch")
    validation_timestamp: datetime = Field(default_factory=datetime.now)

    @field_validator('batch_count')
    @classmethod
    def validate_batch_count(cls, v, info):
        """Ensure batch count matches number of leads."""
        if 'leads' in info.data:
            if v != len(info.data['leads']):
                raise ValueError(
                    f'batch_count ({v}) does not match number of leads ({len(info.data["leads"])})'
                )
        return v
