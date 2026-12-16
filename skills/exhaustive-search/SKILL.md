---
name: exhaustive-search
description: Search a category in rounds until coverage is accounted for, verify original release dates before calling finds recent or new, and report confirmed finds with counts and gaps without claiming completeness you have not earned.
---

# Exhaustive Search with Evidence

## Define coverage before you search

- List the coverage axes before you search, such as keywords, sources, people, date ranges and release states.

- Ask the user for the missing axis when the request turns on one, such as a name spelling or a date boundary, instead of guessing it.

- Set the date boundary on the original release date when the user asks for recent, new or latest items, and treat listing, streaming, re-release and compilation dates as separate fields.

- Treat a blocked or unreachable source as an unchecked gap, not as proof that nothing exists there.

## Keep a search ledger as you go

- Open a ledger file when the search will take more than one round, and record each keyword, source and person you checked with the result.

- Update the ledger after each round, and keep the counts in the ledger so a later round can build on them instead of repeating them.

- Keep completed items counted once even when you revisit them, and mark pending, failed and never started items separately.

## Verify each find before you present it

- Check the release state, series and date of each find in its own source before you label it as unreleased, new or part of a series.

- Record the original release date of each find separately from any re-release, compilation, streaming or listing date shown beside it.

- Exclude re-releases and compilations from a recent or new list unless the user asked for them, and label any you do include as a re-release with its original date.

- Filter by the verified original date before you rank by rating or popularity, so a high rating never substitutes for the date check.

- State the verified original date beside each item you present as recent or new, and drop or mark as unverified any item whose original date you could not confirm.

- Compare a find against at least one other source when its label decides whether it belongs in the answer.

- Correct a wrong label plainly in the same turn you learn it, and do not repeat the wrong label.

## Report confirmed finds with counts and gaps

- Give confirmed finds first, then the ledger counts, then the gaps you could not check.

- Report how many keywords, sources and people you checked, and name the sources that stayed blocked or unopened.

- Say what is still unknown instead of claiming you searched everything, and name the next axis you would check.

## Expand on a push instead of defending the list

- Treat a request to dig deeper as a new axis to open, not as a challenge to the list you already gave.

- Open the next keyword, source or person group on each push, and report what the new axis added.

- Stop only when a new axis adds nothing and you can name the axes you tried, and say that stopping point out loud.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to share a link, screenshot or post when a blocked source holds the only copy.

- Offer to watch for a release date or a new post when the item is unreleased and no date exists yet.

- Use `muse.skill_search` to find `wide_research` when the task splits into many independent inputs with one shared output schema, and keep this skill for one category searched in rounds.
