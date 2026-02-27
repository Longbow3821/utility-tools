#!/bin/bash
# Test script for notes feature in claw-do

echo "=== Testing claw-do Notes Feature ==="
echo ""

# Clean start
echo "1. Adding a new task..."
python3 todo.py add "Deploy RAG improvements #infra"
echo ""

# Get the task ID (assuming it's the last one added)
TASK_ID=$(grep -oP '(?<=✓ Added task #)\d+' <(python3 todo.py add "Test task for notes #test" 2>&1) | tail -1)

echo "2. Adding notes with multi-line content..."
python3 todo.py notes $TASK_ID "Context: New vector search config\nDependencies: XX approval on openclaw.json changes\nRisk: Gateway restart required"
echo ""

echo "3. Showing full task details (should include notes)..."
python3 todo.py show $TASK_ID
echo ""

echo "4. Listing tasks (should NOT show notes, only brief description)..."
python3 todo.py ls
echo ""

echo "5. Testing block command with reason (should auto-add to notes)..."
python3 todo.py block $TASK_ID "Waiting for security review"
echo ""

echo "6. Showing task after blocking (should have blocker in notes)..."
python3 todo.py show $TASK_ID
echo ""

echo "7. Testing backwards compatibility (task without notes)..."
python3 todo.py add "Simple task without notes #test"
SIMPLE_ID=$(grep -oP '(?<=✓ Added task #)\d+' <(python3 todo.py add "Another simple task" 2>&1) | tail -1)
python3 todo.py show $SIMPLE_ID
echo ""

echo "8. Final TODO.md format check..."
echo "--- TODO.md content ---"
cat ~/.openclaw/workspace/TODO.md
echo "--- End of TODO.md ---"
echo ""

echo "=== All tests completed ==="
