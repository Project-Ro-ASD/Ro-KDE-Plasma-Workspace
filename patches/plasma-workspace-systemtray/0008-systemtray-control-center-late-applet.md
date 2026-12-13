## 0008-systemtray-control-center-late-applet

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/systemtray/qml/main.qml (Control Center's panel slot is 1 px instead of 0 until its row exists)
- Layer: QML of the system tray only (no C++ changes).
- Reason (Ro-ASD): on a new account the Ro layout script adds `org.ro.controlcenter` to `extraItems` after the tray has loaded. Control Center then joins 0004's panel slot after the layout has run; the slot took its width from Control Center's row, which did not exist yet, so the slot was 0 px wide, and a 0 px applet never builds its compact row. The first session showed no network, volume or brightness icons (only the expander) until the panel restarted. A 1 px slot gives the applet a size, it builds its row, and the slot takes the row's width.
- Override considered: no.
- Upstreamable: no, Ro-specific (0004).
- Verification: Fedora 44 VM, account profile removed and logged in again; Control Center's icons are in the panel on the first login.
- Upgrade risk: low; one handler in `main.qml`.
