# Architecture

## Purpose

Ro-KDE-Plasma-Workspace keeps the Plasma-side changes for the Ro-ASD notifications applet that cannot be expressed through
configuration: KDE Plasma's notifications applet from `plasma-workspace` 6.8.4 (`applets/notifications`) is built and
installed under its own plugin id `org.ro.notifications`, next to Fedora's `org.kde.plasma.notifications`, and its popup
uses the approved "N1 · Ro kart" design.

The notification backend, the D-Bus interfaces and the history view stay upstream. The popup design is a QML patch on the
popup delegate; shared components get popup-only flags (`roCard` on the action row and its loader) that the history
delegates leave at their default `false`.

## Where each property lives

| Property | Owner | How |
|---|---|---|
| Panel placement, Plasma style, colours, theme files | Ro-Theme | Plasma configuration and theme packages |
| Notification popup design (N1) | **this repository** | patch 0002 on the popup delegate of `applets/notifications` |
| Applet identity `org.ro.notifications` | **this repository** | patch 0001 |
| Per-app mute / notification settings menu on popup and history cards | **this repository** | patch 0004 (writes `plasmanotifyrc` through `NotificationManager.Settings`) |
| Standalone build of one applet | **this repository** | `packaging/fedora/standalone-CMakeLists.txt` |
| Qt widget style | Ro-Style | Qt widget style |

## Why a patch

A Plasma applet's plugin id is the installed `.so` file name, and its QML module URI `plasma.applet.<id>` is compiled into
the binary. Neither can be changed by configuration. Renaming the applet in `applets/notifications/CMakeLists.txt`,
`metadata.json` and the QML imports is therefore the smallest change that gives the applet its own identity.

The C++ translation domain stays `plasma_applet_org.kde.plasma.notifications`, whose `.mo` files Fedora's
`plasma-workspace` ships. Plasma, however, loads an applet's QML strings from `plasma_applet_<plugin id>`, so the spec
compiles the upstream `po/*/plasma_applet_org.kde.plasma.notifications.po` files from the source archive into
`plasma_applet_org.ro.notifications.mo`.
`X-Plasma-NotificationAreaCategory` stays so the system tray can host the applet.

## Standalone build

The upstream `applets/notifications/CMakeLists.txt` is written to be included from the top of the `plasma-workspace` tree.
`packaging/fedora/standalone-CMakeLists.txt` replaces that top-level file for this package: it does the ECM/Qt6/KF6/Plasma
setup and then `add_subdirectory(applets/notifications)` only. The spec copies it over the extracted source's
`CMakeLists.txt` in `%prep`. Nothing else from `plasma-workspace` is built.

## Downstream model

As with the model: Ro-KDE-KWin: (A) a name-preserving rebuild of Fedora's `plasma-workspace` would race Fedora updates and need a
Ro-Repo override; (B) a separate plugin built from the same source next to Fedora's. B was chosen (patch 0001). The
package requires `plasma-workspace` of the same major.minor series so the ABI of `libnotificationmanager`,
`libplasma` and Qt matches, and installs only
`/usr/lib64/qt6/plugins/plasma/applets/org.ro.notifications.so`.

## Out of scope

Out of scope: Ro-Theme, Ro-Infrastructure registration, the notification history design, and the rest of
`plasma-workspace` (shell, runners, other applets).
