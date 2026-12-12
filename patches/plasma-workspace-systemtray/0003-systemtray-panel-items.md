## 0003-systemtray-panel-items

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/systemtray/qml/AbstractItem.qml (hover background on icons shown in the panel)
  - applets/systemtray/qml/ExpanderArrow.qml (same hover background; the arrow stays visible and turns over while the popup is open)
  - applets/systemtray/qml/CurrentItemHighLight.qml (the hidden-items popup highlights the expander arrow only)
  - applets/systemtray/qml/main.qml (passes the expander to the highlight)
- Layer: QML of the tray's panel row only (no C++ changes).
- Reason (Ro-ASD): third-party icons in the Ro tray had no hover feedback, unlike the Ro Control Center icons beside them (Control Center uses `highlightColor` at 18 % opacity, corner `smallSpacing`, 2 px inset; the same values are used here). When the popup was opened from the arrow, KDE highlighted the whole tray, which drew one active-tab line over the arrow and every third-party icon as if they were a group. The highlight now sits on the arrow, the item that opened the popup.
- Override considered: no. The highlight target and the item hover are decided in the applet's QML.
- Upstreamable: no, Ro-specific look.
- Verification: built in the Fedora 44 `ro-breeze-build` container and tested in a nested Plasma session.
- Upgrade risk: low; small, local changes in four files.
