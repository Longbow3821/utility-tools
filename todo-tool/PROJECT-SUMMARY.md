# Project Summary: claw-do CLI Tool

**Status**: ✅ Complete  
**Completion Date**: 2026-02-27  
**Subagent**: coder-todo

## Deliverables

### 1. Main Script: `todo.py` (11KB)

- ✅ Executable Python 3 script (standard library only)
- ✅ Plain text Markdown storage format (`~/.openclaw/workspace/TODO.md`)
- ✅ Format: `- [ ] #ID Description #tags @assignee`
- ✅ Supports all required commands: add, list/ls, do, done, block, clean

### 2. Documentation: `README.md` (5.7KB)

- ✅ Installation instructions (symlink + alias methods)
- ✅ Complete usage examples
- ✅ Command reference table
- ✅ Workflow examples (human + agent)
- ✅ Grep integration examples
- ✅ Tips section (including shell quoting for tags)

### 3. Test Script: `test-commands.sh` (3.5KB)

- ✅ Automated test suite covering all commands
- ✅ Color-coded output for easy verification
- ✅ Backup/restore safety mechanism
- ✅ Tests pass successfully

## Implementation Details

### Storage Format

```markdown
- [ ] #1 Fix backup script #infra
- [>] #2 Analyze metrics @nemo #reporting
- [x] #3 Update docs (completed: 2026-02-27)
- [-] #4 Deploy changes [BLOCKED: Waiting for approval]
```

### Status States

- `[ ]` - Todo (not started)
- `[>]` - Doing (in progress)
- `[x]` - Done (completed)
- `[-]` - Blocked (cannot proceed)

### Commands Implemented

| Command                     | Functionality                                | Status |
| --------------------------- | -------------------------------------------- | ------ |
| `add <text>`                | Create task with auto-tag/assignee detection | ✅     |
| `list / ls`                 | List tasks with filtering                    | ✅     |
| `ls #tag`                   | Filter by tag                                | ✅     |
| `ls @user`                  | Filter by assignee                           | ✅     |
| `ls --status <state>`       | Filter by status                             | ✅     |
| `ls --all`                  | Show all including completed                 | ✅     |
| `do <id>`                   | Mark as in progress                          | ✅     |
| `do <id> --assignee <user>` | Mark in progress + assign                    | ✅     |
| `done <id>`                 | Mark as complete                             | ✅     |
| `done <id> <note>`          | Mark complete with note                      | ✅     |
| `block <id>`                | Mark as blocked                              | ✅     |
| `block <id> <reason>`       | Mark blocked with reason                     | ✅     |
| `clean`                     | Archive completed to DONE.md                 | ✅     |

## Key Features

### 1. Plain Text Storage

- Human-readable Markdown format
- Grep-friendly and version control friendly
- Manual editing supported
- No corruption risk (not binary)

### 2. Auto-Detection

- Tags: Automatically extracts `#tag` from descriptions
- Assignees: Automatically extracts `@user` from descriptions
- No need for separate flags

### 3. Filtering

- By tag: `todo ls '#urgent'` (note: shell requires quotes)
- By assignee: `todo ls @nemo`
- By status: `todo ls --status doing`
- Show all: `todo ls --all`

### 4. Archive System

- Completed tasks moved to `DONE.md`
- Keeps main TODO.md clean
- Timestamped archive sections
- Preserves completion dates

## Testing Results

All tests passed successfully:

- ✅ Task creation with tags and assignees
- ✅ Status transitions (todo → doing → done/blocked)
- ✅ Filtering by tag, assignee, and status
- ✅ Archive functionality
- ✅ ID auto-increment after archiving
- ✅ File format verification

## Known Considerations

### Shell Quoting

Tags must be quoted in shell commands because `#` starts comments:

```bash
todo ls '#infra'   # Correct
todo ls #infra     # Wrong - treated as comment
```

### ID Reuse After Archiving

Task IDs may be reused after archiving completed tasks. This is by design to keep IDs small and manageable.

### No Dependencies

Uses only Python 3 standard library (argparse, re, pathlib, datetime, os).

## Installation Example

```bash
# Create symlink (recommended)
ln -s ~/projects/todo-tool/todo.py /usr/local/bin/todo

# Or add alias to ~/.bashrc
echo "alias todo='python3 ~/projects/todo-tool/todo.py'" >> ~/.bashrc
echo "alias t='todo'" >> ~/.bashrc
source ~/.bashrc

# Verify
todo --help
```

## Files Created

```
projects/todo-tool/
├── PRD.md                 (2.8KB - requirements doc)
├── DESIGN.md              (3.0KB - technical design)
├── todo.py                (11KB - main script)
├── README.md              (5.7KB - user documentation)
├── test-commands.sh       (3.5KB - test suite)
└── PROJECT-SUMMARY.md     (this file)

~/.openclaw/workspace/
├── TODO.md                (active tasks)
└── DONE.md                (archived tasks)
```

## Example Usage Session

```bash
# Add tasks
$ todo add "Fix backup script #infra @ops"
✓ Added task #1

$ todo add "Review metrics #reporting @nemo"
✓ Added task #2

# List pending
$ todo ls
☐ #  1 Fix backup script #infra @ops
☐ #  2 Review metrics #reporting @nemo

# Start working
$ todo do 1
▶ Task #1 now in progress

# Complete with note
$ todo done 1 "Fixed and deployed"
✓ Task #1 completed

# Archive
$ todo clean
✓ Archived 1 completed task(s) to /home/ubuntu/.openclaw/workspace/DONE.md
```

## Success Criteria Met

✅ **Plain text format** - Markdown with checkboxes  
✅ **Storage location** - `~/.openclaw/workspace/TODO.md`  
✅ **Format spec** - `- [ ] #ID Description #tags @assignee`  
✅ **Grep-friendly** - Human-readable text format  
✅ **Python 3 stdlib** - No external dependencies  
✅ **All commands** - add, list, do, done, block, clean  
✅ **Documentation** - Complete README with examples  
✅ **Tests** - Working test suite  
✅ **Executable** - Properly set permissions

## Ready for Use

The tool is production-ready and can be immediately installed via symlink or alias. No further development needed for core functionality.
