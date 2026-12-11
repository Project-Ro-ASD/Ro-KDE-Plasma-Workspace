## 0001-notifications-ro-plugin-id

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - applets/notifications/CMakeLists.txt (applet target, QML sources, logging category)
  - applets/notifications/metadata.json (Id, Name, Name[tr])
  - applets/notifications/*.qml (QML module import `plasma.applet.org.ro.notifications`)
- Layer: applet identity only (no notification backend, D-Bus or drawing code is touched)
- Reason (Ro-ASD): the applet must be installable as its own plugin `org.ro.notifications` next to Fedora's
  `org.kde.plasma.notifications` so the Ro panel can host it without replacing any Fedora file. Only the plugin id,
  the QML module URI and the visible name change; the C++ translation domain stays `plasma_applet_org.kde.plasma.notifications`
  (QML strings use `plasma_applet_org.ro.notifications`, compiled by the spec from the upstream .po files), and `X-Plasma-NotificationAreaCategory` is kept so
  the system tray can host the applet.
- Override considered: yes. Renaming the installed file or the plugin lookup key by configuration is not possible for a
  Plasma applet: the plugin id is the .so file name and the QML import URI is compiled into the module. A name-preserving
  rebuild of Fedora's plasma-workspace would race Fedora updates and need a Ro-Repo override, which this package avoids.
- Upstreamable: no, Ro-specific identity.
- Verification: built in the Fedora 44 `ro-breeze-build` container with the standalone CMakeLists.txt; the plugin is
  `org.ro.notifications.so`, its embedded metadata reports `Id=org.ro.notifications`, and the QML module imports resolve.
- Upgrade risk: low; identity strings in one CMakeLists.txt, one metadata.json and the QML imports. On the next Plasma
  release check that the applet target name and the `plasma.applet.<id>` import pattern in the QML files are unchanged.
