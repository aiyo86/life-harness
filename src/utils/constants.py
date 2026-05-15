"""
Constants for Life Harness System.
"""

# Version
VERSION = "0.1.0"
NAME = "Life Harness"

# Default paths
DEFAULT_CONFIG_PATH = "configs/default.yaml"
DEFAULT_DATABASE_PATH = "data/database.db"
DEFAULT_LOG_PATH = "data/logs/harness.log"

# Goal priorities
PRIORITY_LOW = "low"
PRIORITY_MEDIUM = "medium"
PRIORITY_HIGH = "high"
PRIORITIES = [PRIORITY_LOW, PRIORITY_MEDIUM, PRIORITY_HIGH]

# Goal statuses
STATUS_ACTIVE = "active"
STATUS_COMPLETED = "completed"
STATUS_CANCELLED = "cancelled"
STATUS_ARCHIVED = "archived"
GOAL_STATUSES = [STATUS_ACTIVE, STATUS_COMPLETED, STATUS_CANCELLED, STATUS_ARCHIVED]

# Habit frequencies
FREQUENCY_DAILY = "daily"
FREQUENCY_WEEKLY = "weekly"
FREQUENCY_MONTHLY = "monthly"
HABIT_FREQUENCIES = [FREQUENCY_DAILY, FREQUENCY_WEEKLY, FREQUENCY_MONTHLY]

# Finance record types
FINANCE_INCOME = "income"
FINANCE_EXPENSE = "expense"
FINANCE_TRANSFER = "transfer"
FINANCE_TYPES = [FINANCE_INCOME, FINANCE_EXPENSE, FINANCE_TRANSFER]

# Finance categories
FINANCE_CATEGORIES = [
    "food",
    "transport",
    "utilities",
    "entertainment",
    "health",
    "education",
    "shopping",
    "salary",
    "investment",
    "other",
]

# Supported agents
AVAILABLE_AGENTS = ["goal", "habit", "health", "finance", "time"]

# Database
SQLITE_MAX_VARIABLE_NUMBER = 999

# Time
DEFAULT_TIMEZONE = "UTC"
