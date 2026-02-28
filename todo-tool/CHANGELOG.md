# Changelog - claw-do

## [2.0.0] - 2026-02-27

### Added

- **Notes Support**: Add detailed context to any task with `todo notes <id> "text"`
- **Show Command**: New `todo show <id>` displays full task details with notes
- **Multi-line Notes**: Support for multi-line content using `\n` separators
- **Auto-block Notes**: `todo block` now automatically adds blocker details to notes
- **Mobile-Friendly Display**: Vertical layout optimized for mobile viewing in `show` command

### Changed

- **Storage Format**: Tasks with notes now use indented format under task line
- **Block Command**: Enhanced to append blocker reason to notes section
- **List View**: Unchanged - still shows only brief descriptions (design goal)

### Technical Details

- Notes stored with 4-space indentation + "Notes: " prefix
- Continuation lines use 11-space indentation
- Backwards compatible: tasks without notes work as before
- No breaking changes to existing commands

### Files Modified

- `todo.py` - Core implementation (Task class, TodoManager methods, CLI)
- `README.md` - Updated documentation with examples

### Files Added

- `NOTES_FEATURE.md` - Feature documentation
- `test_notes.sh` - Test script
- `CHANGELOG.md` - This file

### Breaking Changes

None - fully backwards compatible.

---

## [1.0.0] - 2026-02-26

### Added

- Initial release
- Basic task management (add, list, do, done, block)
- Plain text Markdown storage
- Tag and assignee support
- Status tracking
- Archive functionality
