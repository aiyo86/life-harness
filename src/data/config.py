"""
Configuration management for Life Harness System.
"""

import os
from pathlib import Path
from typing import Any, Optional
import yaml
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings


class DatabaseConfig(BaseModel):
    """Database configuration."""
    path: str = "data/database.db"
    echo: bool = False


class LoggingConfig(BaseModel):
    """Logging configuration."""
    level: str = "INFO"
    file: str = "data/logs/harness.log"
    max_bytes: int = 10 * 1024 * 1024  # 10MB
    backup_count: int = 5


class AgentConfig(BaseModel):
    """Agent configuration."""
    enabled: list[str] = Field(default_factory=lambda: ["goal", "habit", "health", "finance", "time"])
    model: str = "claude-3-5-sonnet-20241022"
    temperature: float = 0.7
    max_tokens: int = 2000


class WebConfig(BaseModel):
    """Web interface configuration."""
    host: str = "127.0.0.1"
    port: int = 8000
    reload: bool = False
    debug: bool = False


class ConnectorConfig(BaseModel):
    """Connector configuration."""
    calendar_enabled: bool = False
    calendar_provider: str = "google"  # google, outlook, apple

    wearable_enabled: bool = False
    wearable_provider: str = "fitbit"  # fitbit, apple_health, google_fit

    finance_enabled: bool = False
    finance_provider: str = "plaid"  # plaid, ynab


class SystemConfig(BaseModel):
    """System configuration."""
    name: str = "Life Harness"
    version: str = "0.1.0"
    environment: str = "development"
    debug: bool = False


class Config(BaseSettings):
    """Main configuration for Life Harness System."""

    system: SystemConfig = Field(default_factory=SystemConfig)
    database: DatabaseConfig = Field(default_factory=DatabaseConfig)
    logging: LoggingConfig = Field(default_factory=LoggingConfig)
    agents: AgentConfig = Field(default_factory=AgentConfig)
    web: WebConfig = Field(default_factory=WebConfig)
    connectors: ConnectorConfig = Field(default_factory=ConnectorConfig)

    # Environment-specific overrides
    class Config:
        env_prefix = "LIFE_HARNESS_"
        env_nested_delimiter = "__"

    @classmethod
    def from_yaml(cls, config_path: str | Path) -> "Config":
        """
        Load configuration from YAML file.

        Args:
            config_path: Path to YAML configuration file

        Returns:
            Config: Configuration object

        Raises:
            FileNotFoundError: If config file doesn't exist
            yaml.YAMLError: If YAML parsing fails
        """
        config_path = Path(config_path)

        if not config_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {config_path}")

        with open(config_path, "r") as f:
            yaml_data = yaml.safe_load(f)

        return cls(**yaml_data)

    def to_yaml(self, config_path: str | Path) -> None:
        """
        Save configuration to YAML file.

        Args:
            config_path: Path to save YAML configuration file
        """
        config_path = Path(config_path)
        config_path.parent.mkdir(parents=True, exist_ok=True)

        with open(config_path, "w") as f:
            yaml.dump(self.model_dump(), f, default_flow_style=False, sort_keys=False)


def get_config(config_path: Optional[str | Path] = None) -> Config:
    """
    Get configuration, loading from file if provided.

    Args:
        config_path: Optional path to configuration file

    Returns:
        Config: Configuration object
    """
    if config_path:
        try:
            return Config.from_yaml(config_path)
        except FileNotFoundError:
            # Fall back to default config
            pass

    # Check default config locations
    default_paths = [
        Path("configs/default.yaml"),
        Path("configs/production.yaml"),
        Path("~/.life-harness/config.yaml").expanduser(),
    ]

    for path in default_paths:
        if path.exists():
            return Config.from_yaml(path)

    # Return default configuration
    return Config()


def create_default_config(output_path: str | Path = "configs/default.yaml") -> Config:
    """
    Create a default configuration file.

    Args:
        output_path: Path to save the configuration file

    Returns:
        Config: Default configuration object
    """
    config = Config()
    config.to_yaml(output_path)
    return config
