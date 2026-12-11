## 0002-notifications-ro-popup-design

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/notifications/delegates/DelegatePopup.qml (popup card layout, timeout line and critical stripe removed)
  - applets/notifications/components/HeadingButtons.qml (age text exposed, popup flags, no separate age label)
  - applets/notifications/NotificationPopup.qml (popup height is the card content height; the card covers the window paddings; exposes `stackHeight`)
  - applets/notifications/global/Globals.qml (popups are stacked by `stackHeight` instead of the window height, so all gaps are equal)
  - applets/notifications/components/ActionContainer.qml (popup action buttons with explicit filled/flat background and DemiBold label, left-aligned and text-sized; history buttons unchanged)
  - applets/notifications/components/FooterLoader.qml (passes the popup flag to the actions)
  - applets/notifications/components/Icon.qml (falls back to the application icon in the popup tile)
- Layer: QML of the notification popup only (no notification backend, D-Bus or C++ is touched). The shared components get
  a `roCard` flag whose default `false` keeps the history delegates (`DelegateHistory*.qml`, `FullRepresentation.qml`) on
  the upstream layout and styling.
- Reason (Ro-ASD): the approved Ro notification look is the "N1 · Ro kart" card: a rounded 40 px application icon tile (subtle
  `alternateBackgroundColor`, icon centred) on the left inside a card with `largeSpacing` inner padding, a small secondary line with the application name and relative time plus the close button on the far right, a
  DemiBold summary slightly larger than the secondary-coloured body, and left-aligned action buttons sized to their
  text (DemiBold, no outlines): the first (default) action is filled with `highlightColor` and uses `highlightedTextColor`,
  the others have a flat Button-colour-set background. Critical notifications tint the icon tile with `negativeBackgroundColor` and draw the icon in
  `negativeTextColor` instead of KDE's vertical stripe. The timeout progress line under the header is removed; timeout
  behaviour itself is unchanged. All colours come from `Kirigami.Theme` and all sizes from `Kirigami.Units`, so the card
  follows the active Plasma style. The popup window frame (including the card outline and its large corner radius) is
  drawn by the Plasma style, which Ro-Theme owns; the patch only uses `Kirigami.Units.cornerRadius * 1.5` for the icon tile
  and the action buttons.
- Override considered: no. The popup layout and its delegates are QML inside the applet module; Plasma style files cannot
  rearrange the header, the icon tile and the action row. Keeping the change as a QML patch in this package also avoids
  forking the notification backend.
- Upstreamable: no, Ro-specific design. The `roCard` flags are written so the upstream components stay usable as-is for
  the history view.
- Verification: built in the Fedora 44 `ro-breeze-build` container with the standalone CMakeLists.txt (`rpmbuild -ba`);
  the QML passed `qmllint`. Visual reference is the "N1 · Ro kart" column of the approved mock (Ro-Theme TEP-12 mock,
  `.n .in .ic .meta .t .b .acts .btn .btn.p`).
- Upgrade risk: medium; the popup delegate and the shared heading/action/icon components are touched. On the next Plasma
  release check `DelegatePopup.qml`, `NotificationPopup.qml`, `HeadingButtons.qml`, `ActionContainer.qml`, `FooterLoader.qml` and `Icon.qml` for
  upstream changes, and confirm the history view still uses the default (non-roCard) path.
