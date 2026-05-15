# Life Harness System 🚀

An Agent-driven life management system that helps you track goals, build habits, make decisions, manage time, monitor health, and plan finances.

## Features

- 🎯 **Goal Tracking**: Set, track, and achieve your life goals
- 🔄 **Habit Building**: Build and maintain positive habits with streak tracking
- 💰 **Finance Management**: Track expenses, manage budgets, and plan finances
- 🏃 **Health Monitoring**: Monitor your health metrics and wellness
- ⏰ **Time Management**: Track your time and improve productivity
- 🤖 **AI-Powered**: Get intelligent insights and recommendations
- 🔌 **Integrations**: Connect with calendars, wearables, banks, and more

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Interface Layer                        │
│  CLI | Web API | Mobile | Chatbot                          │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                        Agent Layer                          │
│  Orchestrator | Goal | Habit | Health | Finance | Time     │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                        Data Layer                           │
│  SQLite | Config | Cache | Queue                           │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                    Connector Layer                          │
│  Wearable | Calendar | Bank | Social                       │
└─────────────────────────────────────────────────────────────┘
```

## Installation

### Prerequisites
- Python 3.11 or higher
- pip

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/life-harness.git
cd life-harness
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize the system:
```bash
python -m src.main init
```

## Usage

### Command Line Interface

```bash
# Get help
python -m src.main --help

# Initialize the system
python -m src.main init

# Show status
python -m src.main status

# Manage goals
python -m src.main goal add "Learn Python"
python -m src.main goal list
python -m src.main goal update 1 --progress 50
python -m src.main goal delete 1

# Manage habits
python -m src.main habit add "Exercise" --frequency daily
python -m src.main habit list
python -m src.main habit check-in "Exercise"

# Generate reports
python -m src.main report --week
python -m src.main report goals
python -m src.main report habits

# Start web interface
python -m src.main web
```

### Web Interface

Start the web server:
```bash
python -m src.main web --port 8000
```

Then open your browser to `http://localhost:8000`

## Configuration

Configuration is stored in `configs/default.yaml`:

```yaml
system:
  name: "Life Harness"
  version: "0.1.0"

database:
  path: "data/database.db"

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

## Agents

### Goal Agent
Track and manage your personal goals with progress tracking.

### Habit Agent
Build and maintain habits with streak tracking and reminders.

### Health Agent
Monitor health metrics like weight, sleep, exercise, and more.

### Finance Agent
Track expenses, manage budgets, and plan your financial future.

### Time Agent
Track how you spend your time and improve productivity.

## Development

### Running Tests

```bash
pytest tests/ -v
```

### Code Style

```bash
black src/ tests/
ruff check src/ tests/
mypy src/
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details.

## Roadmap

- [ ] Phase 1: Foundation (✅ Core system)
  - [x] Project structure
  - [x] Data layer
  - [x] Base agents
  - [x] CLI interface
  - [ ] Goal agent

- [ ] Phase 2: Core Agents
  - [ ] Habit agent
  - [ ] Time management agent
  - [ ] Health agent
  - [ ] Finance agent

- [ ] Phase 3: Advanced Features
  - [ ] Calendar integration
  - [ ] Web interface
  - [ ] AI integration

- [ ] Phase 4: Enhancement
  - [ ] Wearable integration
  - [ ] Bank integration
  - [ ] Advanced AI features

## Support

For issues and questions, please open an issue on GitHub.

---

Made with ❤️ by the Life Harness team
