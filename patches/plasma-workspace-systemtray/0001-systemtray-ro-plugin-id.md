## 0001-systemtray-ro-plugin-id

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/systemtray/CMakeLists.txt (applet target `org.ro.systemtray`, private QML module URI `org.ro.private.systemtray`)
  - applets/systemtray/metadata.json (`Name` "Ro System Tray", `Name[tr]` "Ro Tepsi")
- Layer: applet identity only (no C++ logic, D-Bus or QML layout is touched).
- Reason (Ro-ASD): the system tray applet must be installable as its own plugin `org.ro.systemtray` with its own
  private QML module `org.ro.private.systemtray` next to Fedora's `org.kde.plasma.systemtray`, so the Ro panel can
  host it without replacing any Fedora file. The C++ translation domain stays `plasma_applet_org.kde.plasma.systemtray`,
  while QML translations are installed by the spec as `plasma_applet_org.ro.systemtray.mo`.
- Override considered: yes. Plasma applet plugin ids and QML module URIs are compiled into the plugin binary and
  cannot be overridden by configuration.
- Upstreamable: no, Ro-specific identity.
- Verification: built in the Fedora 44 `ro-breeze-build` container with `systemtray-CMakeLists.txt`; produces
  `org.ro.systemtray.so` and `org/ro/private/systemtray/` without colliding with Fedora's `plasma-workspace`.
- Upgrade risk: low; identity strings in one `CMakeLists.txt` and `metadata.json`.
