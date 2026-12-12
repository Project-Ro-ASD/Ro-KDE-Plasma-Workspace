## 0005-systemtray-control-center-cells-menu

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/systemtray/qml/main.qml (Control Center's icons get the tray's own cell length through its `trayCellLength` property; right click on them opens Control Center's applet menu with "Configure…")
- Layer: QML of the system tray only (no C++ changes; uses the existing `showPlasmoidMenu`).
- Reason (Ro-ASD): TEP-15 unified tray. Control Center's icons used wider cells than the tray's icons, so the gap between the app icons and Wi-Fi looked larger; right click showed only the tray's menu and Control Center could not be configured from the panel.
- Override considered: no.
- Upstreamable: no, Ro-specific.
- Verification: built in the Fedora 44 `ro-breeze-build` container and tested in a nested Plasma session with ro-widgets' Control Center (`trayCellLength` comes from ro-widgets; older Control Center builds ignore it).
- Upgrade risk: low; two small additions in `main.qml`.
