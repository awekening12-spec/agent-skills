---
name: long-task-progress
description: Report progress on a long or background task as a percent tied to checked artifacts, and say when you are stalled instead of moving the number.
---

# Long Task Progress with Evidence

## Define milestones from verifiable artifacts before you start

- List the milestones before work starts and tie each one to a concrete artifact such as a file, a measurement table, a rendered output or a test result.

- Give each milestone a fixed share of the total before you report any percent so later reports cannot move the goalposts.

- Tell the user the milestone list and what artifact proves each one before the first progress report.

- Freeze the milestone definitions for the task and announce any change to them before you use the new definition.

## Keep progress state in the workspace

- Write progress state to a file under the workspace and update it before you send a progress report.

- Never keep the only copy of progress state in temporary storage that a cleanup can delete.

- Record the milestone reached, the artifact that proves it and the time you checked it in that file.

- Read the state file back before you report so a stale or deleted copy cannot become a new percent.

## Report progress only from what you just checked

- Open the artifact for the milestone you claim before you send the percent and report only the milestones that artifact proves.

- Name the artifact and the time you checked it in every progress report so the user can verify the number.

- Keep the percent unchanged when no new artifact has appeared since the last report.

- Correct a wrong percent plainly in the same turn you learn it and do not repeat the wrong number.

## Say when you are stalled instead of moving the number

- Say you are stalled when the percent has not moved for the reporting interval and give the last activity time and what you were waiting on or checking.

- Do not raise the percent to fill a scheduled report when nothing verifiable has changed.

- Do not claim the agent is visibly working when the only evidence is a scheduled check with no new artifact.

- Retract a false alarm in the same turn you disprove it and name the measurement that disproved it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a milestone only report with no percent when the work does not split into even sized parts.

- Offer a longer reporting interval when checks keep finding nothing new so the user is not asked to watch an unchanged number.

- Use `muse.skill_search` to find `exhaustive_search` when the long task is a search in rounds and keep this skill for the progress reporting itself.
