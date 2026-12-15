# Agent Skills

A collection of agent skills (SKILL.md format) built and refined through daily use with a personal AI agent: 3D-printable modeling, verification discipline, device troubleshooting, exhaustive search, and safe bulk operations.

Each skill is a folder with a `SKILL.md` that an agent loads when the task matches. Skills are written to be serverless and dependency-light where possible.

| Skill | What it does |
|---|---|
| [2d-to-3d](skills/2d-to-3d/) | Convert 2D character art (official art, SVG, or a raster image) into a 3D-printable figure by tracing its outlines into vector paths and extruding them with Cad |
| [exhaustive_search](skills/exhaustive_search/) |  |
| [game_guide_questions](skills/game_guide_questions/) |  |
| [irreversible_bulk_deletion](skills/irreversible_bulk_deletion/) |  |
| [long_task_progress](skills/long_task_progress/) |  |
| [parametric-part-cad](skills/parametric-part-cad/) | Turns a plain-English or dimensioned part description into a parametric CadQuery script and exports STEP, STL, a shaded preview image, and a mass/volume report. |
| [print_ready_model_delivery](skills/print_ready_model_delivery/) |  |
| [quick-fea](skills/quick-fea/) | Runs quick linear-static and modal finite-element analysis on a STEP part (gmsh mesh + scikit-fem quadratic tets), reports max stress, deflection, natural frequ |
| [reference_first_creative](skills/reference_first_creative/) |  |
| [remote_device_troubleshooting](skills/remote_device_troubleshooting/) |  |
| [restricted_skill_bundle_vetting](skills/restricted_skill_bundle_vetting/) |  |
| [ship](skills/ship/) | Finish work end to end: docs, merge/deploy, verify live. Use when the user asks to finish, ship, upload, or hand over a deliverable. |
| [verification-before-completion](skills/verification-before-completion/) | Verify before claiming work is complete, fixed, or passing. Use before any completion report, merge, upload, or print start. |
| [where-were-we](skills/where-were-we/) | Re-ground a stale or compacted chat or project: what is open, who owns it, one next step. Use when resuming after a break, compaction, or a long thread. |

| [bc250-cachyos-setup](skills/bc250-cachyos-setup/) | BC-250 on CachyOS: 40CU kernel unlock, UMA/VRAM split, MeiMeiDXE BIOS/SMU verification, core-unlock reboot behavior. |
| [bc250-palworld-korean-fix](skills/bc250-palworld-korean-fix/) | Fix Palworld Korean glyphs rendering as white boxes under Proton via Slate font atlas settings in Engine.ini. |
| [bc250-temp-fan-monitoring](skills/bc250-temp-fan-monitoring/) | SSH temperature/fan monitoring for BC-250: sensor resolution by driver name, polling-hook design, fan-cap decision rules. |
| [bc250-gamescope-troubleshooting](skills/bc250-gamescope-troubleshooting/) | Diagnose BC-250 gamescope SIGABRT deaths from journal/coredump evidence; UMA and sg_display trade-offs. |
| [bc250-power-control](skills/bc250-power-control/) | BC-250 PSU control: Nano clone CH340 DTR reset trap, PS_ON optocoupler watchdog, NE555 latching breakout auto power-off. |
| [bc250-case-watercooling](skills/bc250-case-watercooling/) | BC-250 watercooling case/AIO selection with Metalfish Flex PSU: pump height limits, bed-size reality, PSU warnings. |

## License

MIT. `2d-to-3d` is adapted from Kayforkind/skill-slice `3d-image-to-model` (MIT), with attribution in its SKILL.md.
