"""
Pydantic schemas for API data validation.
"""

from datetime import datetime
from typing import Optional, Any
from pydantic import BaseModel, Field, ConfigDict


# User schemas
class UserBase(BaseModel):
    """Base user schema."""
    name: str = Field(..., min_length=1, max_length=100)
    email: Optional[str] = None
    timezone: str = "UTC"


class UserCreate(UserBase):
    """Schema for creating a user."""
    pass


class UserUpdate(BaseModel):
    """Schema for updating a user."""
    name: Optional[str] = None
    email: Optional[str] = None
    timezone: Optional[str] = None


class User(UserBase):
    """Schema for a user."""
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime


# Goal schemas
class GoalBase(BaseModel):
    """Base goal schema."""
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    category: Optional[str] = None
    target_value: Optional[float] = Field(None, ge=0)
    current_value: float = 0
    unit: Optional[str] = None
    deadline: Optional[datetime] = None
    priority: str = "medium"
    tags: Optional[dict[str, Any]] = None


class GoalCreate(GoalBase):
    """Schema for creating a goal."""
    user_id: int


class GoalUpdate(BaseModel):
    """Schema for updating a goal."""
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    target_value: Optional[float] = None
    current_value: Optional[float] = None
    unit: Optional[str] = None
    deadline: Optional[datetime] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    tags: Optional[dict[str, Any]] = None


class Goal(GoalBase):
    """Schema for a goal."""
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    status: str
    progress_percentage: float
    created_at: datetime
    updated_at: datetime
    completed_at: Optional[datetime] = None


class GoalProgress(BaseModel):
    """Schema for updating goal progress."""
    current_value: Optional[float] = None
    increment: Optional[float] = None


# Habit schemas
class HabitBase(BaseModel):
    """Base habit schema."""
    name: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    frequency: str = "daily"
    target_count: int = Field(1, ge=1)
    reminder_time: Optional[str] = None
    color: Optional[str] = None
    icon: Optional[str] = None


class HabitCreate(HabitBase):
    """Schema for creating a habit."""
    user_id: int


class HabitUpdate(BaseModel):
    """Schema for updating a habit."""
    name: Optional[str] = None
    description: Optional[str] = None
    frequency: Optional[str] = None
    target_count: Optional[int] = None
    reminder_time: Optional[str] = None
    color: Optional[str] = None
    icon: Optional[str] = None
    status: Optional[str] = None


class Habit(HabitBase):
    """Schema for a habit."""
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    status: str
    current_streak: int
    longest_streak: int
    created_at: datetime
    updated_at: datetime


# Response schemas
class SuccessResponse(BaseModel):
    """Schema for a success response."""
    success: bool = True
    message: Optional[str] = None


class ErrorResponse(BaseModel):
    """Schema for an error response."""
    success: bool = False
    error: str
