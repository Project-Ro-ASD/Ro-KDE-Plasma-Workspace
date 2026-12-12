## 0002-systemtray-ro-design

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/systemtray/qml/main.qml (passes popup padding to `ExpandedRepresentation`)
  - applets/systemtray/qml/ExpandedRepresentation.qml ("R · Önce bildirimler" layout: navy header with DND switch, settings and pin; top 3 notifications from `NotificationManager.Notifications` with "See all" opening the notifications applet; 2-column "Diğer" card grid for remaining hidden items; back-arrow header when an item is open)
- Layer: QML of the system tray popup only (no C++ changes).
- Reason (Ro-ASD): implements the approved TEP-15 "R · Önce bildirimler" system tray popup design. Recent notifications appear immediately on open with N1 pill actions and 4 px job progress bars, while remaining hidden tray items are grouped below in a 2-column card grid.
- Override considered: no. Plasma style files cannot rearrange the tray popup or embed the `NotificationManager.Notifications` list.
- Upstreamable: no, Ro-specific design.
- Verification: built in the Fedora 44 `ro-breeze-build` container and tested in a nested Plasma session alongside `org.ro.notifications`.
- Upgrade risk: medium; `ExpandedRepresentation.qml` and `main.qml` are touched. Rebase against upstream changes on the next Plasma release.
- Follow-up (0.2.3): the header "..." button keeps KDE's action filter (visible, not separators, not Configure) and its pressed state follows the menu again.
