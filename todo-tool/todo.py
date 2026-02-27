#!/usr/bin/env python3
"""
claw-do: Lightweight CLI task manager for OpenClaw workspace
Storage: Plain text Markdown at ~/.openclaw/workspace/TODO.md
Format: - [ ] #ID Description #tags @assignee
"""

import argparse
import os
import re
import sys
from datetime import datetime
from pathlib import Path

TODO_FILE = Path.home() / ".openclaw" / "workspace" / "TODO.md"

# Status markers
STATUS_TODO = "[ ]"
STATUS_DOING = "[>]"
STATUS_DONE = "[x]"
STATUS_BLOCKED = "[-]"

class Task:
    """Represents a single task."""
    
    def __init__(self, id, status, description, tags=None, assignee=None, completed=None, notes=None):
        self.id = id
        self.status = status
        self.description = description
        self.tags = tags or []
        self.assignee = assignee
        self.completed = completed
        self.notes = notes  # Multi-line notes/context
    
    @staticmethod
    def parse_line(line):
        """Parse a task line from TODO.md"""
        # Match: - [X] #123 Description #tag1 #tag2 @assignee (completed: DATE)
        match = re.match(r'^- \[(.)\] #(\d+) (.+)$', line.strip())
        if not match:
            return None
        
        status_char = match.group(1)
        status_map = {' ': STATUS_TODO, '>': STATUS_DOING, 'x': STATUS_DONE, '-': STATUS_BLOCKED}
        status = status_map.get(status_char, STATUS_TODO)
        
        task_id = int(match.group(2))
        content = match.group(3)
        
        # Extract completed date if present
        completed = None
        completed_match = re.search(r'\(completed: ([^)]+)\)', content)
        if completed_match:
            completed = completed_match.group(1)
            content = content.replace(completed_match.group(0), '').strip()
        
        # Extract tags
        tags = re.findall(r'#(\w+)', content)
        
        # Extract assignee
        assignee = None
        assignee_match = re.search(r'@(\w+)', content)
        if assignee_match:
            assignee = assignee_match.group(1)
        
        # Get description (everything before metadata)
        description = content
        
        return Task(task_id, status, description, tags, assignee, completed)
    
    def to_line(self):
        """Convert task to TODO.md line format"""
        status_char = {STATUS_TODO: ' ', STATUS_DOING: '>', STATUS_DONE: 'x', STATUS_BLOCKED: '-'}[self.status]
        line = f"- [{status_char}] #{self.id} {self.description}"
        if self.completed:
            line += f" (completed: {self.completed})"
        return line
    
    def to_lines(self):
        """Convert task to TODO.md format including notes"""
        lines = [self.to_line()]
        if self.notes:
            # First line has "Notes: " prefix, subsequent lines are just indented
            note_lines = self.notes.split('\n')
            lines.append(f"    Notes: {note_lines[0]}")
            for note_line in note_lines[1:]:
                lines.append(f"           {note_line}")
        return lines


