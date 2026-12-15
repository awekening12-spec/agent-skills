---
name: bc250-cachyos-setup
description: Set up an AMD BC-250 (Cyan Skillfish APU) as a pad-focused gaming box on CachyOS/Steamify - 40CU unlock, UMA/VRAM split, MeiMeiDXE BIOS and SMU patch, core unlock reboot behavior. Use when configuring, verifying, or troubleshooting a BC-250 Linux install.
---

# BC-250 CachyOS setup

Verified on a BC-250 running CachyOS with a Steamify-style gamescope session
(plasmalogin autologin, not SDDM). Kernel/Mesa were the cachyos-bc250 builds.

## 40CU unlock (kernel switch, no live manager needed)

- `/etc/modprobe.d/bc250-40cu.conf` containing
  `options amdgpu bc250_cc_write_mode=3`, then regenerate the boot image
  (`limine-mkinitcpio` on Limine systems) and reboot.
- Verify all three, not just one: dmesg `bc250-40cu-enable` lines
  (CC mask and SPI change), `active_cu_number` = 40, Vulkan `num_cu = 40`.
- A GUI "40/40" display alone proves nothing; the driver/Vulkan numbers are
  the ground truth. Before the switch the same box ran games at 24CU while
  the GUI already showed 40/40.
- The switch survives kernel updates; re-verify after an update anyway.
- A separate "cu-live-manager" service is not required for this path. If a
  control-center GUI reports a missing CU backend on a Steamify system, check
  whether os-release `VERSION_ID=steamos-*` makes its helper misdetect the
  system as SteamOS and look for a SteamOS backend that was never staged.
  Do not run its install script or copy files into privileged paths without
  explicit owner approval.

## UMA / VRAM split

- Stock default carve is 8GB VRAM. 6GB was observed to hit gamescope
  framebuffer pin failures; 8GB reduced but did not eliminate session deaths
  (see bc250-gamescope-troubleshooting). RAM drops accordingly (16GB total).
- Verify with `mem_info_vram_total` = 8589934592 for 8GB.

## BIOS (MeiMeiDXE) and SMU

- MeiMeiDXE v3 firmware still reports version "P3.00" after flashing; do not
  conclude the flash failed from the version string.
- Settings used: SMU Unlock Enabled, SMU Reporting Patch Enabled,
  Core Unlock All Cores. CMOS clear via the CLRCMOS1 jumper (1-2 normal,
  2-3 clear) preserved the 8GB VRAM default.
- SMU patch effect is measurable: GPU telemetry went from nonsense values
  (e.g. 1472W) to sane idle readings (~47C, 0.8V, ~43W). Check telemetry
  before/after instead of trusting menus.

## Core unlock reboot is normal

- A core-unlock service may detect a cold boot at 6 cores, write the unlock
  mask, and deliberately reboot once to open 8 cores / 16 threads. One
  automatic reboot right after power-on is expected behavior, not a crash.
  Verify 16 threads after it settles.

## Clocking notes (one sample)

- CPU 3550MHz at voltage scale -24, GPU governor 1500MHz min / 1850MHz max
  was stable for gaming on the test unit. Treat as a starting point, not a
  guarantee; change one variable at a time and measure.
