# Research progress and roadmap

**Snapshot: 2026-12-31 (UTC+8) · Internal research through stage 237.** [中文版本](roadmap.zh-CN.md)

This is a sanitized summary of the engineering work, not a deployment package or an assertion that the project is finished. Local results are reported by the project team; original firmware and raw vehicle logs remain private. We welcome independent reproduction using one's own authorized inputs.

## Where we are

We have demonstrated the ability to show our own static picture on the original CIC screen, and we have validated the image replacement offline. The unsolved part is a repeatable, reversible startup lifecycle: displaying it on future starts without a phone or permanently attached USB drive, while keeping all normal vehicle display and safety-priority behavior intact.

### Evidence by milestone

| Workstream | Reported verification | Remaining gap |
| --- | --- | --- |
| Original image discovery | Real CIC read-only program read the active 1280×480 splash; its SHA-256 matched the corresponding extracted wide PNG. The file lives in a first-stage image filesystem. | No documented writable persistent asset-only interface established. |
| V11 temporary presentation | Vehicle observation: the custom picture appeared for approximately 3–4 seconds and returned to the original menu. This is a runtime preview, not a persistent installation. | Automatic cold-start/wake timing and seamless presentation. |
| Stage 52: offline filesystem replacement | Independent in-memory check of the original Stage 1 image (10,779,936 bytes): 134 directory records remained identical, 97 other regular files unchanged, 10,534,319 bytes outside the target range unchanged. Restoring the original picture reproduced the original full image SHA-256. | No validation of a persistent OEM boot image deployment. |
| Compression container | Eight affected compressed blocks matched original lengths individually; two independent decoders and restoration tests passed in the local experiment. | Exact file integrity offline does not establish bootloader acceptance or safe deployment. |
| Stages 92–137: QNX virtual hardware and filesystem | PC-only QEMU work: ATA identification and filesystem mounting. In a merged lab simulation, QNX mounted one QNX4 and five QNX6 partitions; six synthetic test files were read, 67 ATA reads, no errors or writes. | Stock IPL behavior, device state and HMI readiness still differ from the real vehicle. |
| Original startup and HMI investigation | Multiple stock reference versions load the original splash from the same configuration path. The team examined native boot order, HMI readiness and recovery behavior using offline evidence. | No independent, early, persistent image-only reload entrance verified. |
| Stage 237: public Sauber welcome source | [E82 CIC High owner report](https://github.com/wdijahah/bmw-cic-mmi/issues/141): V3.3 reportedly worked in the car. Our independent source-only replay matched all 7 original blobs, all 22 patch hunks and all 8 resulting welcome-source files with the author's snapshot. | The existing welcome path depends on a CarPlay video session; three hunk contexts differ on the 2026.12.19 final source. The patch is not validated on our Build 44. |
| Independent application platform | [CFW](https://github.com/josemalm32/cic-plugin-framework) documents background startup from internal storage. [Same-version Asian CIC report](https://github.com/Metalheadache/bmw-cic-better-sport-display/issues/4) demonstrates that a custom full-screen app opened on B1103-500-1049A, but also reports freezes and no vehicle data. | A background app does not automatically own the foreground; standalone welcome lifecycle and safe handover remain unverified. |

## Community work packages

### P0 — Identify the original image-only path ([issue #1](https://github.com/marcelozhou1015-netizen/BMW-CIC-Custom-Boot-Screen/issues/1))
Find evidence of an original CIC HIGH with a persistent, arbitrary static boot image, or a documented asset update mechanism. A credible report should specify HmiMain version, cold-start behavior, whether the USB was removed, and the difference from the original system. Distinguish original CIC from newer NBT, replacement Android screens, or aftermarket MMI boxes.

### P1 — Standalone welcome lifecycle ([issue #2](https://github.com/marcelozhou1015-netizen/BMW-CIC-Custom-Boot-Screen/issues/2))
Study an independent image presented from internal storage after the OEM splash without a connected phone. Investigate legitimate display lifecycle, HMI readiness, return-to-menu behavior, and timing. Do not remove or bypass display ownership checks, parking/camera priority, or recovery protections.

### P2 — Reproducible PC-only verification
Use synthetic images and a virtual machine/bench to compare source builds, validate PNG dimensions and CRC, observe display handover, and check failure/timeout behavior. Preserve original input copies. Evidence that a host simulation succeeded is not evidence of a successful vehicle installation.

### P3 — Version compatibility and evidence
Especially welcome: results from Asian CIC HIGH B1103-500-1049A Build 44 and related C16 variants. Share a concise, sanitized test matrix with exact software identifiers, activation event, outcome, and known limitations. Avoid identifiers tied to an individual vehicle, proprietary binaries, complete images, credentials, or raw private logs.

## Acceptance criteria

- Original first image replaced **or** a distinct welcome image presented without an unexpected return to the native menu in between.
- No phone or permanently plugged-in USB needed.
- Predictable cold-start/wake behavior with clean return to the original interface.
- Existing controls, vehicle warnings, parking/camera displays and CarPlay unaffected; failures yield promptly to stock behavior.
- Verified reversibility and independent testing before considering deployment.

**No ready-to-install package exists in this repository.** See [evidence](evidence.md) for public source references and [contributing](../CONTRIBUTING.md) for collaboration expectations.

**Follow-up: [Stage 238 — standalone display interface verification](stage-238-display-contract.md)**.