class TodoManager:
    """Manages all task operations."""
    
    def __init__(self):
        self.tasks = []
        self.load()
    
    def load(self):
        """Load tasks from TODO.md"""
        if not TODO_FILE.exists():
            TODO_FILE.parent.mkdir(parents=True, exist_ok=True)
            TODO_FILE.touch()
            return
        
        with open(TODO_FILE, 'r') as f:
            current_task = None
            for line in f:
                # Check if this is a notes line (indented with "Notes:")
                if line.startswith('    Notes: ') and current_task:
                    notes_content = line.strip().replace('Notes: ', '', 1)
                    current_task.notes = notes_content
                # Check if this is a continuation of notes (more indented)
                elif line.startswith('           ') and current_task and current_task.notes:
                    continuation = line.strip()
                    current_task.notes += '\n' + continuation
                else:
                    # Try to parse as a new task line
                    task = Task.parse_line(line)
                    if task:
                        current_task = task
                        self.tasks.append(task)
    
    def save(self):
        """Save tasks to TODO.md"""
        # Sort by ID
        self.tasks.sort(key=lambda t: t.id)
        
        with open(TODO_FILE, 'w') as f:
            for task in self.tasks:
                for line in task.to_lines():
                    f.write(line + '\n')
    
    def next_id(self):
        """Get next available task ID"""
        if not self.tasks:
            return 1
        return max(t.id for t in self.tasks) + 1
    
    def find(self, task_id):
        """Find task by ID"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def add(self, description, assignee=None):
        """Add a new task"""
        task_id = self.next_id()
        
        # Extract tags from description
        tags = re.findall(r'#(\w+)', description)
        
        # Extract assignee if not provided
        if not assignee:
            assignee_match = re.search(r'@(\w+)', description)
            if assignee_match:
                assignee = assignee_match.group(1)
        
        task = Task(task_id, STATUS_TODO, description, tags, assignee)
        self.tasks.append(task)
        self.save()
        
        print(f"✓ Added task #{task_id}")
        return task
    
    def list_tasks(self, status_filter=None, tag_filter=None, assignee_filter=None, show_all=False):
        """List tasks with optional filters"""
        filtered = self.tasks
        
        # Filter by status
        if not show_all:
            filtered = [t for t in filtered if t.status in [STATUS_TODO, STATUS_DOING, STATUS_BLOCKED]]
        
        if status_filter:
            filtered = [t for t in filtered if t.status == status_filter]
        
        if tag_filter:
            filtered = [t for t in filtered if tag_filter in t.tags]
        
        if assignee_filter:
            filtered = [t for t in filtered if t.assignee == assignee_filter]
        
        if not filtered:
            print("No tasks found.")
            return
        
        # Print tasks
        for task in sorted(filtered, key=lambda t: t.id):
            status_icon = {'[ ]': '☐', '[>]': '▶', '[x]': '✓', '[-]': '✗'}[task.status]
            print(f"{status_icon} #{task.id:3d} {task.description}")
    
    def do(self, task_id, assignee=None):
        """Mark task as in progress"""
        task = self.find(task_id)
        if not task:
            print(f"✗ Task #{task_id} not found")
            return False
        
        task.status = STATUS_DOING
        if assignee:
            # Update assignee in description if present, else append
            if task.assignee:
                task.description = re.sub(r'@\w+', f'@{assignee}', task.description)
            else:
                task.description += f' @{assignee}'
            task.assignee = assignee
        
        self.save()
        print(f"▶ Task #{task_id} now in progress")
        return True
    
    def done(self, task_id, note=None):
        """Mark task as complete"""
        task = self.find(task_id)
        if not task:
            print(f"✗ Task #{task_id} not found")
            return False
        
        task.status = STATUS_DONE
        task.completed = datetime.now().strftime('%Y-%m-%d')
        
        if note:
            task.description += f" — {note}"
        
        self.save()
        print(f"✓ Task #{task_id} completed")
        return True
    
    def block(self, task_id, reason=None):
        """Mark task as blocked"""
        task = self.find(task_id)
        if not task:
            print(f"✗ Task #{task_id} not found")
            return False
        
        task.status = STATUS_BLOCKED
        
        if reason:
            task.description += f" [BLOCKED: {reason}]"
            # Auto-add blocker details to notes
            blocker_note = f"Blocked: {reason}"
            if task.notes:
                task.notes = f"{task.notes}\n{blocker_note}"
            else:
                task.notes = blocker_note
        
        self.save()
        print(f"✗ Task #{task_id} blocked")
        return True
    
    def add_notes(self, task_id, notes_text):
        """Add or update notes for a task"""
        task = self.find(task_id)
        if not task:
            print(f"✗ Task #{task_id} not found")
            return False
        
        # Convert literal \n to actual newlines
        task.notes = notes_text.replace('\\n', '\n')
        self.save()
        print(f"✓ Added notes to task #{task_id}")
        return True
    
    def show(self, task_id):
        """Show full task details including notes"""
        task = self.find(task_id)
        if not task:
            print(f"✗ Task #{task_id} not found")
            return False
        
        # Status icon
        status_icon = {'[ ]': '☐', '[>]': '▶', '[x]': '✓', '[-]': '✗'}[task.status]
        status_text = {'[ ]': 'TODO', '[>]': 'DOING', '[x]': 'DONE', '[-]': 'BLOCKED'}[task.status]
        
        # Header
        print(f"\n{'='*60}")
        print(f"{status_icon} Task #{task.id}")
        print(f"{'='*60}")
        
        # Description
        print(f"\nDescription:")
        print(f"  {task.description}")
        
        # Status
        print(f"\nStatus: {status_text}")
        
        # Tags
        if task.tags:
            print(f"Tags: {', '.join('#' + t for t in task.tags)}")
        
        # Assignee
        if task.assignee:
            print(f"Assignee: @{task.assignee}")
        
        # Completed
        if task.completed:
            print(f"Completed: {task.completed}")
        
        # Notes
        if task.notes:
            print(f"\nNotes:")
            # Handle multi-line notes with proper formatting
            for line in task.notes.split('\n'):
                print(f"  {line}")
        
        print(f"{'='*60}\n")
        return True
    
    def clean(self):
        """Archive completed tasks"""
        done_tasks = [t for t in self.tasks if t.status == STATUS_DONE]
        
        if not done_tasks:
            print("No completed tasks to archive.")
            return
        
        # Archive to DONE.md
        archive_file = TODO_FILE.parent / "DONE.md"
        
        with open(archive_file, 'a') as f:
            f.write(f"\n# Archived {datetime.now().strftime('%Y-%m-%d')}\n")
            for task in done_tasks:
                f.write(task.to_line() + '\n')
        
        # Remove from active list
        self.tasks = [t for t in self.tasks if t.status != STATUS_DONE]
        self.save()
        
        print(f"✓ Archived {len(done_tasks)} completed task(s) to {archive_file}")


def main():
    parser = argparse.ArgumentParser(
        description='claw-do: Lightweight CLI task manager',
        epilog='Examples:\n'
               '  todo add "Fix backup script #infra @nemo"\n'
               '  todo list\n'
               '  todo ls #infra\n'
               '  todo do 1\n'
               '  todo done 1 "Fixed and tested"\n'
               '  todo notes 1 "Detailed context, dependencies, etc."\n'
               '  todo show 1\n'
               '  todo clean\n',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # add
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('description', nargs='+', help='Task description')
    add_parser.add_argument('--assignee', '-a', help='Assign to user')
    
    # list / ls
    list_parser = subparsers.add_parser('list', aliases=['ls'], help='List tasks')
    list_parser.add_argument('filter', nargs='?', help='Filter by #tag or @assignee')
    list_parser.add_argument('--all', action='store_true', help='Show all tasks including completed')
    list_parser.add_argument('--status', choices=['todo', 'doing', 'done', 'blocked'], help='Filter by status')
    
    # do
    do_parser = subparsers.add_parser('do', help='Mark task as in progress')
    do_parser.add_argument('id', type=int, help='Task ID')
    do_parser.add_argument('--assignee', '-a', help='Assign to user')
    
    # done
    done_parser = subparsers.add_parser('done', help='Mark task as complete')
    done_parser.add_argument('id', type=int, help='Task ID')
    done_parser.add_argument('note', nargs='*', help='Optional completion note')
    
    # block
    block_parser = subparsers.add_parser('block', help='Mark task as blocked')
    block_parser.add_argument('id', type=int, help='Task ID')
    block_parser.add_argument('reason', nargs='*', help='Reason for blocking')
    
    # clean
    clean_parser = subparsers.add_parser('clean', help='Archive completed tasks')
    
    # notes
    notes_parser = subparsers.add_parser('notes', help='Add or update notes for a task')
    notes_parser.add_argument('id', type=int, help='Task ID')
    notes_parser.add_argument('text', nargs='+', help='Notes text (can be multi-line)')
    
    # show
    show_parser = subparsers.add_parser('show', help='Show full task details')
    show_parser.add_argument('id', type=int, help='Task ID')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    manager = TodoManager()
    
    if args.command == 'add':
        description = ' '.join(args.description)
        manager.add(description, args.assignee)
    
    elif args.command in ['list', 'ls']:
        tag_filter = None
        assignee_filter = None
        
        if args.filter:
            if args.filter.startswith('#'):
                tag_filter = args.filter[1:]
            elif args.filter.startswith('@'):
                assignee_filter = args.filter[1:]
        
        status_map = {
            'todo': STATUS_TODO,
            'doing': STATUS_DOING,
            'done': STATUS_DONE,
            'blocked': STATUS_BLOCKED
        }
        status_filter = status_map.get(args.status) if args.status else None
        
        manager.list_tasks(status_filter, tag_filter, assignee_filter, args.all)
    
    elif args.command == 'do':
        manager.do(args.id, args.assignee)
    
    elif args.command == 'done':
        note = ' '.join(args.note) if args.note else None
        manager.done(args.id, note)
    
    elif args.command == 'block':
        reason = ' '.join(args.reason) if args.reason else None
        manager.block(args.id, reason)
    
    elif args.command == 'clean':
        manager.clean()
    
    elif args.command == 'notes':
        notes_text = ' '.join(args.text)
        manager.add_notes(args.id, notes_text)
    
    elif args.command == 'show':
        manager.show(args.id)


if __name__ == '__main__':
    main()
