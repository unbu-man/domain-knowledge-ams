# Schedule development and critical path

[Project Management index](README.md) · Week 5, pp. 2–16

Define the activities, determine their sequence, estimate effort and duration, and adjust the schedule for constraints. Effort measures labor. Duration measures elapsed working time. A milestone marks an event, such as sponsor acceptance.

| Dependency | Meaning for successor B |
| --- | --- |
| Finish-to-start (FS) | B waits for A to finish before starting |
| Start-to-start (SS) | B waits for A to start before starting |
| Finish-to-finish (FF) | B waits for A to finish before finishing |
| Start-to-finish (SF) | B waits for A to start before finishing |

An activity-on-arrow diagram puts activities on arrows. A precedence diagram puts activities in nodes. A Gantt chart displays activities along a calendar and helps compare planned with actual dates.

## Worked schedule · inventory audit prototype

All dependencies in this example are finish-to-start with no lag. Each task has the resources it needs. Day 0 is the start boundary.

| ID | Activity | Predecessor | Duration | Earliest start | Earliest finish |
| --- | --- | --- | ---: | ---: | ---: |
| A | Confirm requirements | — | 2 days | 0 | 2 |
| B | Build zone counting form | A | 4 days | 2 | 6 |
| C | Build export | A | 3 days | 2 | 5 |
| D | Run end-to-end test | B, C | 2 days | 6 | 8 |
| E | Get pilot sign-off | D | 1 day | 8 | 9 |

For each task, earliest start is the maximum earliest finish among its predecessors. Earliest finish is earliest start plus duration. The longest path is **A → B → D → E**, which gives an earliest project finish at day **9**. C has one day of float under these assumptions. Use the critical path to explain which delays would move the finish date.

The Week 5 network on p. 14 is a separate example. Its longest path is **B → E → H → J**, with a duration of **16 days**.

During execution, update actual dates and revised durations, compare them with the baseline, and record the expected effect of any schedule change.
