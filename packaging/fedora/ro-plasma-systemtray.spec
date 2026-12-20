# Ro-KDE-Plasma-Workspace: the Ro-ASD system tray applet, derived from KDE Plasma's
# system tray applet (plasma-workspace, applets/systemtray).
# Built from the plasma-workspace source archive plus the Ro patches in
# patches/plasma-workspace-systemtray; no Fedora package is replaced.
%global plasma_workspace_version 6.8.4
%global plasma_workspace_series 6.8

Name:           ro-plasma-systemtray
Version:        0.3.2
Release:        1%{?dist}
Summary:        Ro-ASD system tray applet, derived from KDE Plasma
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://github.com/Project-Ro-ASD/Ro-KDE-Plasma-Workspace
Source0:        https://download.kde.org/stable/plasma/%{plasma_workspace_version}/plasma-workspace-%{plasma_workspace_version}.tar.xz
# Standalone build root: builds only libdbusmenuqt and applets/systemtray.
Source1:        systemtray-CMakeLists.txt
# Ro patches, in order (tests/check-spec.sh checks that every patches/plasma-workspace-systemtray/*.patch is listed)
Patch0:         0001-systemtray-ro-plugin-id.patch
Patch1:         0002-systemtray-ro-design.patch
Patch2:         0003-systemtray-panel-items.patch
Patch3:         0004-systemtray-control-center.patch
Patch4:         0005-systemtray-control-center-cells-menu.patch
Patch5:         0006-systemtray-control-center-gap.patch
Patch6:         0007-systemtray-other-apps-menu.patch
Patch7:         0008-systemtray-control-center-late-applet.patch
Patch8:         0009-systemtray-reload-after-script.patch
Patch9:         0010-systemtray-slate-cards.patch

BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  kf6-rpm-macros
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Plasma)
BuildRequires:  cmake(PlasmaQuick)
BuildRequires:  cmake(KF6Config)
BuildRequires:  cmake(KF6I18n)
BuildRequires:  cmake(KF6IconThemes)
BuildRequires:  cmake(KF6ItemModels)
BuildRequires:  cmake(KF6JobWidgets)
BuildRequires:  cmake(KF6KIO)
BuildRequires:  cmake(KF6Service)
BuildRequires:  cmake(KF6StatusNotifierItem)
BuildRequires:  cmake(KF6WindowSystem)
BuildRequires:  cmake(KF6XmlGui)

Requires:       plasma-workspace >= %{plasma_workspace_series}
Requires:       plasma-workspace < 6.9

%description
The system tray applet of Ro-ASD. It is based on the Plasma system tray applet
(applets/systemtray) from plasma-workspace %{plasma_workspace_version}, built as
a separate plugin (org.ro.systemtray) with its private QML module
(org.ro.private.systemtray) next to Fedora's org.kde.plasma.systemtray. It
carries the Ro "R · Önce bildirimler" popup design without replacing any Fedora
file.

%prep
%autosetup -p1 -n plasma-workspace-%{plasma_workspace_version}
# Build only libdbusmenuqt and applets/systemtray with the standalone build root.
cp %{SOURCE1} CMakeLists.txt

%build
%cmake_kf6 -DBUILD_TESTING=OFF
%cmake_build --target org.ro.systemtray systemtrayplugin

