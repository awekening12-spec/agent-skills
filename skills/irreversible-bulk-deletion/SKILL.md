---
name: irreversible-bulk-deletion
description: Delete files, mail or records in bulk only after reconciling exact counts, ownership, exclusions and trash contents, and use it whenever a cleanup moves many items to trash or permanently deletes them, except personal-information forgetting, which belongs to the forget skill.
---

# Irreversible Bulk Deletion

## Stay inside the boundary

- Do not use this skill to forget personal information. When the user asks Muse to forget, erase or remove personal information about a subject, stop and follow the `forget` skill instead, including its rules against sending approved cleanup targets to recoverable trash and against copying the subject into a new memory, file or report.

- Apply this skill only to bulk cleanup of files, mail or records where the goal is storage or clutter removal, not forgetting. Its trash, export and archive steps never override the `forget` skill.

## Reconcile the scope before deleting anything

- Count the full candidate set before you delete. Report the count and size by category, account and location, and name the source you counted from.

- Separate items the user owns from items shared with the user. Count only owned items toward space you expect to free, and say plainly when deleting a shared item frees nothing.

- Write down every exclusion the user named, such as folders, labels, date ranges or sent items. Check the candidate set against that exclusion list before the first deletion.

- Treat a short instruction to delete everything as a scope to confirm, not as a literal set. Show the counted categories and the exclusions, and get approval for that named set before permanent deletion.

## Separate moving to trash from permanent deletion

- Treat moving items to trash and emptying trash as two different actions with two different approvals. Never let approval for the first silently cover the second.

- Inventory what is already in trash before you empty it. Report its count and categories separately, because emptying trash permanently deletes those older items too, including any that fall inside an exclusion.

- Stop and ask when trash already holds items the user told you to keep. Emptying it would delete protected items that this cleanup never selected.

- Prefer the reversible step first when the goal allows it and the cleanup is not forget-governed. Move to trash, verify the result, and only then ask about permanent deletion with fresh counts.

## Delete in counted batches and handle limits

- Delete in batches you can count, and record how many succeeded, how many failed and how many remain after each batch. Never report a batch as done from the request alone.

- Read the actual error when a batch fails on permission or quota. Say which limit stopped it, how much is already done and what route remains, instead of retrying the same call.

- Recount before resuming after a permission change, quota reset or route change. The remaining set may differ from the set you started with.

## Prove the result with the same numbers

- Recount the same categories you counted at the start. Report before and after counts side by side for every category, including exclusions and trash.

- Reconcile any difference you cannot explain. Name the exact count that changed outside the approved scope, or say the origin is unclear, in the same report that claims completion.

- Report the measured end state, such as remaining count and storage used, from a fresh read. Do not claim space was freed from the size of items you attempted to delete.

- Disclose every miss in the completion report itself. A later correction does not repair a completion claim that hid collateral loss.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Export or archive a category before permanent deletion when the user is unsure and the cleanup is not forget-governed, and count the archive against the source set before deleting the originals. Never export or archive material the user asked Muse to forget.

- Shrink the first batch to one category when ownership or exclusions are unclear, prove the counts on that batch, and then widen the scope with the user.
