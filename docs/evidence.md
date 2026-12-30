# Evidence and open questions / 技术证据

| Evidence | Scope and limit |
| --- | --- |
| Local prototype | A temporary 1280×480 custom image appeared on the E92 CIC and returned to the OEM menu. This establishes display feasibility, not persistence. |
| Local offline image analysis | The original startup asset is in the first-stage image filesystem; wide asset `/etc/splash_wide.png`, runtime alias `/etc/splash.png`. In-memory equal-length replacement and restoration were checked against the original hash; no persistent deployment proven. |
| Sauber E82 community case | [Issue #141](https://github.com/wdijahah/bmw-cic-mmi/issues/141) reports V3.3 working in a real CIC. The source review confirms it is a CarPlay-session welcome rather than the earliest OEM boot image. Its picture resides internally; a phone session is still required by the current code. V3.4 was build-verified in the issue, not yet car-verified there. |
| Independent framework | [CFW documentation](https://github.com/josemalm32/cic-plugin-framework/blob/main/docs/user/using-cfw.md) documents background startup after about ten seconds. A regular isolated app cannot simply request a foreground full-screen display before it owns the page. |
| Exact-build reference | [E89 Z4 report](https://github.com/Metalheadache/bmw-cic-better-sport-display/issues/4) shows the same Build 44 Asian CIC running a full-screen third-party app with CarPlay present. The owner reported stalls and unavailable data; it is not proof of an automatic welcome screen. |
| Resource editor | [CIC ResDB Studio](https://github.com/Seremo/CIC-ResDB-Studio) provides offline resource extraction and repacking. It does not establish safe replacement of the initial boot image. |

## Research questions

- Which documented startup lifecycle can display a short, local-only welcome without mobile video?
- Is there a supported, reversible asset-only customization approach to the earliest OEM splash?
- Can the display sequence be validated against the stock interface on a PC/bench, retaining camera, parking and warning priority?
- Which build-specific differences require testing, and what evidence establishes a complete rollback?

Please label observations **static analysis**, **host simulation**, **bench playback**, or **vehicle observation**. No unsupported claim should be called a successful permanent installation.
