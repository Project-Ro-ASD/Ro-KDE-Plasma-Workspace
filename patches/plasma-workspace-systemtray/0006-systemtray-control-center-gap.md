## 0006-systemtray-control-center-gap

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/systemtray/qml/main.qml (the tray's minimum length adds `smallSpacing` only when Control Center is not in the tray)
- Layer: QML of the system tray only (no C++ changes).
- Reason (Ro-ASD): TEP-15 unified tray. Upstream sizes the tray as its content plus `smallSpacing`. The layout hands that extra length to the gap between the icon grid and Control Center's row, so the space between the last app icon and the first Control Center icon was about 4 px wider than the others. Patch 0005's equal cell length did not change it; both cells were already 30 px.
- Override considered: no.
- Upstreamable: no, Ro-specific.
- Verification: built in the Fedora 44 `ro-breeze-build` container and loaded in a nested Plasma session; the gap is checked on the user's panel.
- Upgrade risk: low; one property and two bindings in `main.qml`.
