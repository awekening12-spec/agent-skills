---
name: bc250-case-watercooling
description: Choose a watercooling case and AIO for AMD BC-250 with a Metalfish Flex PSU - pump height limits, which cases actually fit, printer bed constraints, and Metalfish PSU warnings. Use when evaluating BC-250 cases, AIO coolers, or printability.
---

# BC-250 watercooling case selection

Surveyed Dec 2026 across MakerWorld, Printables, Cults3D, Thingiverse,
GrabCAD, Etsy, Reddit, and vendor shops. Conclusion: no existing case
satisfies Metalfish Flex PSU + 240mm AIO + A1 mini (180mm bed) printing at
the same time. All watercooling cases assume 220-256mm beds.

## Pump height is the binding constraint

- NexGen3D DIY Steam Machine PRO-V2: APU face to PSU underside is 48mm;
  pump height must be <= 47mm. Thermalright Aqua Elite 240 V2/V4 fit
  (47-48mm block). V3 block is 62x62x53mm and interferes by ~5mm - do not
  substitute V3 because a seller recommends it for a different case.
- Verify the exact version in the listing title/model number. AliExpress
  listings include lookalikes (other brands, unversioned AE240) that are
  not V2; check fan model/RPM specs against the V2 sheet when in doubt.
- AIO mount BOM (NexGen): M3x50 bolts x4, M3x14 x12, flange inserts x24,
  springs x4, plus a separate VRM heatsink kit. Case material ABS/ASA/
  PET-CF recommended; an A1 mini bed (80C max) makes that hard.
- Removing the stock heatsink makes individual VRM heatsinks mandatory.

## Candidates

- NexGen PRO-V2: 240 AIO, Metalfish 550M recommended, free STL + kit for
  purchase, bed 250mm+ even then may need cutting. Measured with the same
  mount + Aqua Elite 240 in other builds: ~51C average gaming (40CU),
  40-45C full load overclocked, 53C FurMark. Versus ~83C CPU/GPU on the
  stock heatsink in Palworld, expect roughly a 30C drop.
- Cub Ice Evo V1.2: 240 AIO, Metalfish cradle included by default, A1
  (256mm) split layout 29 plates. Measured part sizes: only 10 parts exceed
  a 180mm bed (frames up to 255.3mm, shells 240.5mm, magnetic covers
  255.5mm); the rest print on an A1 mini. External printing of those 10 or
  a vendor kit are the routes. Reference cooler Thermalright V6 240,
  maker-reported 57C GPU after 30min FurMark.
- Cub Twin v1.9: 120mm AIO only, SFX PSU default but includes a Flex ATX
  alternate mount so Metalfish works. No A1 mini layout; kit available.
- Makerbeam XL frame cases, ONE, St250, mastahX, Clamshell/Tower (280mm +
  ATX PSU, unprinted prototypes): each fails at least one of PSU type, bed
  size, or proven-build status. Check the maker's own caveats before
  trusting a listing photo.

## Metalfish PSU warnings

- Community reports: Metalfish Flex 500W melted under sustained 40CU load;
  it is classed for 24CU stock. Confirm the exact wattage model before a
  40CU build.
- Metalfish Flex 600W (BD650M): protection circuit reportedly blocks boot
  when only the PCIe 8-pin is connected. Check wiring expectations before
  blaming the board.

## Printability checks

- Judge bed fit from measured STL bounding boxes, not plate counts, and
  state that slice orientation/brim still need checking before printing.
- Assembly guides may be preview-only PDFs; if the hardware BOM (magnets,
  screw sizes) cannot be extracted, say so instead of guessing.
