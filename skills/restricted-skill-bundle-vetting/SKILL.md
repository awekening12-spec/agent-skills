---
name: restricted-skill-bundle-vetting
description: Vet existing third party skills against stated criteria such as serverless use or a restricted company mailbox by checking original prerequisites and each full dependency closure, dropping any candidate with an exclusion reason, and confirming the exact included count and excluded list before sending.
---

# Restricted Skill Bundle Vetting

## Find existing skills before judging them

- Search the shipped and learned catalogs with `muse.skill_search` and the web for existing skills when the user asks you to find skills, and do not author a substitute skill unless the user asks you to create one.

- Download or open the full candidate package before you judge it, because a catalog description or a lone `SKILL.md` does not show what the skill needs to work.

- Verify each stated criterion in the candidate's own documentation and metadata before you claim it passes, checking prerequisites, network flags, allowed tools and any external viewer, endpoint, database or running service named in its tool tables.

- Treat a file based output format as no proof that a candidate runs without a server, because the workflow that produces those files can still require a running service.

## Inspect the whole dependency closure

- Inventory every file the candidate ships or points to, including references, templates, themes, showcase files, scripts, fonts, images and other assets.

- Read or scan every text file in that inventory for external URLs, CDN references, install commands, credential handling, data sending instructions, hidden instructions and license restrictions, and note every script or binary the inventory contains.

- Treat a separate file the main instructions need as part of the candidate, include it in the bundle only after it passes the same inspection, and treat a missing, unavailable or omitted needed file as an exclusion reason.

## Drop a candidate on any exclusion

- Drop the whole candidate when any part of its dependency closure carries an exclusion reason under the user's stated criteria, and do not send the main file alone as a partial or caveated pass.

- Apply that rule to a CDN reference, script, binary, font file, install command or external link anywhere in the candidate's files when the user's criteria exclude it, even when the main instructions file itself is clean.

- Refuse to call a candidate safe from its file type alone, because a Markdown file can still direct the reader to a CDN, an install command or a missing template.

## Present the vetted set before sending

- Show the included candidates with their exact attachment files, the excluded candidates with the reason each one was dropped, and any dependency files included with an included candidate.

- Flag overlap between included candidates and candidates that look unnecessary for the stated purpose, then let the user choose the final keepers instead of dropping a clean candidate for relevance alone.

- Reconcile the final count against the attachment list before you ask for send approval, and state a no violation claim only for the exact inspected set being sent.

- Treat a request that names a class of candidates without exact names or an exact count as approval to vet, not approval to send an unshown set, even when the same message says to send them, and get confirmation of the exact included names and count before any send that cannot be recalled.

- Revet the whole set and show the revised included and excluded lists before any resend when the user tightens the criteria, instead of patching only the candidate that prompted the correction.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Replace a dropped candidate with a self contained alternative that needs no template, asset or external reference, and vet the replacement from its full package.

- Send the vetted list without attachments when the user wants to choose keepers before anything leaves the machine.

- Ask the user to name any criterion they want relaxed for one candidate, and record that exception beside the candidate instead of weakening the rule for the whole bundle.
