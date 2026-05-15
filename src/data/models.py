"""
Data models for Life Harness System.
Defines SQLAlchemy ORM models for all entities.
"""

from datetime import datetime
from typing import Optional
from sqlalchemy import (
    String, Integer, Float, Boolean, DateTime, Text, ForeignKey, JSON
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    """Base class for all models."""
    pass


class User(Base):
    """User model representing a person using the system."""
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[Optional[str]] = mapped_column(String(255), unique=True)
    timezone: Mapped[str] = mapped_column(String(50), default="UTC")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Relationships
    goals: Mapped[list["Goal"]] = relationship(
        "Goal", back_populates="user", cascade="all, delete-orphan"
    )
    habits: Mapped[list["Habit"]] = relationship(
        "Habit", back_populates="user", cascade="all, delete-orphan"
    )
    health_records: Mapped[list["HealthRecord"]] = relationship(
        "HealthRecord", back_populates="user", cascade="all, delete-orphan"
    )
    finance_records: Mapped[list["FinanceRecord"]] = relationship(
        "FinanceRecord", back_populates="user", cascade="all, delete-orphan"
    )
    time_entries: Mapped[list["TimeEntry"]] = relationship(
        "TimeEntry", back_populates="user", cascade="all, delete-orphan"
    )
    journal_entries: Mapped[list["JournalEntry"]] = relationship(
        "JournalEntry", back_populates="user", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<User(id={self.id}, name='{self.name}')>"


class Goal(Base):
    """Goal model for tracking user objectives."""
    __tablename__ = "goals"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)
    category: Mapped[Optional[str]] = mapped_column(String(50))
    target_value: Mapped[Optional[float]] = mapped_column(Float)
    current_value: Mapped[float] = mapped_column(Float, default=0.0)
    unit: Mapped[Optional[str]] = mapped_column(String(50))  # e.g., "kg", "hours", "books"
    deadline: Mapped[Optional[datetime]] = mapped_column(DateTime)
    status: Mapped[str] = mapped_column(
        String(20), default="active"
    )  # active, completed, cancelled
    priority: Mapped[str] = mapped_column(String(10), default="medium")  # low, medium, high
    tags: Mapped[Optional[dict]] = mapped_column(JSON)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime)

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="goals")
    milestones: Mapped[list["Milestone"]] = relationship(
        "Milestone", back_populates="goal", cascade="all, delete-orphan"
    )

    @property
    def progress_percentage(self) -> float:
        """Calculate progress as percentage."""
        if self.target_value and self.target_value > 0:
            return min(100, (self.current_value / self.target_value) * 100)
        return 0.0

    def __repr__(self) -> str:
        return f"<Goal(id={self.id}, title='{self.title}', status='{self.status}')>"


class Milestone(Base):
    """Milestone model for tracking goal progress."""
    __tablename__ = "milestones"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    goal_id: Mapped[int] = mapped_column(ForeignKey("goals.id"), nullable=False)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)
    target_value: Mapped[Optional[float]] = mapped_column(Float)
    order: Mapped[int] = mapped_column(Integer, default=0)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    goal: Mapped["Goal"] = relationship("Goal", back_populates="milestones")

    def __repr__(self) -> str:
        return f"<Milestone(id={self.id}, title='{self.title}', completed={self.completed})>"


class Habit(Base):
    """Habit model for tracking recurring behaviors."""
    __tablename__ = "habits"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)
    frequency: Mapped[str] = mapped_column(
        String(20), default="daily"
    )  # daily, weekly, monthly
    target_count: Mapped[int] = mapped_column(Integer, default=1)  # times per frequency
    reminder_time: Mapped[Optional[str]] = mapped_column(String(10))  # HH:MM format
    color: Mapped[Optional[str]] = mapped_column(String(7))  # Hex color code
    icon: Mapped[Optional[str]] = mapped_column(String(50))  # Icon name/emoji
    status: Mapped[str] = mapped_column(String(20), default="active")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="habits")
    habit_logs: Mapped[list["HabitLog"]] = relationship(
        "HabitLog", back_populates="habit", cascade="all, delete-orphan"
    )

    @property
    def current_streak(self) -> int:
        """Calculate current streak based on habit logs."""
        # This would be calculated with proper logic
        return 0

    @property
    def longest_streak(self) -> int:
        """Calculate longest streak ever."""
        # This would be calculated with proper logic
        return 0

    def __repr__(self) -> str:
        return f"<Habit(id={self.id}, name='{self.name}', frequency='{self.frequency}')>"


class HabitLog(Base):
    """Habit log model for tracking habit completions."""
    __tablename__ = "habit_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    habit_id: Mapped[int] = mapped_column(ForeignKey("habits.id"), nullable=False)
    completed_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    note: Mapped[Optional[str]] = mapped_column(Text)
    quality: Mapped[Optional[int]] = mapped_column(Integer)  # 1-5 rating

    # Relationships
    habit: Mapped["Habit"] = relationship("Habit", back_populates="habit_logs")

    def __repr__(self) -> str:
        return f"<HabitLog(id={self.id}, habit_id={self.habit_id}, completed_at='{self.completed_at}')>"


