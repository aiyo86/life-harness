"""
Base agent class for Life Harness System.
All agents inherit from this base class.
"""

import logging
from typing import Any, Optional
from abc import ABC, abstractmethod
from sqlalchemy.orm import Session

from src.data.config import Config


logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """
    Base class for all agents in the Life Harness System.

    Agents are responsible for specific domains (goals, habits, health, etc.)
    and can communicate with each other through the orchestrator.
    """

    def __init__(
        self,
        name: str,
        config: Config,
        session: Optional[Session] = None,
    ):
        """
        Initialize the base agent.

        Args:
            name: Agent name (e.g., "goal", "habit", "health")
            config: System configuration
            session: Optional database session
        """
        self.name = name
        self.config = config
        self.session = session
        self._initialized = False

        # Setup logging
        self.logger = logging.getLogger(f"agent.{name}")

    def init(self) -> None:
        """Initialize the agent. Called before any other methods."""
        if self._initialized:
            return

        self.logger.info(f"Initializing {self.name} agent...")
        self._setup()
        self._initialized = True
        self.logger.info(f"{self.name.capitalize()} agent initialized successfully.")

    def _setup(self) -> None:
        """
        Setup method called during initialization.
        Override this method in subclasses to perform agent-specific setup.
        """
        pass

    @abstractmethod
    def process(self, action: str, data: dict[str, Any]) -> dict[str, Any]:
        """
        Process an action with the given data.

        Args:
            action: Action to perform (e.g., "create", "update", "delete", "query")
            data: Data for the action

        Returns:
            dict: Result of the action

        Raises:
            NotImplementedError: Must be implemented by subclasses
        """
        raise NotImplementedError("Subclasses must implement process() method")

    def validate_data(self, data: dict[str, Any]) -> bool:
        """
        Validate input data.

        Args:
            data: Data to validate

        Returns:
            bool: True if data is valid

        Override this method in subclasses for custom validation.
        """
        return True

    def get_status(self) -> dict[str, Any]:
        """
        Get the current status of the agent.

        Returns:
            dict: Agent status information
        """
        return {
            "name": self.name,
            "initialized": self._initialized,
            "enabled": self.name in self.config.agents.enabled,
        }

    def handle_error(self, error: Exception) -> dict[str, Any]:
        """
        Handle errors that occur during processing.

        Args:
            error: The exception that occurred

        Returns:
            dict: Error response
        """
        self.logger.error(f"Error in {self.name} agent: {error}", exc_info=error)
        return {
            "success": False,
            "error": str(error),
            "agent": self.name,
        }

    def communicate(self, target_agent: str, message: dict[str, Any]) -> dict[str, Any]:
        """
        Send a message to another agent.

        Args:
            target_agent: Name of the target agent
            message: Message to send

        Returns:
            dict: Response from the target agent

        Note:
            This is a placeholder. The actual communication is handled
            by the orchestrator.
        """
        self.logger.debug(f"Sending message to {target_agent}: {message}")
        return {
            "success": False,
            "error": "Direct agent communication not implemented. Use orchestrator.",
        }

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}(name='{self.name}')>"
