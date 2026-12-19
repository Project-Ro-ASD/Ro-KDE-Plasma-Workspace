# Ro-KDE-Plasma-Workspace: the Ro-ASD notifications applet, derived from KDE Plasma's
# notifications applet (plasma-workspace, applets/notifications).
# Built from the plasma-workspace source archive plus the Ro patch in patches/plasma-workspace
# (see README.md); no Fedora package is replaced.
%global plasma_workspace_version 6.8.4
%global plasma_workspace_series 6.8

Name:           ro-plasma-notifications
Version:        0.1.2
Release:        1%{?dist}
Summary:        Ro-ASD notifications applet, derived from KDE Plasma
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://github.com/Project-Ro-ASD/Ro-KDE-Plasma-Workspace
Source0:        https://download.kde.org/stable/plasma/%{plasma_workspace_version}/plasma-workspace-%{plasma_workspace_version}.tar.xz
# Standalone build root: replaces the top-level CMakeLists.txt so only applets/notifications is built.
Source1:        standalone-CMakeLists.txt
# Ro patches, in order (tests/check-spec.sh checks that every patches/plasma-workspace/*.patch is listed)
Patch0:         0001-notifications-ro-plugin-id.patch
Patch1:         0002-notifications-ro-popup-design.patch
Patch2:         0003-notifications-ro-history-g2.patch
Patch3:         0004-notifications-ro-app-menu.patch
Patch4:         0005-notifications-ro-pulse-placement.patch

BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  kf6-rpm-macros
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(Plasma)
BuildRequires:  cmake(PlasmaQuick)
BuildRequires:  cmake(LibNotificationManager)
BuildRequires:  cmake(KF6Config)
BuildRequires:  cmake(KF6CoreAddons)
BuildRequires:  cmake(KF6GlobalAccel)
BuildRequires:  cmake(KF6I18n)
BuildRequires:  cmake(KF6ItemModels)
BuildRequires:  cmake(KF6KIO)
BuildRequires:  cmake(KF6Notifications)
BuildRequires:  cmake(KF6Service)
BuildRequires:  cmake(PlasmaWaylandProtocols)
BuildRequires:  wayland-devel

Requires:       plasma-workspace >= %{plasma_workspace_series}
Requires:       plasma-workspace < 6.9

%description
The notifications applet of Ro-ASD. It is based on the Plasma notifications
applet (applets/notifications) from plasma-workspace %{plasma_workspace_version},
built as a separate plugin (org.ro.notifications) next to Fedora's own
org.kde.plasma.notifications. It carries the Ro applet identity and the "N1 · Ro
kart" popup design and the "G2 · Lacivert başlık" history view; the
notification backend and D-Bus interfaces are the upstream ones. It is installed so the Ro panel can host it under
its own plugin id without replacing any Fedora file.

%prep
%autosetup -p1 -n plasma-workspace-%{plasma_workspace_version}
# Build only applets/notifications with the standalone build root.
cp %{SOURCE1} CMakeLists.txt

%build
%cmake_kf6 -DBUILD_TESTING=OFF
%cmake_build --target org.ro.notifications

%install
%cmake_install
# Plasma loads an applet's QML translations from plasma_applet_<plugin id>, so
# KDE's translations of this applet are compiled under the Ro plugin id.
for po in po/*/plasma_applet_org.kde.plasma.notifications.po; do
    lang=$(basename $(dirname $po))
    install -d %{buildroot}%{_datadir}/locale/$lang/LC_MESSAGES
    msgfmt -o %{buildroot}%{_datadir}/locale/$lang/LC_MESSAGES/plasma_applet_org.ro.notifications.mo $po
done
%find_lang plasma_applet_org.ro.notifications

%files -f plasma_applet_org.ro.notifications.lang
%license LICENSES/GPL-2.0-or-later.txt LICENSES/LGPL-2.0-or-later.txt
%{_qt6_plugindir}/plasma/applets/org.ro.notifications.so

%changelog
* Sat Dec 19 2026 Project Ro-ASD <contact@roasd.org> - 0.1.2-1
- Ro Pulse placement: while Ro Pulse runs and shows notifications itself
  (org.ro.Pulse Placement() notifications=pulse), notification popups are not
  shown; the notifications stay in the history and their sound is still
  played. Without Ro Pulse, or with system/both, popups work as before. Job
  popups are unchanged.

* Sat Dec 12 2026 Project Ro-ASD <contact@roasd.org> - 0.1.1-1
- Every notification popup and history row gets a small "..." menu with a
  "Show popups" switch for that application (unchecked: no popups, the
  notifications stay in the history) and "Configure", which opens the
  application's page of the notifications settings.
- History: job progress bars (file copies) show again as the thin Ro bar;
  popups keep KDE's progress bar.
- History: an application icon that loads late is no longer hidden for good.

* Fri Dec 11 2026 Project Ro-ASD <contact@roasd.org> - 0.1.0-1
- First package: the Plasma notifications applet from plasma-workspace 6.8.4
  built standalone as org.ro.notifications.
- Popup notifications get the N1 "Ro kart" look: rounded app icon tile, app
  name and relative time header, bold summary, secondary body text, pill
  action buttons (first one highlighted), no timeout line and no critical
  stripe. The history view and the notification backend are unchanged.
- History popup gets the G2 "Lacivert başlık" look: navy header band with
  Notifications title, Do Not Disturb switch, Clear All pill and settings
  button; compact separator-divided rows with 32 px icon tiles, group
  caption chips and thin 4 px job progress bars.
- KDE's translations of the applet are installed under the Ro plugin id so
  the applet's own strings are translated.
