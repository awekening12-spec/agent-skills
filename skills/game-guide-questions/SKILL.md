---
name: game-guide-questions
description: Answer questions about a modded or fan-made game from its version-specific guide, and say you do not know when the guide is silent.
---

# Game Guide Questions

## Check the version specific guide first

- Identify the exact game, version and patch or mod before you answer, and ask the user when any of those is unclear.

- Search the guide written for that exact version first, and treat a newer or older guide as a hint only.

- Treat the original game as a different game until the mod guide confirms a mechanic carries over, and say so when the guide is silent.

- Stop searching when another search is unlikely to change the answer, and say what you could not find.

## Answer only what the guide or screen confirms

- Give locations, NPC positions, item conditions and battle details only when the guide or the user screen confirms them, and name the source in one short phrase.

- Leave the answer as unknown when the guide says nothing instead of filling the gap with stage order, map adjacency or a most likely guess.

- Ask the user to recheck the screen or quote the NPC dialogue when an NPC is missing, instead of naming another place for that NPC.

- Check whether a battle is a trainer battle or a wild encounter before you say a creature can be caught.

- Check whether winning a battle also hands over the badge or item before you say the user has it, and name the hand over step when the guide gives one.

## Present short answers with their limit

- Answer short questions with one fact at a time, in the user language, and keep the source beside the fact.

- Mark a guess as a guess only when the user asks for one, and never present it as a guide fact.

- Correct a wrong answer plainly in the same turn you learn it, and do not repeat the wrong claim.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for a screenshot or the exact dialogue text when the guide is silent and the answer turns on what is on the screen.

- Ask which stage, badge count or story point the user has reached when the question has more than one version specific answer.

- Offer to check the creator thread or version matched wiki when the guide leaves the question open.