class HealthRecord(Base):
    """Health record model for tracking health metrics."""
    __tablename__ = "health_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    record_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Physical metrics
    weight: Mapped[Optional[float]] = mapped_column(Float)  # kg
    height: Mapped[Optional[float]] = mapped_column(Float)  # cm
    body_fat_percentage: Mapped[Optional[float]] = mapped_column(Float)
    muscle_mass: Mapped[Optional[float]] = mapped_column(Float)  # kg

    # Vital signs
    heart_rate: Mapped[Optional[int]] = mapped_column(Integer)  # bpm
    blood_pressure_systolic: Mapped[Optional[int]] = mapped_column(Integer)
    blood_pressure_diastolic: Mapped[Optional[int]] = mapped_column(Integer)
    resting_heart_rate: Mapped[Optional[int]] = mapped_column(Integer)

    # Sleep
    sleep_hours: Mapped[Optional[float]] = mapped_column(Float)
    sleep_quality: Mapped[Optional[int]] = mapped_column(Integer)  # 1-10
    sleep_deep_hours: Mapped[Optional[float]] = mapped_column(Float)

    # Exercise
    exercise_minutes: Mapped[Optional[int]] = mapped_column(Integer)
    steps: Mapped[Optional[int]] = mapped_column(Integer)
    calories_burned: Mapped[Optional[int]] = mapped_column(Integer)

    # Nutrition
    calories_consumed: Mapped[Optional[int]] = mapped_column(Integer)
    water_ml: Mapped[Optional[int]] = mapped_column(Integer)

    # Mental wellness
    mood: Mapped[Optional[int]] = mapped_column(Integer)  # 1-10
    energy_level: Mapped[Optional[int]] = mapped_column(Integer)  # 1-10
    stress_level: Mapped[Optional[int]] = mapped_column(Integer)  # 1-10

    notes: Mapped[Optional[str]] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="health_records")

    def __repr__(self) -> str:
        return f"<HealthRecord(id={self.id}, record_date='{self.record_date}')>"


class FinanceRecord(Base):
    """Finance record model for tracking financial transactions."""
    __tablename__ = "finance_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    transaction_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    record_type: Mapped[str] = mapped_column(
        String(20), nullable=False
    )  # income, expense, transfer
    category: Mapped[str] = mapped_column(String(50))  # food, rent, salary, etc.
    subcategory: Mapped[Optional[str]] = mapped_column(String(50))
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    currency: Mapped[str] = mapped_column(String(3), default="USD")
    description: Mapped[Optional[str]] = mapped_column(Text)
    account: Mapped[Optional[str]] = mapped_column(String(50))
    is_recurring: Mapped[bool] = mapped_column(Boolean, default=False)
    is_paid: Mapped[bool] = mapped_column(Boolean, default=True)
    tags: Mapped[Optional[dict]] = mapped_column(JSON)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="finance_records")

    def __repr__(self) -> str:
        return (
            f"<FinanceRecord(id={self.id}, type='{self.record_type}', "
            f"amount={self.amount}, category='{self.category}')>"
        )


class TimeEntry(Base):
    """Time entry model for time tracking."""
    __tablename__ = "time_entries"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    start_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    end_time: Mapped[Optional[datetime]] = mapped_column(DateTime)
    duration_minutes: Mapped[Optional[int]] = mapped_column(Integer)
    project: Mapped[Optional[str]] = mapped_column(String(100))
    task: Mapped[Optional[str]] = mapped_column(String(200))
    category: Mapped[Optional[str]] = mapped_column(String(50))
    description: Mapped[Optional[str]] = mapped_column(Text)
    tags: Mapped[Optional[dict]] = mapped_column(JSON)
    is_billable: Mapped[bool] = mapped_column(Boolean, default=False)
    hourly_rate: Mapped[Optional[float]] = mapped_column(Float)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="time_entries")

    @property
    def duration(self) -> Optional[int]:
        """Calculate duration in minutes."""
        if self.start_time and self.end_time:
            delta = self.end_time - self.start_time
            return int(delta.total_seconds() / 60)
        return self.duration_minutes

    def __repr__(self) -> str:
        return (
            f"<TimeEntry(id={self.id}, start_time='{self.start_time}', "
            f"task='{self.task}')>"
        )


class JournalEntry(Base):
    """Journal entry model for personal reflections."""
    __tablename__ = "journal_entries"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    entry_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    title: Mapped[Optional[str]] = mapped_column(String(200))
    content: Mapped[str] = mapped_column(Text, nullable=False)
    mood: Mapped[Optional[int]] = mapped_column(Integer)  # 1-10
    tags: Mapped[Optional[dict]] = mapped_column(JSON)
    is_private: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="journal_entries")

    def __repr__(self) -> str:
        return f"<JournalEntry(id={self.id}, entry_date='{self.entry_date}', title='{self.title}')>"


class AgentMemory(Base):
    """Agent memory model for storing AI agent interactions."""
    __tablename__ = "agent_memory"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    agent_name: Mapped[str] = mapped_column(String(50), nullable=False)
    interaction_type: Mapped[str] = mapped_column(String(50))  # query, response, action
    content: Mapped[str] = mapped_column(Text, nullable=False)
    context: Mapped[Optional[dict]] = mapped_column(JSON)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    def __repr__(self) -> str:
        return f"<AgentMemory(id={self.id}, agent='{self.agent_name}', type='{self.interaction_type}')>"
