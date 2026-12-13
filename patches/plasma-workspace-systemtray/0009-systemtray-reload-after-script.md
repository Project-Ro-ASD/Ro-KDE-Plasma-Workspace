## 0009-systemtray-reload-after-script

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/systemtray/systemtray.h, systemtray.cpp (`configChanged()` override)
  - applets/systemtray/systemtraysettings.h, systemtraysettings.cpp (public `reload()`)
- Layer: C++ of the system tray.
- Reason (Ro-ASD): Ro's panel update scripts (Ro-Theme `ro-panel-2.0.11.js`) move tray items between `shownItems` and `hiddenItems` with `writeConfig()` and then call `reloadConfig()`. That ends in `Applet::configChanged()`, which the tray did not override, so `SystemTraySettings` kept the values it read at start and the panel showed the old items until it restarted. The override reads the settings again, which updates the models the same way a change from the tray settings page does.
- Override considered: no.
- Upstreamable: possibly; the gap (script `reloadConfig()` is ignored by the tray) exists upstream too.
- Verification: Fedora 44 VM, old account with KDE tray; after the update script runs on login the duplicates are inside ▲ in the same session.
- Upgrade risk: low; one override and one public method.
