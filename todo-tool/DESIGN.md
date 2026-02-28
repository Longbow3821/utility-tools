# Technical Design: OpenClaw CLI Todo Tool (claw-do)

## 1. Architecture

**Type:** Stateless CLI Utility
**Language:** Python 3 (standard library only)
**Storage:** Single JSON file (`~/.openclaw/workspace/todo.json`)

### Why JSON over Markdown/Text?

While Markdown is readable, JSON is:

1.  **Machine-Parsable:** Zero ambiguity for agents reading/writing status.
2.  **Extensible:** Easy to add fields (e.g., `assignee`, `result_path`) without breaking parsers.
3.  **Atomic:** We can load/save the whole state safely.

## 2. Data Structure (`todo.json`)

The storage file will contain a list of task objects.

```json
[
  {
    "id": 1,
    "status": "todo", // todo, doing, done, blocked
    "text": "Review backup logs",
    "tags": ["infra", "urgent"],
    "created_at": "2026-02-27T09:00:00",
    "completed_at": null,
    "assignee": "nemo", // optional: nemo, sub-agent, human
    "context": "logs/error.log" // optional: file path or link
  }
]
```

## 3. Core Components

### 3.1. `TodoManager` Class

Responsible for all file I/O and logic.

- `load()`: Reads JSON. Handles missing file (creates empty list).
- `save()`: Writes JSON (atomic write pattern: write to temp -> rename).
- `add(text, tags)`: Generates next ID (max(ids) + 1).
- `update(id, status, ...)`: Modifies task state.
- `list(filter)`: Returns filtered tasks.

### 3.2. CLI Interface (`argparse`)

Standard Python `argparse` for command handling.

| Command           | Action                                                             |
| :---------------- | :----------------------------------------------------------------- |
| `todo add "Task"` | Creates task. Detects tags (e.g., `#tag`) automatically from text. |
| `todo ls`         | Lists all _pending_ (todo/doing) tasks. Formats as a neat table.   |
| `todo ls --all`   | Lists everything including closed.                                 |
| `todo do <id>`    | Sets status to `doing`. Optional: `--assignee <name>`.             |
| `todo done <id>`  | Sets status to `done`. Sets `completed_at`.                        |
| `todo rm <id>`    | Deletes task (soft delete? No, minimal = hard delete for now).     |

### 3.3. Output Format (Human & Agent Friendly)

The `ls` command must output text that is easy for both humans to read and agents to parse via regex if they don't want to load the JSON directly.

**Format:**
`[ID] [STATUS] Description (@assignee) #tags`

**Example:**

```text
[1]  [TODO]  Fix backup script #infra
[2]  [DOING] Analyze weekly metrics (@nemo) #reporting
[3]  [DONE]  Update documentation
```

## 4. Implementation Plan (Minimal Viable Tool)

1.  **Setup:** Create `projects/todo-tool/todo.py`.
2.  **Core:** Implement `load_tasks`, `save_tasks`, `get_next_id`.
3.  **Commands:** Implement `add`, `list`, `do`, `done`.
4.  **Alias:** Add `alias t="python3 ~/projects/todo-tool/todo.py"` to `.bashrc`.

## 5. Future Extensibility (Not v1)

- **Priorities:** `!high`, `!low`.
- **Sub-tasks:** Parent/Child IDs.
- **Due Dates:** `due:2026-03-01`.
- **Hooks:** Auto-git commit on change? (Maybe later).

## 6. Constraints Checklist

- [x] CLI-only (argparse).
- [x] File-based (JSON).
- [x] Stateless (Load -> Act -> Save -> Exit).
- [x] Simple (No complex dependencies).
