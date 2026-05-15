"""
Orchestrator agent for coordinating multiple agents.
"""

import logging
from typing import Any, Optional
from sqlalchemy.orm import Session

from src.agents.base import BaseAgent
from src.data.config import Config
from src.data.database import get_database


logger = logging.getLogger(__name__)


class OrchestratorAgent(BaseAgent):
    """
    Orchestrator agent for coordinating multiple agents.

    This agent manages the lifecycle of other agents and handles
    communication between them.
    """

    def __init__(
        self,
        config: Config,
        session: Optional[Session] = None,
    ):
        """
        Initialize the orchestrator.

        Args:
            config: System configuration
            session: Optional database session
        """
        super().__init__(name="orchestrator", config=config, session=session)
        self.agents: dict[str, BaseAgent] = {}
        self.db = get_database()

    def _setup(self) -> None:
        """Setup the orchestrator and register agents."""
        self.logger.info("Setting up orchestrator...")

        # Import and register enabled agents
        # Note: Agents are registered lazily when needed
        self._register_agent_classes()

    def _register_agent_classes(self) -> None:
        """Register available agent classes."""
        # Import agent classes
        from src.agents.goal_agent import GoalAgent
        from src.agents.habit_agent import HabitAgent
        from src.agents.health_agent import HealthAgent
        from src.agents.finance_agent import FinanceAgent
        from src.agents.time_agent import TimeAgent

        self._agent_classes = {
            "goal": GoalAgent,
            "habit": HabitAgent,
            "health": HealthAgent,
            "finance": FinanceAgent,
            "time": TimeAgent,
        }

    def get_agent(self, agent_name: str) -> Optional[BaseAgent]:
        """
        Get or create an agent instance.

        Args:
            agent_name: Name of the agent to get

        Returns:
            BaseAgent: Agent instance or None if not found
        """
        # Check if agent already initialized
        if agent_name in self.agents:
            return self.agents[agent_name]

        # Check if agent is enabled
        if agent_name not in self.config.agents.enabled:
            self.logger.warning(f"Agent '{agent_name}' is not enabled")
            return None

        # Check if agent class exists
        if agent_name not in self._agent_classes:
            self.logger.error(f"Agent class '{agent_name}' not found")
            return None

        # Create and initialize agent
        try:
            agent_class = self._agent_classes[agent_name]
            with self.db.session_scope() as session:
                agent = agent_class(config=self.config, session=session)
                agent.init()

            self.agents[agent_name] = agent
            self.logger.info(f"Agent '{agent_name}' created and initialized")
            return agent

        except Exception as e:
            self.logger.error(f"Failed to create agent '{agent_name}': {e}")
            return None

    def process(self, action: str, data: dict[str, Any]) -> dict[str, Any]:
        """
        Process an action.

        Args:
            action: Action to perform
            data: Data for the action

        Returns:
            dict: Result of the action
        """
        if action == "status":
            return self.get_status()
        elif action == "list_agents":
            return {"agents": list(self._agent_classes.keys())}
        elif action == "agent_status":
            agent_name = data.get("agent")
            if not agent_name:
                return {"success": False, "error": "Agent name required"}
            agent = self.get_agent(agent_name)
            if not agent:
                return {"success": False, "error": f"Agent '{agent_name}' not found"}
            return agent.get_status()
        else:
            return {"success": False, "error": f"Unknown action: {action}"}

    def route_to_agent(
        self, agent_name: str, action: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Route an action to the specified agent.

        Args:
            agent_name: Name of the target agent
            action: Action to perform
            data: Data for the action

        Returns:
            dict: Result from the agent
        """
        agent = self.get_agent(agent_name)
        if not agent:
            return {
                "success": False,
                "error": f"Agent '{agent_name}' not found or not enabled",
            }

        try:
            with self.db.session_scope() as session:
                agent.session = session
                result = agent.process(action, data)
                agent.session = None
                return result

        except Exception as e:
            self.logger.error(f"Error routing to agent '{agent_name}': {e}")
            return agent.handle_error(e)

    def broadcast(self, action: str, data: dict[str, Any]) -> dict[str, Any]:
        """
        Broadcast an action to all enabled agents.

        Args:
            action: Action to broadcast
            data: Data for the action

        Returns:
            dict: Results from all agents
        """
        results = {}
        for agent_name in self.config.agents.enabled:
            result = self.route_to_agent(agent_name, action, data)
            results[agent_name] = result

        return {"success": True, "results": results}

    def get_status(self) -> dict[str, Any]:
        """
        Get orchestrator status.

        Returns:
            dict: Orchestrator status
        """
        status = super().get_status()
        status.update({
            "registered_agents": list(self._agent_classes.keys()),
            "enabled_agents": self.config.agents.enabled,
            "active_agents": list(self.agents.keys()),
        })
        return status

    def shutdown(self) -> None:
        """Shutdown all agents."""
        self.logger.info("Shutting down orchestrator...")
        for agent_name, agent in self.agents.items():
            self.logger.info(f"Shutting down agent '{agent_name}'...")
            # Perform any cleanup if needed
        self.agents.clear()
        self.logger.info("Orchestrator shutdown complete.")
