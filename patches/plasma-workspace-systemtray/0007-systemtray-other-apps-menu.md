## 0007-systemtray-other-apps-menu

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/systemtray/qml/ExpandedRepresentation.qml (adds right-click context menu on "Other applications" cards with "Show in panel" (or "Remove from panel" for an item already shown there), "Hide", "Application menu" for StatusNotifier items, and "Configure…" for Plasmoid items)
- Layer: QML of the system tray only (no C++ changes).
- Reason (Ro-ASD): F11 — allow moving hidden tray items to the panel, disabling them (matching KDE's tray settings logic), or opening their native context menu / configuration directly from the "Other applications" cards in Control Center's tray footer.
- Override considered: no. The "Other applications" cards are created in `ExpandedRepresentation.qml` (patch 0004).
- Upstreamable: no, Ro-specific ("Other applications" section inside Control Center).
- Verification: `bash tests/check-patches.sh` (pinned tarball), `bash tests/check-spec.sh`, `python3 scripts/validate.py` and unittest pass. Built in the Fedora 44 container and tried in a Fedora 44 VM with Control Center in the Ro tray: right click on a status notifier card (KDE Connect) shows the menu; "Show in panel" puts its icon in the panel and the item then offers "Remove from panel"; "Hide" on the Xwayland video bridge writes `disabledStatusNotifiers` and removes its card; "Configure…" on the weather widget card opens its settings window.
- Upgrade risk: low; only `itemCard` / `cardMouse` and a helper on `popup` in `ExpandedRepresentation.qml` are touched.
