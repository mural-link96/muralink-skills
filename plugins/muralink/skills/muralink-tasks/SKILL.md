---
name: muralink-tasks
description: Plan and run design projects in Muralink Tasks. Use when the user wants to see the tasks, timeline or dependency graph, set up project phases and tasks, apply or save a task template, find, update, assign, schedule or link tasks, read or post task comments, attach links, or start, stop and report tracked time. Covers the Muralink task, phase, template, timer, comment and attachment tools.
---

# Muralink Tasks

These tools appear when the Muralink connection includes Tasks access. Read the `muralink` skill for finding the project.

## Show the tasks on their page

To show tasks, call `show_muralink_page` first with `page: "tasks"`, the `project_id` and the requested `task_view`. Use `timeline` for the schedule and dependency arrows, or `board` or `list` for the other views. Add `task_id` to open one task. Follow the core skill's closed-panel fallback. Use the read tools to answer quick questions such as what is due next.

## Start with a template question

When the user starts setting up a project's tasks, ask once: **"Would you like to start from a task template?"** Skip the question if they already chose. Read-only lookups can go ahead meanwhile.

- `list_task_templates` shows built-in and saved templates. Show the phases and task counts of the likely ones, let the user pick phases, and check the project's existing phases first so nothing is duplicated.
- `apply_task_template` adds only the agreed phases. A saved template needs a `start_date`.
- `save_task_template` saves the current project's structure for reuse.
- Applying a template needs the project owner.

## Find and read

- `list_task_projects` lists projects with Tasks; `list_task_phases` its phases; `list_task_members` who can be assigned.
- `list_project_tasks` filters by text, status, priority, phase, assignee, due date and overdue. `get_project_task` reads one task with its subtasks and dependencies.
- Statuses are To do, In progress, In review and Done.

## Create and change

- `create_task_phase`, `rename_task_phase`; `create_project_task` with phase, priority, assignees, dates and notes the user gave; `update_project_task` for details and status; `move_project_task` to change phase or order.
- `schedule_project_task` sets dates and the tasks it waits on. Confirm which task must finish first. Report any `cascaded_task_ids`: other tasks whose dates moved as a result.
- For several changes at once, list what you will change, do it, then report what succeeded and anything that failed.

## Time, comments and attachments

- `start_task_timer` and `stop_task_timer` track time; check the current timer state before switching. `get_task_time` reports totals.
- `list_task_comments` reads comments; `create_task_comment` posts in the user's own words. Ask before posting text you wrote.
- Use `add_task_attachment_link` to attach a link and `list_task_attachments` to list them. For file uploads, show the task on the Tasks page as above.
- `list_task_activity` shows who changed what; use it to verify an update.

## Safe editing

- Pass the version from your latest read with every edit. On `VERSION_CONFLICT`, read again, check what changed, then retry.
- Reuse the same `request_id` only when retrying the same creation.
- Confirm the exact task, phase, attachment or template before `delete_project_task`, `delete_task_phase` (its tasks move to No phase), `remove_task_attachment` or `delete_task_template`. Deleting tasks and phases needs the project owner.
- To show the board, list or timeline, follow the Tasks page steps above.
