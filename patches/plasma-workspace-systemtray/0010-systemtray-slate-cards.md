## 0010-systemtray-slate-cards

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz), applied after 0001-0009
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/systemtray/qml/ExpandedRepresentation.qml (Ro glass colours from 0002; new local `roTinted`/`roSecondary`)
- Layer: QML of the system tray popup.
- Reason (Ro-ASD): Ro's second colour "arduvaz" (slate, decided 2026-12-13). The Control Center cards (ro-widgets Style.qml) became slate in ro-widgets 0.7.5, but the tray's own cards ("Other applications", notification rows) still used plain gray (`textColor` at 4.5 % / 7.5 %), so the two kinds of cards in one popup differed. They now use the same values as the Control Center: background mixed 4.5 % / 7.5 % toward the text colour, tinted 22 % toward the accent in OKLab (a and b only), alpha 0.92; the border is the 10 % text colour tinted the same way. The tint follows any accent. The Ro second colour setting (kdeglobals `[Ro] SecondaryColor`: `accent`, `off`, or a fixed `r,g,b`, written by Ro-Plasma-Setup and System Settings) is read with QtCore Settings at startup, when Kirigami reports a theme colour change, and when the tray popup expands, instead of a 3-second polling timer.
- Override considered: yes. The tray cannot import Ro-Theme's RoTokens (not on the QML import path of plasmashell), so the formula is repeated here.
- Upstreamable: no, design-specific.
- Verification: release-systemtray dry run built the RPM; Fedora 44 VM with ro-widgets 0.7.5: tray with the Control Center, default accent (Other applications card #232B38 under slate tiles) and red accent #E93D58 (#372528), both follow the accent.
- Upgrade risk: low; three property values, three helper functions and the setting reader.
