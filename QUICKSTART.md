# Life Harness System - Quick Start Guide

## 🚀 What is Life Harness?

Life Harness is an **Agent-driven life management system** that helps you:
- 🎯 Track and achieve your goals
- 🔄 Build and maintain positive habits
- 💰 Manage your finances
- 🏃 Monitor your health metrics
- ⏰ Optimize your time management

## 📋 Prerequisites

- Python 3.11+
- pip

## 🔧 Installation

### 1. Install Dependencies

```bash
# Install required packages
pip install pydantic pydantic-settings sqlalchemy typer rich pyyaml python-dotenv
```

### 2. Initialize the System

```bash
# Navigate to the project directory
cd /root/life-harness

# Initialize the system
python3 -m src.main init
```

This will create:
- `data/database.db` - SQLite database
- `configs/default.yaml` - Configuration file
- Default user account

## 🎯 Basic Usage

### System Status

```bash
python3 -m src.main status
```

### Goal Management

#### Add a Goal
```bash
python3 -m src.main goal add "Learn Python" \
  --description "Master Python programming" \
  --category "education" \
  --target 100 \
  --unit "hours" \
  --priority "high"
```

#### List All Goals
```bash
python3 -m src.main goal list
```

#### Update Goal Progress
```bash
# Add 25 hours to progress
python3 -m src.main goal update 1 --increment 25

# Set specific progress value
python3 -m src.main goal update 1 --progress 50
```

#### Show Goal Details
```bash
python3 -m src.main goal show 1
```

#### Filter Goals by Status
```bash
# List only active goals
python3 -m src.main goal list --status active

# List completed goals
python3 -m src.main goal list --status completed
```

#### Delete a Goal
```bash
python3 -m src.main goal delete 1
```

## 🏃 Run the Demo

```bash
# Run the interactive demo
./demo.sh

# Or with Python
python3 -m src.main init
python3 -m src.main goal add "Test Goal" --target 10 --unit "hours"
```

## 📁 Project Structure

```
life-harness/
├── src/
│   ├── main.py              # Entry point
│   ├── agents/              # Agent system
│   │   ├── base.py          # Base agent class
│   │   ├── orchestrator.py  # Agent coordinator
│   │   ├── goal_agent.py    # Goal tracking agent
│   │   ├── habit_agent.py   # Habit tracking agent
│   │   ├── health_agent.py  # Health monitoring agent
│   │   ├── finance_agent.py # Finance tracking agent
│   │   └── time_agent.py    # Time management agent
│   ├── data/                # Data layer
│   │   ├── models.py        # SQLAlchemy models
│   │   ├── database.py      # Database connection
│   │   └── config.py        # Configuration management
│   ├── interfaces/          # User interfaces
│   │   ├── cli.py           # Command-line interface
│   │   └── schemas.py       # Pydantic schemas
│   └── utils/               # Utilities
│       ├── logger.py        # Logging
│       ├── helpers.py       # Helper functions
│       └── constants.py     # Constants
├── configs/
│   └── default.yaml         # Default configuration
├── data/
│   └── database.db          # SQLite database
├── tests/                   # Test files
├── requirements.txt         # Python dependencies
├── pyproject.toml          # Project configuration
├── README.md               # Project documentation
└── TEST_RESULTS.md         # Test results
```

## 🎨 Features

### ✅ Implemented (Phase 1)
- [x] Project structure and configuration
- [x] Database layer (SQLite + SQLAlchemy)
- [x] Base agent system
- [x] Orchestrator for agent coordination
- [x] CLI interface with rich output
- [x] Goal tracking with progress management
- [x] Goal completion detection
- [x] Status filtering

### 🚧 In Progress (Phase 2)
- [ ] Habit tracking with streaks
- [ ] Time management
- [ ] Health monitoring
- [ ] Finance tracking

### 🔮 Planned (Phase 3+)
- [ ] Calendar integration
- [ ] Web interface
- [ ] AI integration (LLM)
- [ ] Wearable device integration
- [ ] Bank API integration
- [ ] Mobile app

## 🔧 Configuration

Edit `configs/default.yaml` to customize:

```yaml
system:
  name: "Life Harness"
  version: "0.1.0"

database:
  path: "data/database.db"
  echo: false

agents:
  enabled:
    - goal
    - habit
    - health
    - finance
    - time

logging:
  level: "INFO"
  file: "data/logs/harness.log"
```

## 🆘 Troubleshooting

### Database Issues

```bash
# Reset the system (WARNING: Deletes all data)
python3 -m src.main reset --force

# Reinitialize
python3 -m src.main init
```

### Configuration Issues

```bash
# Recreate default configuration
rm configs/default.yaml
python3 -m src.main init
```

## 📖 Advanced Usage

### Programmatic Access

```python
from src.data.database import get_database
from src.agents.orchestrator import OrchestratorAgent
from src.data.config import get_config

# Initialize
config = get_config()
db = get_database()
orchestrator = OrchestratorAgent(config=config)
orchestrator.init()

# Use agents
result = orchestrator.route_to_agent(
    "goal",
    "create",
    {
        "user_id": 1,
        "title": "New Goal",
        "target_value": 100,
        "unit": "hours"
    }
)
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📝 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

Built with:
- Python 3.11+
- SQLAlchemy
- Typer
- Rich
- Pydantic

---

**Made with ❤️ for personal growth and productivity**
