# Notes Feature Enhancement for claw-do

## Summary

Enhanced the `claw-do` todo tool to support detailed notes/context while maintaining a clean, clutter-free list view.

## What Changed

### 1. New `notes` Command

```bash
todo notes <id> "Detailed context here"
```

- Add or update notes for any task
- Supports multi-line content using `\n` separators
- Example: `todo notes 1 "Context: New config\nDependencies: PR #456\nRisk: Downtime"`

### 2. New `show` Command

```bash
todo show <id>
```

- Display full task details including notes
- Mobile-friendly vertical layout
- Shows: status, description, tags, assignee, completion date, and notes

### 3. Enhanced `block` Command

```bash
todo block <id> "Reason for blocking"
```

- Now auto-adds blocker details to the notes section
- Format: "Blocked: <reason>" appended to notes
- Maintains both inline `[BLOCKED: ...]` and detailed notes

### 4. Storage Format

Tasks with notes are stored as:

```markdown
- [ ] #1 Brief description #tags @assignee
      Notes: First line of notes
      Second line of notes
      Third line of notes
```

**Format Details:**

- First notes line: 4 spaces + "Notes: " + content
- Continuation lines: 11 spaces + content
- Clean parsing with indentation-based structure
- Backwards compatible: tasks without notes work perfectly

### 5. List View Unchanged

```bash
$ todo ls
☐ #  1 Brief description here #tag
☐ #  2 Another task #urgent
```

- **Only shows brief descriptions**
- **No notes clutter**
- Keeps lists clean and scannable

## Code Changes

### Modified Files

1. **`todo.py`**
   - Added `notes` field to `Task` class
   - New `to_lines()` method for multi-line output
   - Enhanced `load()` to parse indented notes
   - Modified `save()` to use `to_lines()`
   - New `add_notes()` method
   - New `show()` method for detailed view
   - Enhanced `block()` to auto-add blocker to notes
   - Added CLI parsers for `notes` and `show` commands

2. **`README.md`**
   - Added notes feature to features list
   - New section: "Add Notes and Context"
   - New section: "List vs Detail View" with examples
   - Updated storage format examples
   - Updated command reference table
   - Enhanced tips section with notes examples

3. **New Files**
   - `test_notes.sh` - Comprehensive test script
   - `NOTES_FEATURE.md` - This documentation

## Testing

### Manual Tests Performed

```bash
# 1. Add task with notes
todo add "Deploy RAG improvements #infra"
todo notes 3 "Context: New vector search config\nDependencies: XX approval\nRisk: Gateway restart"

# 2. Verify show displays notes properly
todo show 3
# ✓ Shows multi-line notes with proper formatting

# 3. Verify list doesn't show notes
todo ls
# ✓ Shows only brief description, no notes clutter

# 4. Test block command enhancement
todo add "Test task #test"
todo block 4 "Waiting for API key"
todo show 4
# ✓ Notes section includes "Blocked: Waiting for API key"

# 5. Verify backwards compatibility
todo show 1  # Existing task without notes
# ✓ Displays correctly, no notes section
```

### Test Script

Run `./test_notes.sh` to execute all test cases.

## Backwards Compatibility

✅ **Fully backwards compatible**

- Existing tasks without notes load and display correctly
- Old TODO.md format still works
- No breaking changes to existing commands
- Notes field is optional

## Mobile-Friendly Design

The `show` command uses vertical layout optimized for mobile viewing:

```
============================================================
☐ Task #1
============================================================

Description:
  Brief task description

Status: TODO
Tags: #tag1, #tag2
Assignee: @user

Notes:
  Line 1 of detailed context
  Line 2 of dependencies
  Line 3 of risks
============================================================
```

## Usage Examples

### Quick Capture + Context Later

```bash
# Quick add during meeting
todo add "Follow up on vendor contract #legal"

# Add context when you have time
todo notes 5 "Vendor: Acme Corp\nContact: john@acme.com\nDeadline: 2026-03-15\nAction: Review pricing terms"
```

### Project Planning

```bash
todo add "Implement RAG v2 #infra @ops"
todo notes 6 "Requirements:\n- 10x faster search\n- Support 100k docs\n- <100ms p95 latency\n\nDependencies:\n- Vector DB upgrade\n- Index rebuild\n\nRisks:\n- 4hr downtime for migration"
```

### Blocking with Context

```bash
todo block 7 "Waiting for legal approval"
# Auto-adds "Blocked: Waiting for legal approval" to notes

# Later, add more context
todo notes 7 "Update from legal: Review ETA 2 weeks\nContact: legal@company.com\nDocuments submitted: 2026-02-27"
```

## Design Decisions

### Why Indented Format?

- Clean visual separation in plain text
- Easy to parse programmatically
- Grep-friendly (can search for "Notes:" lines)
- Backwards compatible (blank lines ignored)

### Why `\n` for Newlines?

- Shell-friendly (one command, multi-line content)
- Easy to type in CLI
- Automatic conversion to real newlines in storage/display
- Alternative: use quotes and real newlines work too

### Why Separate `show` Command?

- Keeps `list` clean and fast (no parsing overhead)
- Mobile-optimized detail view
- Clear mental model: list = scan, show = drill down
- Follows Unix philosophy: do one thing well

## Future Enhancements

Potential additions (not implemented):

- Edit notes in $EDITOR
- Notes versioning/history
- Search within notes: `todo search "keyword"`
- Notes templates: `todo notes --template incident 1`
- Attachments: `todo attach 1 file.pdf`

## Integration Points

### For Agents

```python
# Parse TODO.md programmatically
with open(TODO_FILE) as f:
    lines = f.readlines()
    for i, line in enumerate(lines):
        if line.startswith('- ['):
            task_line = line
            if i+1 < len(lines) and lines[i+1].strip().startswith('Notes:'):
                notes_line = lines[i+1]
                # Parse notes...
```

### For Scripts

```bash
# Find tasks with notes
rg 'Notes:' ~/.openclaw/workspace/TODO.md

# Find specific content in notes
rg -A 2 'Notes:.*dependency' ~/.openclaw/workspace/TODO.md
```

## Success Criteria

✅ All requirements met:

1. ✅ `notes` command works with multi-line content
2. ✅ Storage format uses indentation (4 spaces + 11 spaces)
3. ✅ List view shows only brief descriptions
4. ✅ Detail view shows full context in mobile-friendly format
5. ✅ Block command auto-adds blocker details to notes
6. ✅ Backwards compatible with existing tasks
7. ✅ README updated with comprehensive examples

---

**Implementation Date:** 2026-02-27  
**Implemented By:** Nemo (sub-agent coder-todo-enhance)  
**Status:** ✅ Complete and tested