%install
%cmake_install
# Plasma loads an applet's QML translations from plasma_applet_<plugin id>.
for po in po/*/plasma_applet_org.kde.plasma.systemtray.po; do
    lang=$(basename $(dirname $po))
    install -d %{buildroot}%{_datadir}/locale/$lang/LC_MESSAGES
    msgfmt -o %{buildroot}%{_datadir}/locale/$lang/LC_MESSAGES/plasma_applet_org.ro.systemtray.mo $po
done
%find_lang plasma_applet_org.ro.systemtray

%files -f plasma_applet_org.ro.systemtray.lang
%license LICENSES/GPL-2.0-or-later.txt LICENSES/LGPL-2.0-or-later.txt
%{_qt6_plugindir}/plasma/applets/org.ro.systemtray.so
%{_qt6_qmldir}/org/ro/private/systemtray/

%changelog
* Sun Dec 20 2026 Project Ro-ASD <contact@roasd.org> - 0.3.2-1
- 0.3.1'deki yeniden eşitleme çalışmıyordu: Connections içindeki
  onAppletChanged/onItemIdChanged hedef uygulamacığa bağlanıyordu ("non-existent
  property"). Satırın kendi değişiklikleri ikinci bir Connections ile izleniyor;
  Denetim Merkezi devre dışı bırakılıp yeniden açılınca tepsiye geri geliyor (0004)

* Sun Dec 20 2026 Project Ro-ASD <contact@roasd.org> - 0.3.1-1
- Denetim Merkezi paket güncellemesi, devre dışı bırakıp yeniden etkinleştirme
  veya reloadConfig sonrasında tepsiden kayboluyordu: controlCenterInstantiator
  delegesi root.controlCenterApplet bağını applet/itemId değiştiğinde yeniden
  eşitler ve geçişleri günlüğe yazar (0004)

* Fri Dec 18 2026 Project Ro-ASD <contact@roasd.org> - 0.3.0-1
- 0.2.9 derlenmiyordu: ExpandedRepresentation.qml'de Component.onCompleted
  iki kez atanmıştı; ara renk ilk okuması ayar nesnesine taşındı

* Fri Dec 18 2026 Project Ro-ASD <contact@roasd.org> - 0.2.9-1
- Ara renk (kdeglobals [Ro] SecondaryColor) 3 sn yoklama yerine açılışta,
  tema değişince ve tepsi açılınca okunur

* Wed Dec 16 2026 Project Ro-ASD <contact@roasd.org> - 0.2.8-1
- Yeniden yayın: v0.2.7'nin CI kontrolü geçici ağ hatasıyla düşmüştü

* Mon Dec 14 2026 Project Ro-ASD <contact@roasd.org> - 0.2.7-1
- The tray's own cards (Other applications, notification rows) use the Ro
  second colour (slate), like the Control Center cards; it follows the accent
  (0010)

* Sun Dec 13 2026 Project Ro-ASD <contact@roasd.org> - 0.2.6-1
- A desktop script that changes which items show in the panel takes effect
  at once; before, the change showed only after the panel restarted (0009)

* Sun Dec 13 2026 Project Ro-ASD <contact@roasd.org> - 0.2.5-1
- Control Center's icons show in the panel on a new account's first login;
  they were missing until the panel restarted (0008)

* Sun Dec 13 2026 Project Ro-ASD <contact@roasd.org> - 0.2.4-1
- Right click on an "Other applications" card opens a menu: show the item
  in the panel or remove it from there, hide it (as the tray settings page
  does), the app's own menu for status notifier items, or Configure for
  widgets (0007)

* Sat Dec 12 2026 Project Ro-ASD <contact@roasd.org> - 0.2.3-1
- The "..." menu in an opened tray item's header opens and closes with one
  click again; it lists only visible actions and no second "Configure" (0002).

* Sat Dec 12 2026 Project Ro-ASD <contact@roasd.org> - 0.2.2-1
- The gap between the app icons and Control Center's icons matches the
  others: no extra end padding while Control Center is in the tray (0006).

* Sat Dec 12 2026 Project Ro-ASD <contact@roasd.org> - 0.2.1-1
- Control Center's icons use the tray's own cell length, so the gap between
  the app icons and Control Center is even; right click on them opens
  Control Center's menu with "Configure…" (0005).

* Sat Dec 12 2026 Project Ro-ASD <contact@roasd.org> - 0.2.0-1
- Unified tray (TEP-15): hosts Ro Control Center (org.ro.controlcenter) next
  to the arrow; the arrow, app icons and Control Center icons form one group
  and the open popup highlights the whole group.
- The arrow and the tray shortcut open the Control Center home page; the
  "Diğer uygulamalar" section at its bottom lists the other tray items.
- The system tray version is now kept in this spec only.

* Sat Dec 12 2026 Project Ro-ASD <contact@roasd.org> - 0.1.0-1
- First package: the Plasma system tray applet from plasma-workspace 6.8.4
  built standalone as org.ro.systemtray with QML module
  org.ro.private.systemtray, the R "Önce bildirimler" popup layout, and
  translations installed under plasma_applet_org.ro.systemtray.
- Panel row: hover background on tray icons and the arrow; the popup
  opened from the arrow highlights only the arrow.
