# BMW CIC Custom Boot Screen Research

[简体中文](README.zh-CN.md)

Community research into a custom static welcome image on the **original BMW E-series CIC HIGH**, without an aftermarket display or permanently attached USB drive.

![V11 Tiger Edition candidate (design preview only)](assets/v11-preview.png)

## Current status

**[Research progress and roadmap (through stage 237)](docs/roadmap.md)** · [中文阶段报告](docs/roadmap.zh-CN.md)

**Not an installer. No permanent replacement of the original first BMW splash has been demonstrated by this project.** Our prototype displayed a custom 1280×480 image temporarily on an original CIC and returned to the OEM interface; persistent startup and seamless handover remain open.

We distinguish three goals:

1. Replace the earliest original boot image without changing unrelated code.
2. Alternatively, show a phone-independent welcome image after the OEM splash and hand back to the OEM menu.
3. Preserve all normal controls, warnings, camera/parking views, and existing CarPlay behavior.

Our reference unit: E92 M3, CIC HIGH Asian variant, QNX 6.3.2, HmiMain B1103-500-1049A Build 44, 1280×480, DSP image length 2363004 bytes. No vehicle identifiers or OEM binaries are included.

See [evidence and open questions](docs/evidence.md) and [contribution guidance](CONTRIBUTING.md). Run the standalone PNG inspector with Python 3 against your own image, e.g. `python tools/png_inspect.py assets/v11-preview.png`. It performs only offline file inspection.

## Community

We welcome publicly shareable source references, reproducible PC-only experiments, and sanitized observations from existing bench tests. Please keep OEM firmware, access credentials and vehicle-specific dumps private. Do not post flash packages or instructions that disable display priority or protective behavior.

Artwork is shown with the project owner's permission as a design preview; BMW and other third-party marks remain their respective owners' property. This repository is independent of BMW. 
