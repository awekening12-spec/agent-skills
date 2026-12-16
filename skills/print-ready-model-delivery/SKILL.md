---
name: print-ready-model-delivery
description: Verify a 3D model mesh, model in any supports a Handy cloud print structurally needs, and show a highlighted preview before MakerWorld upload or Bambu Handy printing, for any STL or 3MF headed to a printer, a print profile, or a failed cloud slice.
---

# Print-Ready Model Delivery

## Verify the mesh before delivery

- Build the model with the design skill that fits the geometry, then treat delivery as its own gate. A model that renders well and slices locally can still fail a cloud slicer.

- Export one watertight solid per printed part. Do not export a hollow shell, overlapping solids or loose internal ribs as the print file.

- Check the exported file itself with trimesh before you upload or hand it over. Read `is_watertight`, the component count from `split(only_watertight=False)`, degenerate faces and the bounding box against the target printer build volume.

- Stop at the gate when watertight is false or the component count is not one per part. Repair the mesh, for example with pymeshfix, then rerun the same checks on the repaired file.

- Tell the user before delivery when a repair changes the internal structure, such as a hollow interior becoming slicer infill. State what changed and what it does to weight and strength.

- Report the verification numbers with the file. Never call a mesh normal, clean or watertight without the checked values beside the claim.

- Name every region that cannot print unsupported before you slice, such as a pillar, a bridge underside or a steep overhang. Decide for each one whether it needs support modeled into the part or can rely on the slicer, and say which you chose.

## Model in the supports the cloud cannot drop

- Do not rely on slicer generated supports for a structurally required region on the Handy cloud path in this setup, even when a local slice shows them. The cloud has dropped locally verified supports and left pillars unprinted, so local support generation proves nothing about the cloud result.

- Model required supports into the part itself as guide walls or bridge supports. Connect them with small breakaway tabs or narrow necks and leave a clearance gap along the rest of the seam, so the support holds during printing, breaks away easily after, and does not fuse into a broad dirty joint.

- Keep embedded supports inside the same watertight single component and rerun the full mesh gate on the file that includes them. Check layer sections at the supported region and show that no required span prints in mid air.

- Push back when a switch to default slicer supports is suggested for a required region. Cite the earlier cloud support drops, keep the embedded support as the default, and switch only when the user accepts the risk of another wasted print with that history stated plainly.

- Use normal auto supports on the build plate only as a supplement for non critical overhangs on the Handy cloud path. Tree supports have a cloud failure history in this setup, so use them there only with a stated reason and a fallback profile ready.

## Show the fix before you upload it

- Repeat the exact part and region the user named when they report a print defect, and distinguish it from adjacent parts before you redesign anything. A partition that broke inside is not a broken guide, and fixing the wrong part wastes another print.

- Change only what the user asked for in a repair version. Do not add unrequested features such as cut slots or extra options, and offer any extra idea separately instead of building it in.

- Show a 3D preview with the improvement points highlighted, plus a short explanation of what changed and what risk remains, before you upload or finalize a repaired model. Explain first and upload after, never the other way round.

- State residual risks honestly instead of guaranteeing the fix. Name the spans that could still sag, the supports that could still be hard to remove, and the faces that could still print rough.

## Slice and upload for app printing

- Confirm the print path before you instruct the user. Bambu Handy prints MakerWorld models and does not open local phone files, so do not send the user to a share sheet for a local STL.

- Upload the STL together with its print profile as one set when the app path needs both. An STL alone can leave the user with no printable profile.

- Start from the stock preset for the exact printer and filament, such as the standard layer preset and the filament maker's own profile. Change one setting at a time from that baseline and say which one changed.

- Set the upload visibility to private and verify it on the published page before you report success. Publish forms can default to public, and a required photo can reuse the model render.

- Bundle every login and approval step you can foresee into one pass. When a login fails, check whether the flow itself differs, such as a localhost ticket handoff, before you question a password the user says is correct.

## Triage a cloud slicing or support failure

- Inspect the mesh first when cloud slicing fails and other models slice fine. That combination points at the file, so admit that plainly instead of asking the user to retest the account or filament.

- Rerun the full mesh gate on the exact uploaded file before you change any profile setting. Local slicer success does not clear the mesh, because a local slicer can pass geometry a cloud slicer rejects.

- Treat a missing pillar or support in a cloud print as a possible dropped slicer support, not as a part hidden behind the body. Check the layer sections and the cloud preview for evidence before you reassure the user, and admit the drop plainly when the support is absent.

- Replace dropped slicer supports with supports modeled into the part instead of retrying support settings. A setting retry cannot fix a cloud slicer that discards the support it was given.

- Change settings only after the mesh passes, and change one variable per retry. Name the variable, the expected effect and what result would rule it out.

- Keep the last known good file and profile untouched while you iterate. Replace copies under new names so a stale cached version is never mistaken for the fix.

## Report the result

- Separate sliced, uploaded, printing and finished into distinct states. Report only the state you verified, with its evidence such as layer progress or the published page.

- Close with what remains unverified, such as fit on the real object or a load test after printing. A started print is not a finished or fitting part.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [MakerWorld](https://makerworld.com/) for private model uploads and Handy print profiles. Carry the verified STL, its profile and a render photo into `browser.browse`, and verify private visibility plus the profile shown on the page before reporting success.

## Alternatives for better results

- Print a small test section first when fit against a real object is uncertain. It costs minutes and settles clearances a full print would only reveal hours later.

- Offer a local slicer or removable media route when the cloud path keeps failing after the mesh gate passes. Say plainly that the cloud route is the blocker instead of retrying it.
