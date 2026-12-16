---
name: remote-device-troubleshooting
description: Diagnose a problem on the user's own device or live session from read only state, a tried list ledger and one approved change at a time, and use it whenever troubleshooting a computer, game, shell or running agent with the user.
---

# Remote Device Troubleshooting

## Capture the actual state before you diagnose

- Read the current state before you name a cause. Record the device, operating system, session, config file, model, shell and versions from a command, file or screenshot, and name that source when you report them.

- Verify the symptom itself before you treat it. Ask for or capture a screenshot or short video when words could describe several faults, and separate distinct symptoms into separate tracks instead of merging them into one cause.

- Treat a vague request to check or improve as read only. Change no setting, resolution, quality level or config value until the user approves that named change, and revert at once and say so if you changed anything without that approval.

## Keep a tried list ledger

- Write down every step already tried, its result and the evidence for that result before you propose the next step. Restate the ledger briefly when the session resumes or the user pastes a log you may have already seen.

- Check each candidate fix against the ledger before you send it. Never present a tried step, a setting already in its target state or a configuration already ruled out as a new suggestion.

- Compare a pasted log or another analysis against the captured state before you act on it. Say which parts match, which parts conflict and what timestamp or version shows whether it is the same interval you already read.

## Change one variable and prove the result

- Propose one next action at a time and say what result would confirm or rule out the current hypothesis. Keep the scope the user set when you change the method.

- Back up saves, configs or profiles before any destructive reset such as deleting caches, prefixes or shader data. Prefer a reversible check first when the symptom classification is still uncertain.

- Report each result from raw output, a file path, a log line or a measurement you just checked. Say what is still unconfirmed instead of calling the problem fixed before the user verifies it in use.

- Give estimates only from a measured basis you can name. When you have no basis, say the outcome is unknown and name the check that would settle it.

## Send commands the user's shell can run

- Confirm which shell the user is in before you send commands to paste. Fish, bash and zsh differ on wildcards, variables, heredocs and quoting, so write for the confirmed shell or wrap the command in an explicit shell invocation.

- Send one short copy and paste safe command at a time when the user runs it by hand. Avoid heredocs, embedded dollar signs and multi line constructs unless you have verified that exact form in that shell.

- Read the error text the user returns before you retry. Fix the syntax or the assumption it exposes instead of resending a near identical command.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to run one read only diagnostic and paste the full output when you cannot reach the device directly, instead of guessing from a partial description.

- Use `muse.skill_search` to find `long_task_progress` when the troubleshooting runs long and progress reporting becomes its own problem.

- Split a second symptom into its own track with its own ledger when fixes for one symptom start contaminating evidence for the other.
