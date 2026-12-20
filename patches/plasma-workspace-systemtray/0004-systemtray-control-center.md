## 0004-systemtray-control-center

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/systemtray/qml/main.qml (Control Center `org.ro.controlcenter` is kept out of the icon grid; its panel row gets its own slot at the end of the group; helper that opens Control Center at a section; the tray shortcut opens its home page)
  - applets/systemtray/qml/ExpanderArrow.qml (the arrow opens Control Center's home page when it is in the tray)
  - applets/systemtray/qml/ExpandedRepresentation.qml (popup takes Control Center's size and hides the tray header while it is open; the "Other" cards move to the bottom of Control Center's home page as "Other applications" and list every app icon plus the hidden applets; Back returns to Control Center)
- Layer: QML of the system tray only (no C++ changes).
- Reason (Ro-ASD): TEP-15 decision "Birleşik tepsi" (2026-12-12). The arrow, third-party icons and Control Center icons are one group in the panel, highlighted together while the popup is open, and they all open one popup: Control Center's home page with the remaining items below it, or the Control Center page of the clicked icon.
- Override considered: no. Hosting a wide applet row outside the icon grid and routing the expander are decided in the tray's QML.
- Upstreamable: no, Ro-specific.
- Verification: built in the Fedora 44 `ro-breeze-build` container and tested in a nested Plasma session with ro-widgets' Control Center (needs the `X-Plasma-NotificationAreaCategory` metadata and the `trayFooter` property from ro-widgets).
- Upgrade risk: medium; `main.qml` and `ExpandedRepresentation.qml` are touched. Without Control Center in the tray the previous behaviour stays.
- Follow-up fix (2026-12-20): `controlCenterInstantiator`'s delegate previously assigned `root.controlCenterApplet` only in `Component.onCompleted`. When `org.ro.controlcenter` is stopped and restarted while `plasmashell` runs (package update via `PlasmoidRegistry::packageInstalled`, disabling then re-enabling in tray settings, or `tray.reloadConfig()` via 0009), `PlasmoidModel` keeps the same row and only emits `dataChanged` for the `applet` role, so the delegate is not recreated and the slot stayed empty until `plasmashell` restarted. The delegate now tracks `boundApplet` and re-syncs `root.controlCenterApplet` via `syncControlCenter()` from `Component.onCompleted`, `onAppletChanged`, and `onItemIdChanged`, clears it when the applet becomes null or on destruction, and logs each actual set/clear transition with `console.info("Ro systemtray: ...")`.

The row's own `applet`/`itemId` changes are watched by a nested `Connections` (`rowWatcher`, target = the row): handlers written directly in the delegate `Connections` would bind to its target applet instead and never run (0.3.2).
