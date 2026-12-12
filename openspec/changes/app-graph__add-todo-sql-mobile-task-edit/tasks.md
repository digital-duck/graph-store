# Tasks

## 1. API client

- [ ] 1.1 Add `updateTask(id, changes)` (PATCH `/tasks/{id}`) and `q`/`status` parameters to the personal list call in `mobile/src/api.ts`; verify with Jest that only the given fields are sent, `due_date: null` is sent to clear it, 404 and 422 surface as typed errors
- [ ] 1.2 Add the priority names (High, Normal, Low) and status names in one module; verify a test covers the mapping both ways

## 2. Edit screen

- [ ] 2.1 Add the `task/[id]` route with fields for title, description, status, priority and due date, Save and Cancel; verify a screen test opens it from the list with the task's values filled in
- [ ] 2.2 Send only changed fields on Save; verify tests for: a title-only edit keeps an in-progress status, clearing the due date, blank title blocked, a server error keeps the typed text, 404 closes the screen and removes the task
- [ ] 2.3 Confirm the date picker works in Expo Go SDK 58 and add it with a Clear action; verify on the phone, or switch to a validated text field if it does not load (record which in design.md)

## 3. List: search, filter, display

- [ ] 3.1 Add the search box (debounced) and status filter, with done hidden unless the switch is on or Done is chosen; verify tests for each scenario in the spec, including "nothing matches"
- [ ] 3.2 Show priority and due date in each row and mark overdue for unfinished tasks only; verify tests with a fixed date for overdue, done-and-past, and no due date
- [ ] 3.3 Update `blueprint/mobile/app.graph.yaml` with the screen and the `PATCH /tasks/{id}` contract; verify `appgraph validate apps/todo-sql/blueprint/main.graph.yaml` passes

## 4. Checks

- [ ] 4.1 Run `npm test` and `npm run build` in `apps/todo-sql/mobile`; verify both pass
- [ ] 4.2 Update `apps/todo-sql/mobile/README.md` (test table rows for edit, search, filter) and the roadmap in `docs/DEV/readme-todo-sql.md` §2.8; verify the documented steps match the app
- [ ] 4.3 Run the backend and the app on the Samsung phone: edit each field, clear a due date, search, filter, show done, edit a task deleted on the web; verify each behaves as the spec says

## Workflow follow-up

- Archive the change after the phone check passes.
