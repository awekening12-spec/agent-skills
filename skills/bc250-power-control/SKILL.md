---
name: bc250-power-control
description: BC-250 PSU power control with Arduino-class boards - Nano clone CH340 DTR auto-reset trap, PS_ON optocoupler watchdog design, and the NE555 latching ATX breakout automatic power-off circuit. Use when designing watchdog, scheduled wake, or auto power-off for a BC-250 Flex-ATX build.
---

# BC-250 power control

## Board identification matters

- A Type-C Arduino Nano clone (ATmega328P/PB + CH340) has no native USB HID;
  it cannot act as a USB keyboard. Pro Micro / RP2040-Zero class boards can.
  Identify the actual board from a photo before designing around it.
- Nano clones are 5V logic. Power from PSU 5VSB into the 5V pin (not VIN)
  for always-on operation while AC is connected. Serial device is
  `/dev/ttyUSB0`; upload as Arduino Nano / ATmega328P (Old Bootloader if
  that fails).

## The CH340 DTR trap

Opening the serial port toggles DTR and resets the Nano. During reset the
output pin floats; if that pin holds PS_ON low through an optocoupler, the
PSU hard-cuts. A naive heartbeat that opens the port every 20s therefore
power-cuts the machine every 20s. Mitigations, in order:

1. A resident daemon that opens the port once and keeps it open.
2. A 10uF capacitor between RST and GND to suppress auto-reset.
3. Do not hold PS_ON from the MCU at all (see NE555 design below).

## Watchdog + scheduled wake design (MCU holds PS_ON)

- PS_ON pulled to GND via PC817 optocoupler (e.g. D5 -> 330ohm -> PC817 ->
  PS_ON). Low-voltage side only; safer than AC relays.
- Any latching manual switch on PS_ON must stay off, or the MCU cannot
  turn the PSU off.
- Sense PWR_OK through a divider into a digital input.
- A network-less MCU cannot receive commands while the BC-250 is off, so
  true remote on/off is impossible in this topology. What works: watchdog
  power-cycle recovery when heartbeats stop, and scheduled wake delegated
  before shutdown. Remote control needs a networked board (ESP32 class) or
  another always-on host.
- Traps: USB back-powering when 5VSB-fed MCU and host USB are both
  connected (use a data-only cable with VBUS cut); reset/upload floats the
  pin and cuts power (bridge with the manual switch during upload, or use a
  latching relay in parallel); OS shutdown alone does not drop the PSU, so
  bundle shutdown with an explicit release command that also disarms the
  watchdog.

## Automatic power-off (NE555 latching breakout)

Design by Neto, packaged as isaacalvex/AMD-BC250-PSU-ATX-FLEX-Automatic-power-off-on:

- A NE555 latching ATX breakout board owns PS_ON. It must be the momentary
  pulse type; a plain latching-switch breakout does not work.
- The Nano, fed from 5VSB, watches the board's TPM pin 9 (3.3V). When OS
  shutdown drops 3.3V, it pulses the case switch terminals through a PC817
  (D4 -> 220ohm -> PC817 pin1, GND -> pin2, switch terminals -> pin4/pin3)
  for ~100ms, and the PSU turns off. One momentary button then behaves like
  a normal PC power button.
- Because the MCU never holds PS_ON, the CH340 reset trap cannot hard-cut
  power. Trade-off: no watchdog and no scheduled wake, auto-off only.
- Parts beyond the Nano and jumper wires: NE555 latching breakout board,
  PC817 DIP-4, 220ohm resistor, momentary (not latching) button sized to
  the case switch hole (e.g. 16mm 12V on NexGen PRO-V2).
