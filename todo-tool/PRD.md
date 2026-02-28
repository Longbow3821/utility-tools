# Product Requirements Document: OpenClaw CLI Todo Tool (claw-do)

## 1. Overview

**Name:** `claw-do` (or just `todo`)
**Goal:** A lightweight, file-backed CLI task manager optimized for Human-AI collaboration in the OpenClaw workspace.
**Primary Users:**

- **XX (Human):** Adds high-level goals, reviews progress.
- **Nemo (AI CEO):** Breaks down goals into tasks, assigns to sub-agents, updates status.
- **Sub-agents:** Read their specific tasks, mark completion.

## 2. core Philosophy

- **Text-First:** The database is just a file (e.g., `TODO.md` or `tasks.jsonl`). If the tool breaks, you can still read/edit the file manually.
- **grep-friendly:** Output should be easily pipeable to other tools.
- **State-Simple:** Minimal states: `TODO`, `DOING`, `DONE`, `BLOCKED`.
- **Context-Aware:** Support for tagging or project grouping (e.g., `@infra`, `@research`).

## 3. User Stories

1. **Quick Capture:** As XX, I want to quickly add a thought without context switching (e.g., `todo add "Fix the backup script"`).
2. **Delegation:** As Nemo, I want to list tasks tagged `@urgent` and spawn sub-agents to handle them.
3. **Status Update:** As a sub-agent, I want to mark task #42 as `DONE` and append a result summary.
4. **Review:** As XX, I want to see what was completed "today" or "this week".

## 4. Functional Requirements

### 4.1. Data Model

- **ID:** Short, unique, auto-incrementing integer (e.g., 1, 2, 3).
- **Status:** `[ ]` (Todo), `[>]` (Doing), `[x]` (Done), `[-]` (Blocked/Cancelled).
- **Description:** Text content.
- **Tags/Context:** `#project`, `@assignee`.
- **Timestamps:** Created, Updated, Completed.
- **Result/Link:** Optional link to a file or output (useful for sub-agent deliverables).

### 4.2. CLI Commands

- `todo list` (ls): List pending tasks. Supports filtering (e.g., `todo ls @infra`).
- `todo add <text>`: Create a new task. Auto-detects tags.
- `todo do <id> [assignee]`: Mark as DOING. Optional assignee.
- `todo done <id> [note]`: Mark as DONE. Optional result note.
- `todo block <id> [reason]`: Mark as BLOCKED.
- `todo edit <id>`: Open in $EDITOR or replace text.
- `todo clean`: Archive completed tasks to `done.txt` or similar (keep main list clean).

### 4.3. Integration

- **Shell Alias:** `t` -> `todo`
- **Agent Context:** The `todo list` output should be compact enough to fit in the agent's system prompt or "context" file if needed.

## 5. Non-Functional Requirements

- **Performance:** Instant startup (<50ms). Python or Go preferred. Python is easier for Nemo to maintain/modify on the fly.
- **Storage:** Human-readable text file (Markdown or JSONL) in `~/.openclaw/workspace/todo.db`.
- **Installation:** Single script installation.

## 6. Success Metrics

- XX uses it daily instead of mental notes.
- Sub-agents successfully update their own task status without hallucinating IDs.
