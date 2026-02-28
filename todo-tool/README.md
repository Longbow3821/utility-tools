# claw-do: CLI Task Manager for OpenClaw

A lightweight, grep-friendly task manager that stores tasks in plain Markdown format.

## Features

- **Plain Text Storage**: Tasks stored in `~/.openclaw/workspace/TODO.md` as Markdown
- **Grep-Friendly**: Human-readable and easily searchable
- **Simple States**: `[ ]` todo, `[>]` in progress, `[x]` done, `[-]` blocked
- **Auto-Tagging**: Automatically extracts `#tags` and `@assignee` from descriptions
- **Quick Operations**: Add, list, update, and archive tasks with simple commands
- **Detailed Notes**: Add multi-line context, dependencies, and blockers to any task
- **Clean List View**: Lists show only brief descriptions; drill down with `show` for full details

## Installation

### Option 1: Symlink to PATH

```bash
ln -s ~/projects/todo-tool/todo.py ~/bin/todo
# Or if ~/bin doesn't exist:
sudo ln -s ~/projects/todo-tool/todo.py /usr/local/bin/todo
```

### Option 2: Shell Alias

Add to your `~/.bashrc` or `~/.zshrc`:

```bash
alias todo='python3 ~/projects/todo-tool/todo.py'
alias t='todo'  # Short alias
```

Then reload:

```bash
source ~/.bashrc
```

### Verify Installation

```bash
todo --help
```

## Usage

### Add Tasks

```bash
# Basic task
todo add "Review backup logs"

# With tags and assignee
todo add "Fix cron script #infra @nemo"

# Multiple tags
todo add "Write PRD for RAG system #docs #research #urgent"
```

### List Tasks

```bash
# List all pending tasks (default)
todo list
todo ls  # Short alias

# List all tasks including completed
todo ls --all

# Filter by tag (quote the # to prevent shell interpretation)
todo ls '#infra'

# Filter by assignee
todo ls @nemo

# Filter by status
todo ls --status doing
todo ls --status blocked
```

### Update Task Status

```bash
# Mark as in progress
todo do 1

# Mark as in progress with assignee
todo do 1 --assignee nemo

# Mark as complete
todo done 1

# Mark as complete with note
todo done 1 "Fixed and tested successfully"

# Mark as blocked
todo block 1

# Mark as blocked with reason
todo block 1 "Waiting for API access"
```

### Add Notes and Context

```bash
# Add detailed notes to a task
todo notes 1 "Context: New vector search config"

# Add multi-line notes (use \n for newlines in shell)
todo notes 1 "Context: New vector search config\nDependencies: XX approval on openclaw.json changes\nRisk: Gateway restart required"

# View full task details including notes
todo show 1

# Notes are hidden in list view (clutter-free)
todo ls  # Shows only brief descriptions
```

### Archive Completed Tasks

```bash
# Move completed tasks to DONE.md
todo clean
```

## Storage Format

Tasks are stored in `~/.openclaw/workspace/TODO.md` using this format:

```markdown
- [ ] #1 Fix backup script #infra
      Notes: Need to test on staging first. Dependencies: PR #456 merged.
- [>] #2 Analyze metrics @nemo #reporting
- [x] #3 Update docs (completed: 2026-02-27)
- [-] #4 Deploy to prod #blocked @ops [BLOCKED: Waiting for approval]
  Notes: Blocked: Waiting for approval
```

**Status Symbols:**

- `[ ]` - Todo (not started)
- `[>]` - Doing (in progress)
- `[x]` - Done (completed)
- `[-]` - Blocked (cannot proceed)

**Notes Format:**

- Notes are indented (4 spaces) under the task line
- Format: `    Notes: Detailed context here`
- Multi-line notes are stored as single line with `\n` separators
- Backward compatible: Tasks without notes work perfectly

## Examples

### List vs Detail View

**List View (brief, no clutter):**

```bash
$ todo ls
☐ #  1 Deploy RAG improvements #infra
☐ #  2 Review PR #123 #code-review
▶ #  3 Write docs for API #docs @nemo
```

**Detail View (full context):**

```bash
$ todo show 1
============================================================
☐ Task #1
============================================================

Description:
  Deploy RAG improvements #infra

Status: TODO

Tags: #infra

Notes:
  Context: New vector search config
  Dependencies: XX approval on openclaw.json changes
  Risk: Gateway restart required
============================================================
```

### Daily Workflow

