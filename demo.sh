#!/bin/bash
# Life Harness System - Demo Script

echo "╔════════════════════════════════════════════════════════════╗"
echo "║         Life Harness System - Interactive Demo             ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Check if system is initialized
if [ ! -f "data/database.db" ]; then
    echo "📦 Initializing Life Harness System..."
    python3 -m src.main init
    echo ""
fi

echo "📊 System Status"
echo "═════════════════"
python3 -m src.main status
echo ""

echo "🎯 Creating Sample Goals"
echo "══════════════════════════"
python3 -m src.main goal add "Learn Python" \
    --description "Master Python programming language" \
    --category "education" \
    --target 100 \
    --unit "hours" \
    --priority "high"
echo ""

python3 -m src.main goal add "Read 12 Books" \
    --description "Read one book per month" \
    --category "personal" \
    --target 12 \
    --unit "books" \
    --priority "medium"
echo ""

python3 -m src.main goal add "Run 500km" \
    --description "Run 500km this year" \
    --category "fitness" \
    --target 500 \
    --unit "km" \
    --priority "high"
echo ""

echo "📋 All Goals"
echo "═════════════"
python3 -m src.main goal list
echo ""

echo "📈 Updating Progress"
echo "══════════════════════"
echo "Updating 'Learn Python' progress..."
python3 -m src.main goal update 1 --increment 25
echo ""

echo "Updating 'Read 12 Books' progress..."
python3 -m src.main goal update 2 --increment 3
echo ""

echo "📊 Updated Goals List"
echo "═══════════════════════"
python3 -m src.main goal list
echo ""

echo "📖 Goal Details: Learn Python"
echo "═══════════════════════════════"
python3 -m src.main goal show 1
echo ""

echo "✅ Completing a Goal"
echo "═══════════════════════"
python3 -m src.main goal add "Complete Demo" \
    --description "Finish the demo script" \
    --category "work" \
    --target 1 \
    --unit "task" \
    --priority "medium"

python3 -m src.main goal update 4 --progress 1
echo ""

echo "📋 Completed Goals"
echo "════════════════════"
python3 -m src.main goal list --status completed
echo ""

echo "🎉 Demo Complete!"
echo ""
echo "Try these commands yourself:"
echo "  • python3 -m src.main goal add 'My Goal' --target 10 --unit 'hours'"
echo "  • python3 -m src.main goal list"
echo "  • python3 -m src.main goal update 1 --increment 5"
echo "  • python3 -m src.main goal show 1"
echo "  • python3 -m src.main --help"
echo ""
