## 0003-notifications-ro-history-g2

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/notifications/FullRepresentation.qml (navy header band with title, DND switch, Clear all pill and settings button; compact list with 1 px separators and group caption rows)
  - applets/notifications/delegates/DelegateHistory.qml (compact row layout with 32 px rounded icon tile, meta line, bold summary, secondary body and pill actions)
  - applets/notifications/delegates/DelegateHistoryGrouped.qml (same compact row layout for grouped notifications)
  - applets/notifications/components/FooterLoader.qml (passes `roHistory` flag to `JobItem`)
  - applets/notifications/components/JobItem.qml (keeps finished job progress bar visible in `roHistory` mode)
  - applets/notifications/components/SpeedChart.qml (a separate 4 px rounded bar with a 12 % `textColor` track in `highlightColor` / `positiveTextColor`, shown only in `roHistory`; the Plasma style `ProgressBar` is left untouched and hidden there so popups keep the upstream job progress bar)
- Layer: QML of the notification history view only (no notification backend, D-Bus, C++ or popup N1 behaviour from 0002 is changed).
- Reason (Ro-ASD): the approved Ro notification history look is "G2 · Lacivert başlık": a full-width navy header band matching the Ro calendar popup (dark theme: `Qt.hsla(highlightColor.hslHue, min(hslSaturation, 0.55), 0.27, 1)`, light theme: `highlightColor`, white text/icons, lighter navy pills), above a compact borderless list with 32 px icon tiles, 1 px `Kirigami.Separator` dividers, small app group captions with a count chip and expand/collapse chevron, and thin 4 px rounded job progress bars (`highlightColor` while running, `positiveTextColor` when finished). All existing header actions (DND toggle and duration menu, clear all, configure), group expand/collapse, job controls and empty state are preserved.
- Override considered: no. Plasma style files cannot replace the `PlasmoidHeading` layout, group caption chips, or row delegates.
- Upstreamable: no, Ro-specific design.
- Verification: built in the Fedora 44 `ro-breeze-build` container with the standalone CMakeLists.txt (`rpmbuild -ba`). Visual reference is the "G2 · Lacivert başlık" column of the approved mock (Ro-Theme TEP-12 `gecmis-mock.html`).
- Upgrade risk: medium; `FullRepresentation.qml`, `DelegateHistory*.qml`, `FooterLoader.qml`, `JobItem.qml` and `SpeedChart.qml` are touched. Rebase against upstream changes on the next Plasma release.
- Follow-up (0.1.1): the icon tile follows the icon's own `shown` property instead of its effective `visible`, which stayed false once the tile was hidden.