```bash
# Morning: Check what's pending
todo ls

# Start working on task 5
todo do 5 --assignee nemo

# Complete task 5
todo done 5 "Implemented and tested"

# Add new tasks as they come up
todo add "Review PR #123 #code-review @team"

# End of day: Archive completed tasks
todo clean
```

### Agent Workflow (Nemo)

```bash
# Check urgent tasks (quote tags in shell)
todo ls '#urgent'

# Assign to sub-agent
todo do 7 --assignee admin

# Check what's in progress
todo ls --status doing

# Mark sub-agent deliverable as done
todo done 7 "Output saved to reports/metrics.md"
```

### Grep Integration

```bash
# Find all infra tasks (note: grep needs quotes around # too)
grep '#infra' ~/.openclaw/workspace/TODO.md

# Find tasks assigned to nemo
grep '@nemo' ~/.openclaw/workspace/TODO.md

# Find blocked tasks
grep '\[-\]' ~/.openclaw/workspace/TODO.md
```

## Command Reference

| Command             | Description             | Example                            |
| ------------------- | ----------------------- | ---------------------------------- |
| `add <text>`        | Create new task         | `todo add "Task description #tag"` |
| `list / ls`         | List tasks (brief view) | `todo ls`                          |
| `ls #tag`           | Filter by tag           | `todo ls '#urgent'`                |
| `ls @user`          | Filter by assignee      | `todo ls @nemo`                    |
| `ls --all`          | Show all tasks          | `todo ls --all`                    |
| `show <id>`         | Show full task details  | `todo show 1`                      |
| `notes <id> <text>` | Add/update notes        | `todo notes 1 "Context here"`      |
| `do <id>`           | Mark as in progress     | `todo do 1`                        |
| `done <id>`         | Mark as complete        | `todo done 1 "Note"`               |
| `block <id>`        | Mark as blocked         | `todo block 1 "Reason"`            |
| `clean`             | Archive completed       | `todo clean`                       |

## File Locations

- **Active Tasks**: `~/.openclaw/workspace/TODO.md`
- **Archive**: `~/.openclaw/workspace/DONE.md`

## Tips

1. **Quick Capture**: Add tasks quickly with minimal syntax

   ```bash
   todo add "Random idea"
   ```

2. **Inline Tags**: Tags and assignees are detected automatically

   ```bash
   todo add "Fix bug #urgent @nemo"
   ```

3. **Shell Quoting**: Always quote tags when filtering (# is a comment in bash)

   ```bash
   todo ls '#urgent'   # Correct
   todo ls #urgent     # Wrong - shell treats # as comment
   ```

4. **Add Context Later**: Add brief task first, add detailed notes later

   ```bash
   todo add "Deploy to prod #infra"
   todo notes 1 "Dependencies: DB migration complete\nRisk: 5min downtime\nRollback: revert commit abc123"
   ```

5. **Block with Context**: When blocking, the reason auto-adds to notes

   ```bash
   todo block 1 "Waiting for security review"
   # Automatically adds "Blocked: Waiting for security review" to notes
   ```

6. **Manual Editing**: Edit `TODO.md` directly in any text editor if needed

7. **Grep Power**: Use standard tools to search tasks

   ```bash
   rg '#urgent' ~/.openclaw/workspace/TODO.md
   rg 'Notes:' ~/.openclaw/workspace/TODO.md  # Find tasks with notes
   ```

8. **Agent Integration**: Agents can parse TODO.md directly without the CLI
   ```python
   with open(Path.home() / ".openclaw/workspace/TODO.md") as f:
       tasks = [line for line in f if line.startswith("- [")]
   ```

## Philosophy

- **Text-First**: If the tool breaks, you can still read/edit the file
- **Grep-Friendly**: Output designed for Unix pipeline integration
- **State-Simple**: Minimal states, clear semantics
- **Zero Dependencies**: Python 3 standard library only

## Troubleshooting

**Permission Denied**

```bash
chmod +x ~/projects/todo-tool/todo.py
```

**Command Not Found**

```bash
# Check if symlink/alias is set up correctly
which todo
# Or use full path
python3 ~/projects/todo-tool/todo.py --help
```

**File Not Found**
The TODO.md file is created automatically on first use. If you get errors, ensure the directory exists:

```bash
mkdir -p ~/.openclaw/workspace
```

## Future Enhancements (Not Yet Implemented)

- Due dates (`due:2026-03-01`)
- Priorities (`!high`, `!low`)
- Sub-tasks (parent/child relationships)
- Recurring tasks
- Time tracking
- Git auto-commit on changes

---

Built for **OpenClaw** - Human-AI collaborative workspace
