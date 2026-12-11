# Ro-KDE-Plasma-Workspace: the Ro-ASD window decoration plugin, derived from KDE Aurorae (v2 engine).
# Built from the Aurorae source archive plus the Ro patches in patches/aurorae (see README.md); no Fedora package is replaced.
%global aurorae_version 6.8.4

Name:           ro-plasma-notifications
Version:        0.1.0
Release:        1%{?dist}
Summary:        Ro-ASD window decoration plugin, derived from KDE Aurorae
License:        GPL-2.0-or-later
URL:            https://github.com/Project-Ro-ASD/Ro-KDE-Plasma-Workspace
Source0:        https://download.kde.org/stable/plasma/%{aurorae_version}/aurorae-%{aurorae_version}.tar.xz
# Ro patches, in order (tests/check-spec.sh checks that every patches/aurorae/*.patch is listed)
Patch0:         0001-aurorae-ro-centre-caption-on-title-bar.patch
Patch1:         0002-aurorae-ro-plugin-and-theme-dir.patch

BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  gcc-c++
BuildRequires:  kf6-rpm-macros
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6UiTools)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(KF6ColorScheme)
BuildRequires:  cmake(KF6Config)
BuildRequires:  cmake(KF6CoreAddons)
BuildRequires:  cmake(KF6I18n)
BuildRequires:  cmake(KF6KCMUtils)
BuildRequires:  cmake(KF6NewStuff)
BuildRequires:  cmake(KF6Package)
BuildRequires:  cmake(KF6Svg)
BuildRequires:  cmake(KF6WindowSystem)
BuildRequires:  cmake(KDecoration3)

Requires:       kwin
# Button tooltips and the theme settings page come from Fedora's Aurorae.
Recommends:     aurorae

%description
The window decoration plugin of Ro-ASD. It is the Aurorae v2 engine with a
centred caption that stays at the middle of the title bar when the buttons are
on one side only. It is a separate plugin (org.ro.notifications) next to
Fedora's Aurorae and reads its themes from /usr/share/ro-aurorae/themes, where
Ro-Theme installs Ro Dark and Ro Light.

%prep
%autosetup -p1 -n aurorae-%{aurorae_version}

%build
%cmake_kf6 -DBUILD_TESTING=OFF
%cmake_build --target aurorae_v2

%install
install -Dm0755 %{__cmake_builddir}/bin/org.ro.notifications.so \
    %{buildroot}%{_qt6_plugindir}/org.kde.kdecoration3/org.ro.notifications.so

%files
%license LICENSES/*
%{_qt6_plugindir}/org.kde.kdecoration3/org.ro.notifications.so

%changelog
* Fri Dec 11 2026 Project Ro-ASD <contact@roasd.org> - 0.1.0-1
- First package: the Aurorae v2 plugin from Aurorae 6.8.4 as org.ro.notifications, reading
  ro-aurorae/themes, with the caption centred on the whole title bar (Ro-Theme-Docs WD-25).
