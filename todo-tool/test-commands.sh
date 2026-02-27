#!/bin/bash
# test-commands.sh - Manual test script for claw-do CLI

set -e  # Exit on error

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TODO="python3 $SCRIPT_DIR/todo.py"
TODO_FILE="$HOME/.openclaw/workspace/TODO.md"
DONE_FILE="$HOME/.openclaw/workspace/DONE.md"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}=== claw-do Test Suite ===${NC}\n"

# Backup existing TODO.md if it exists
if [ -f "$TODO_FILE" ]; then
    echo -e "${YELLOW}Backing up existing TODO.md...${NC}"
    mv "$TODO_FILE" "$TODO_FILE.backup.$(date +%s)"
fi

if [ -f "$DONE_FILE" ]; then
    echo -e "${YELLOW}Backing up existing DONE.md...${NC}"
    mv "$DONE_FILE" "$DONE_FILE.backup.$(date +%s)"
fi

echo -e "${GREEN}✓ Test environment ready${NC}\n"

# Test 1: Add tasks
echo -e "${YELLOW}Test 1: Adding tasks${NC}"
$TODO add "Fix backup script #infra"
$TODO add "Review metrics #reporting @nemo"
$TODO add "Update documentation #docs"
$TODO add "Deploy API changes #urgent #backend @ops"
echo -e "${GREEN}✓ Added 4 tasks${NC}\n"

# Test 2: List all tasks
echo -e "${YELLOW}Test 2: List all tasks${NC}"
$TODO list
echo ""

# Test 3: Filter by tag
echo -e "${YELLOW}Test 3: Filter by tag (#infra)${NC}"
$TODO ls '#infra'
echo ""

# Test 4: Filter by assignee
echo -e "${YELLOW}Test 4: Filter by assignee (@nemo)${NC}"
$TODO ls @nemo
echo ""

# Test 5: Mark task as in progress
echo -e "${YELLOW}Test 5: Mark task #2 as in progress${NC}"
$TODO do 2
$TODO ls
echo ""

# Test 6: Complete a task
echo -e "${YELLOW}Test 6: Complete task #3${NC}"
$TODO done 3 "Updated with latest changes"
$TODO ls --all
echo ""

# Test 7: Block a task
echo -e "${YELLOW}Test 7: Block task #4${NC}"
$TODO block 4 "Waiting for security review"
$TODO ls --all
echo ""

# Test 8: Add more tasks and complete them
echo -e "${YELLOW}Test 8: Add and complete more tasks${NC}"
$TODO add "Write tests #qa"
$TODO add "Code review PR #123 #code-review"
$TODO done 5
$TODO done 6
$TODO ls --all
echo ""

# Test 9: Show completed tasks only
echo -e "${YELLOW}Test 9: Show completed tasks only${NC}"
$TODO ls --status done
echo ""

# Test 10: Clean (archive completed tasks)
echo -e "${YELLOW}Test 10: Archive completed tasks${NC}"
$TODO clean
echo -e "\n${YELLOW}Active tasks after cleaning:${NC}"
$TODO ls --all
echo ""

# Test 11: Check archived file
echo -e "${YELLOW}Test 11: Check DONE.md archive${NC}"
if [ -f "$DONE_FILE" ]; then
    echo -e "${GREEN}✓ DONE.md exists${NC}"
    echo -e "\n${YELLOW}Archive contents:${NC}"
    cat "$DONE_FILE"
else
    echo -e "${RED}✗ DONE.md not found${NC}"
fi
echo ""

# Test 12: Verify TODO.md format
echo -e "${YELLOW}Test 12: Verify TODO.md raw format${NC}"
echo -e "${YELLOW}Raw TODO.md contents:${NC}"
cat "$TODO_FILE"
echo ""

# Test 13: Assign task to someone
echo -e "${YELLOW}Test 13: Assign task to user${NC}"
$TODO add "Deploy production #deploy"
$TODO do 7 --assignee admin
$TODO ls
echo ""

# Summary
echo -e "${GREEN}=== Test Summary ===${NC}"
echo -e "${GREEN}✓ All manual tests completed${NC}"
echo -e "${YELLOW}Files created:${NC}"
echo "  - $TODO_FILE"
if [ -f "$DONE_FILE" ]; then
    echo "  - $DONE_FILE"
fi

echo -e "\n${YELLOW}Next steps:${NC}"
echo "1. Review TODO.md manually to verify format"
echo "2. Try: cat $TODO_FILE"
echo "3. Test grep integration: grep '#infra' $TODO_FILE"
echo "4. Test with shell alias: alias todo='python3 $SCRIPT_DIR/todo.py'"

echo -e "\n${YELLOW}To restore backups if needed:${NC}"
echo "  ls $HOME/.openclaw/workspace/*.backup.*"
