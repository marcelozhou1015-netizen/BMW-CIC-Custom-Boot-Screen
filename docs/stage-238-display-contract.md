# Stage 238 — Standalone display contract / 独立显示接口复核

2026-12-31. Static source review and archived vehicle evidence. No new vehicle deployment.

- The published V11 PNG decodes to exactly 2,457,600 BGRA bytes. The local conversion matches the archived real-vehicle preview payload byte for byte.
- The public CFW graphics ABI header at [this commit](https://github.com/josemalm32/cic-plugin-framework/blob/c1b1e943cc3ee6cfcff5b395adc7e88674e980bf/include/cicfw/gfx.h) matches the header used for our previously successful preview. This proves source interface continuity, not new binary runtime compatibility.
- The archived original Build 44 temporary preview showed the full-size picture and returned to the stock menu without reboot. The original splash remained unchanged.
- The [standalone demo](https://github.com/josemalm32/cic-plugin-framework/blob/c1b1e943cc3ee6cfcff5b395adc7e88674e980bf/docs/develop/lvgl-standalone.md) is not an automatic welcome implementation. Its normal close requests a fixed stock HMI view, not the arbitrary previous foreground view. Its host tests do not establish camera/parking preemption. For that reason we will not use the manual overlay unchanged as an automatic startup app.

**Research focus:** investigate legitimate HMI startup/foreground lifecycle with prompt yielding to the original interface and safety-priority views. We welcome evidence in [issue #2](https://github.com/marcelozhou1015-netizen/BMW-CIC-Custom-Boot-Screen/issues/2). 

中文：已进一步确认公开 V11 与历史实车预览像素完全一致，旧预览和当前开源图形接口头文件相同。静态图能画出来不是当前难点；下一步是合法的无手机自动启动与安全归还画面。手动显示工具不能直接作为自动开机应用，仍须保留原厂显示优先级和故障恢复。
