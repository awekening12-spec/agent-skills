---
name: bc250-temp-fan-monitoring
description: Monitor BC-250 CPU/GPU temperature and fan RPM/PWM over SSH with a lightweight polling hook that only wakes an agent at session start/end, plus fan-cap decision rules. Use when asked to watch thermals during gaming sessions or judge whether fan speed can be lowered.
---

# BC-250 temperature / fan monitoring

## Sensors

- CPU: k10temp `temp1_input`; GPU: amdgpu `temp1_input` (millidegrees).
- Fan: nct6686 `fan2_input`, PWM `pwm2`. hwmon indices change across
  reboots; always resolve by driver name, never by hwmon number.
- Multiple fans on one PWM splitter appear as a single fan: one shared PWM
  signal, tach from only one fan. A dead non-tach fan is invisible in RPM.
  Individual sensing requires one header per fan.
- RPM oscillating between two values (e.g. 3000/3150) at fixed PWM 255 was
  observed; treat as splitter/tach artifact unless temperatures move.

## Polling design

- True push from the BC-250 needs an inbound listener somewhere; a
  client-only tailnet VM cannot receive it. Polling SSH reachability is the
  practical trigger: a 60s lightweight script checks reachability and reads
  sensors, waking an agent only on session start/end.
- Log rows as `time,cpu,gpu,fan,pwm,game`. Parse the running game name from
  the Steam process path (`steamapps/common/<game>/`), but exclude the
  parsing pipeline's own processes (sed/awk) or the regex matches itself,
  and reject names containing regex metacharacters.
- Monitoring is read-only. Never change fan speed, clocks, or settings
  without explicit owner approval; "check/improve it" is not approval.

## Fan-cap decision rule

- Session max CPU and GPU both <= 85C: fan headroom exists.
- Either approaching 90C: do not lower the fan.
- Reference sessions (stock heatsink, PTM7950, 40CU, Palworld): CPU max
  ~82-83C, GPU max ~82-83C at PWM 255 across multiple 1.5-2h sessions.
- A cap of PWM 240 (~94%) via the fan curve top point (100% -> 94%) keeps
  the critical-temperature failsafe at 100%. If a control daemon owns the
  policy file (root-owned JSON), the GUI config and the policy file are two
  different things; editing only the GUI config changes nothing until the
  policy is applied. Verify `pwm2` in the next session before claiming the
  cap is active.
