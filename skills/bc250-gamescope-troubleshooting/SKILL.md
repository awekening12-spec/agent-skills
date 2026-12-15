---
name: bc250-gamescope-troubleshooting
description: Diagnose BC-250 gamescope session deaths (SIGABRT, framebuffer pin ENOMEM, amdgpu WALKER/MAPPING errors) from journal and coredump evidence, and weigh UMA size and sg_display. Use when the gamescope session dies and auto-restarts during or outside games.
---

# BC-250 gamescope session deaths

## Evidence first

Read-only checks over SSH:

- `coredumpctl list` for death time, signal, and thread. Repeated deaths
  showed SIGABRT in the `gamescope-xwm` thread.
- Journal around the death minute for `Failed to pin framebuffer: -ENOMEM`,
  `fatal flip error`, amdgpu `WALKER_ERROR`/`MAPPING_ERROR`.
- `mem_info_vram_total` to confirm the UMA carve actually in effect.
- Whether a game was running, and session age at death.

## Known patterns (one unit, Dec 2026)

- pin ENOMEM deaths happened on both mesa-git and stable Mesa; do not blame
  a Mesa build without checking the stable one.
- Mechanism: with scatter-gather display off, scanout framebuffers must live
  in the VRAM carve; GTT pages cannot be scanned out. But deaths also
  occurred at 6GB carve with ~1GB VRAM used, so carve saturation alone does
  not explain it. Remaining suspects: 4K framebuffer fragmentation, kernel
  pin path.
- Raising UMA to 8GB did not stop deaths: later SIGABRT deaths during
  Palworld at 8GB, once with preceding WALKER/MAPPING errors, once with
  neither that nor ENOMEM. Same thread/signal does not prove same cause.
- The system itself stays up (no GPU hang, no OOM); the session manager
  restarts gamescope and the game can be relaunched.

## Options, in order, one variable at a time

1. Observe and collect another death's logs before changing anything.
2. `sg_display=1` kernel parameter: allows scanout from GTT, bypassing the
   carve requirement. Unverified on BC-250, needs reboot, may cost a little
   performance. Only with owner approval, never mid-game.
3. Resolution reduction (changes the workload; last resort).

Do not apply kernel parameters or settings changes without explicit owner
approval. Report death time, signal/thread, preceding kernel lines, VRAM
carve, and game state with every incident so patterns can be compared.
