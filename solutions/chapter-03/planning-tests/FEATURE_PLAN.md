# Owner filtering feature plan

As a team lead, I want to filter the task board by owner so I can focus on one teammate’s workload.

## Behavior and test design

| ID | Expected behavior | Proposed test and observation |
| --- | --- | --- |
| B-01 | Match the full stored owner name with exact case. | `test_list_tasks_can_filter_by_owner` returns Avery’s tasks for `Avery` and excludes other owners and case variants. |
| B-02 | A missing owner or an empty value selects All. | `test_missing_or_empty_owner_preserves_results` compares both forms with the same request omitting the owner filter. |
| B-03 | Owner, status, and priority filters intersect. | `test_owner_filter_composes_with_status_and_priority` includes one task matching all three and separate tasks that each miss one condition. Only the first appears. |
| B-04 | An unmatched owner shows the existing no-results message. | `test_unknown_owner_shows_no_results` checks the empty state for an unknown name and a whitespace-only value that matches no stored owner. |
| B-05 | Owner choices are distinct, sorted, and retain the current selection. | `test_owner_choices_are_distinct_sorted_and_selected` checks an All option, repeated stored names collapsed to one choice, and the chosen owner still selected after filtering. |
| B-06 | The existing ordering and filtered results otherwise hold, and summary counts remain global. | `test_owner_filter_preserves_global_counts_and_task_order` compares board-wide counts and checks that the filtered list follows the existing priority and creation order. |

## Approach and scope

- Read the optional query value alongside status and priority in `index` (`app/routes.py`). Pass it to `list_tasks` (`app/services.py`), which already applies the other query filters and sorts results. Add an owner condition when a value is supplied using the existing `Task.owner` field (`app/models.py`).
- Populate the owner options from stored names across the board. Exclude empty names so the empty option can represent All. Preserve the selected option in `app/templates/index.html` and keep `dashboard_counts` independent of the filter in `app/services.py`.
- Use the stored name as written. Name normalization, a separate owner model, database migrations, and changes to status updates or notes are outside this feature.

## Next chapter

Start with the tests for exact owner matching and combined filters. Confirm that they fail because the owner filter is missing. Add the smallest service change that makes them pass, then cover and complete the rest of the route and template behavior. Finish with the focused tests, the full suite, Ruff, and a review of the exercise diff.
