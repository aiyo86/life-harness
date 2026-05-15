"""
Goal agent for tracking and managing user goals.
"""

import logging
from datetime import datetime
from typing import Any, Optional
from sqlalchemy.orm import Session

from src.agents.base import BaseAgent
from src.data.config import Config
from src.data.models import Goal, Milestone


logger = logging.getLogger(__name__)


class GoalAgent(BaseAgent):
    """
    Agent for managing user goals.

    Handles CRUD operations for goals, progress tracking,
    and milestone management.
    """

    def __init__(self, config: Config, session: Optional[Session] = None):
        """
        Initialize the goal agent.

        Args:
            config: System configuration
            session: Optional database session
        """
        super().__init__(name="goal", config=config, session=session)

    def process(self, action: str, data: dict[str, Any]) -> dict[str, Any]:
        """
        Process goal-related actions.

        Args:
            action: Action to perform (create, update, delete, list, get, etc.)
            data: Data for the action

        Returns:
            dict: Result of the action
        """
        try:
            if action == "create":
                return self.create_goal(data)
            elif action == "update":
                return self.update_goal(data)
            elif action == "delete":
                return self.delete_goal(data)
            elif action == "list":
                return self.list_goals(data)
            elif action == "get":
                return self.get_goal(data)
            elif action == "add_milestone":
                return self.add_milestone(data)
            elif action == "complete_milestone":
                return self.complete_milestone(data)
            elif action == "update_progress":
                return self.update_progress(data)
            else:
                return {"success": False, "error": f"Unknown action: {action}"}

        except Exception as e:
            return self.handle_error(e)

    def create_goal(self, data: dict[str, Any]) -> dict[str, Any]:
        """
        Create a new goal.

        Args:
            data: Goal data (user_id, title, description, etc.)

        Returns:
            dict: Created goal or error
        """
        if not self.session:
            return {"success": False, "error": "No database session"}

        # Validate required fields
        required_fields = ["user_id", "title"]
        for field in required_fields:
            if field not in data:
                return {"success": False, "error": f"Missing required field: {field}"}

        # Create goal
        goal = Goal(
            user_id=data["user_id"],
            title=data["title"],
            description=data.get("description"),
            category=data.get("category"),
            target_value=data.get("target_value"),
            current_value=data.get("current_value", 0.0),
            unit=data.get("unit"),
            deadline=self._parse_datetime(data.get("deadline")),
            priority=data.get("priority", "medium"),
            tags=data.get("tags"),
        )

        self.session.add(goal)
        self.session.commit()
        self.session.refresh(goal)

        self.logger.info(f"Created goal: {goal.id} - {goal.title}")
        return {
            "success": True,
            "goal": self._goal_to_dict(goal),
        }

    def update_goal(self, data: dict[str, Any]) -> dict[str, Any]:
        """
        Update an existing goal.

        Args:
            data: Goal data (id, and fields to update)

        Returns:
            dict: Updated goal or error
        """
        if not self.session:
            return {"success": False, "error": "No database session"}

        goal_id = data.get("id")
        if not goal_id:
            return {"success": False, "error": "Goal ID required"}

        goal = self.session.get(Goal, goal_id)
        if not goal:
            return {"success": False, "error": f"Goal not found: {goal_id}"}

        # Update fields
        updatable_fields = [
            "title", "description", "category", "target_value",
            "current_value", "unit", "deadline", "status", "priority", "tags"
        ]

        for field in updatable_fields:
            if field in data:
                value = data[field]
                if field == "deadline":
                    value = self._parse_datetime(value)
                setattr(goal, field, value)

        goal.updated_at = datetime.utcnow()

        if goal.status == "completed" and not goal.completed_at:
            goal.completed_at = datetime.utcnow()

        self.session.commit()
        self.session.refresh(goal)

        self.logger.info(f"Updated goal: {goal.id} - {goal.title}")
        return {
            "success": True,
            "goal": self._goal_to_dict(goal),
        }

    def delete_goal(self, data: dict[str, Any]) -> dict[str, Any]:
        """
        Delete a goal.

        Args:
            data: Goal data (id)

        Returns:
            dict: Success or error
        """
        if not self.session:
            return {"success": False, "error": "No database session"}

        goal_id = data.get("id")
        if not goal_id:
            return {"success": False, "error": "Goal ID required"}

        goal = self.session.get(Goal, goal_id)
        if not goal:
            return {"success": False, "error": f"Goal not found: {goal_id}"}

        self.session.delete(goal)
        self.session.commit()

        self.logger.info(f"Deleted goal: {goal_id}")
        return {"success": True, "message": f"Goal deleted: {goal_id}"}

    def list_goals(self, data: dict[str, Any]) -> dict[str, Any]:
        """
        List goals for a user.

        Args:
            data: Query parameters (user_id, status, category, etc.)

        Returns:
            dict: List of goals
        """
        if not self.session:
            return {"success": False, "error": "No database session"}

        user_id = data.get("user_id")
        if not user_id:
            return {"success": False, "error": "User ID required"}

        # Build query
        query = self.session.query(Goal).filter(Goal.user_id == user_id)

        # Apply filters
        if "status" in data:
            query = query.filter(Goal.status == data["status"])
        if "category" in data:
            query = query.filter(Goal.category == data["category"])
        if "priority" in data:
            query = query.filter(Goal.priority == data["priority"])

        # Order by created_at desc
        query = query.order_by(Goal.created_at.desc())

        goals = query.all()
        return {
            "success": True,
            "goals": [self._goal_to_dict(goal) for goal in goals],
            "count": len(goals),
        }

    def get_goal(self, data: dict[str, Any]) -> dict[str, Any]:
        """
        Get a single goal by ID.

        Args:
            data: Goal data (id)

        Returns:
            dict: Goal or error
        """
        if not self.session:
            return {"success": False, "error": "No database session"}

        goal_id = data.get("id")
        if not goal_id:
            return {"success": False, "error": "Goal ID required"}

        goal = self.session.get(Goal, goal_id)
        if not goal:
            return {"success": False, "error": f"Goal not found: {goal_id}"}

        return {
            "success": True,
            "goal": self._goal_to_dict(goal, include_milestones=True),
        }

    def update_progress(self, data: dict[str, Any]) -> dict[str, Any]:
        """
        Update goal progress.

        Args:
            data: Progress data (id, current_value, or increment)

        Returns:
            dict: Updated goal or error
        """
        if not self.session:
            return {"success": False, "error": "No database session"}

        goal_id = data.get("id")
        if not goal_id:
            return {"success": False, "error": "Goal ID required"}

        goal = self.session.get(Goal, goal_id)
        if not goal:
            return {"success": False, "error": f"Goal not found: {goal_id}"}

        # Update progress
        if "current_value" in data:
            goal.current_value = data["current_value"]
        elif "increment" in data:
            goal.current_value += data["increment"]

        goal.updated_at = datetime.utcnow()

        # Check if goal is completed
        if goal.target_value and goal.current_value >= goal.target_value:
            if goal.status != "completed":
                goal.status = "completed"
                goal.completed_at = datetime.utcnow()
                self.logger.info(f"Goal completed: {goal.id} - {goal.title}")

        self.session.commit()
        self.session.refresh(goal)

        return {
            "success": True,
            "goal": self._goal_to_dict(goal),
        }

    def add_milestone(self, data: dict[str, Any]) -> dict[str, Any]:
        """
        Add a milestone to a goal.

        Args:
            data: Milestone data (goal_id, title, description, target_value, order)

        Returns:
            dict: Created milestone or error
        """
        if not self.session:
            return {"success": False, "error": "No database session"}

        goal_id = data.get("goal_id")
        if not goal_id:
            return {"success": False, "error": "Goal ID required"}

        goal = self.session.get(Goal, goal_id)
        if not goal:
            return {"success": False, "error": f"Goal not found: {goal_id}"}

        milestone = Milestone(
            goal_id=goal_id,
            title=data["title"],
            description=data.get("description"),
            target_value=data.get("target_value"),
            order=data.get("order", 0),
        )

        self.session.add(milestone)
        self.session.commit()
        self.session.refresh(milestone)

        return {
            "success": True,
            "milestone": self._milestone_to_dict(milestone),
        }

    def complete_milestone(self, data: dict[str, Any]) -> dict[str, Any]:
        """
        Complete a milestone.

        Args:
            data: Milestone data (id)

        Returns:
            dict: Completed milestone or error
        """
        if not self.session:
            return {"success": False, "error": "No database session"}

        milestone_id = data.get("id")
        if not milestone_id:
            return {"success": False, "error": "Milestone ID required"}

        milestone = self.session.get(Milestone, milestone_id)
        if not milestone:
            return {"success": False, "error": f"Milestone not found: {milestone_id}"}

        milestone.completed = True
        milestone.completed_at = datetime.utcnow()

        self.session.commit()
        self.session.refresh(milestone)

        return {
            "success": True,
            "milestone": self._milestone_to_dict(milestone),
        }

    def _goal_to_dict(self, goal: Goal, include_milestones: bool = False) -> dict[str, Any]:
        """Convert a Goal object to a dictionary."""
        result = {
            "id": goal.id,
            "user_id": goal.user_id,
            "title": goal.title,
            "description": goal.description,
            "category": goal.category,
            "target_value": goal.target_value,
            "current_value": goal.current_value,
            "unit": goal.unit,
            "deadline": goal.deadline.isoformat() if goal.deadline else None,
            "status": goal.status,
            "priority": goal.priority,
            "tags": goal.tags,
            "progress_percentage": goal.progress_percentage,
            "created_at": goal.created_at.isoformat() if goal.created_at else None,
            "updated_at": goal.updated_at.isoformat() if goal.updated_at else None,
            "completed_at": goal.completed_at.isoformat() if goal.completed_at else None,
        }

        if include_milestones:
            result["milestones"] = [
                self._milestone_to_dict(m) for m in goal.milestones
            ]

        return result

    def _milestone_to_dict(self, milestone: Milestone) -> dict[str, Any]:
        """Convert a Milestone object to a dictionary."""
        return {
            "id": milestone.id,
            "goal_id": milestone.goal_id,
            "title": milestone.title,
            "description": milestone.description,
            "target_value": milestone.target_value,
            "order": milestone.order,
            "completed": milestone.completed,
            "completed_at": milestone.completed_at.isoformat() if milestone.completed_at else None,
            "created_at": milestone.created_at.isoformat() if milestone.created_at else None,
        }

    def _parse_datetime(self, value: Any) -> Optional[datetime]:
        """Parse a datetime value from various formats."""
        if not value:
            return None

        if isinstance(value, datetime):
            return value

        if isinstance(value, str):
            try:
                return datetime.fromisoformat(value.replace("Z", "+00:00"))
            except ValueError:
                return None

        return None
