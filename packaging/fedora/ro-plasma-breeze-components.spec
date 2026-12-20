# Ro-KDE-Plasma-Workspace: the Ro-ASD org.kde.breeze.components overlay, derived from
# KDE Plasma (plasma-workspace, lookandfeel/components).
# Built from the plasma-workspace source archive plus the Ro patch in
# patches/plasma-workspace-breeze-components; no Fedora package is replaced.
%global plasma_workspace_version 6.8.4
%global plasma_workspace_series 6.8

Name:           ro-plasma-breeze-components
Version:        0.1.0
Release:        1%{?dist}
Summary:        Ro-ASD org.kde.breeze.components QML overlay, derived from KDE Plasma
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://github.com/Project-Ro-ASD/Ro-KDE-Plasma-Workspace
Source0:        https://download.kde.org/stable/plasma/%{plasma_workspace_version}/plasma-workspace-%{plasma_workspace_version}.tar.xz
# Standalone build root: builds only the org.kde.breeze.components QML module into a Ro-owned prefix.
Source1:        breeze-components-CMakeLists.txt
# Session script that enables the overlay for the matching plasma-workspace series.
Source2:        ro-plasma-breeze-components.sh
# Ro patches, in order (tests/check-spec.sh checks that every patches/plasma-workspace-breeze-components/*.patch is listed)
Patch0:         0001-actionbutton-accent-highlight.patch

BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  gcc-c++
BuildRequires:  kf6-rpm-macros
BuildRequires:  qt6-qtshadertools
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6ShaderTools)
BuildRequires:  cmake(Plasma)
# PlasmaConfig.cmake find_dependency()s; libplasma-devel does not pull their -devel packages
BuildRequires:  cmake(KF6Config)
BuildRequires:  cmake(KF6CoreAddons)
BuildRequires:  cmake(KF6Package)
BuildRequires:  cmake(KF6Service)
BuildRequires:  cmake(KF6Svg)
BuildRequires:  cmake(KF6WindowSystem)
BuildRequires:  cmake(KF6Kirigami)

Requires:       plasma-workspace >= %{plasma_workspace_series}
Requires:       plasma-workspace < 6.9

%description
The org.kde.breeze.components QML overlay of Ro-ASD. It is built from
lookandfeel/components in plasma-workspace %{plasma_workspace_version} with
ActionButton using the system accent colour (Kirigami.Theme.focusColor /
hoverColor) for hover, focus ring and press highlights on the logout
confirmation screen (ksmserver-logout-greeter). It is installed into
%{_libdir}/ro-plasma-breeze-components/qml and activated via a
plasma-workspace env script setting QML_IMPORT_PATH only when plasma-workspace
matches the series it was built for, without replacing any Fedora file.

%prep
%autosetup -p1 -n plasma-workspace-%{plasma_workspace_version}
# Build only org.kde.breeze.components with the standalone build root.
cp %{SOURCE1} CMakeLists.txt

%build
%cmake_kf6 -DBUILD_TESTING=OFF
%cmake_build --target components componentsplugin

%install
%cmake_install
printf '%s\n' '%{plasma_workspace_series}' > %{buildroot}%{_libdir}/ro-plasma-breeze-components/plasma-series
install -d %{buildroot}%{_sysconfdir}/xdg/plasma-workspace/env
sed 's|@LIBDIR@|%{_libdir}|g' %{SOURCE2} > %{buildroot}%{_sysconfdir}/xdg/plasma-workspace/env/ro-plasma-breeze-components.sh
chmod 0644 %{buildroot}%{_sysconfdir}/xdg/plasma-workspace/env/ro-plasma-breeze-components.sh

%files
%license LICENSES/GPL-2.0-or-later.txt LICENSES/LGPL-2.0-or-later.txt
%{_libdir}/ro-plasma-breeze-components/
%{_sysconfdir}/xdg/plasma-workspace/env/ro-plasma-breeze-components.sh

%changelog
* Sun Dec 20 2026 Project Ro-ASD <contact@roasd.org> - 0.1.0-1
- First package: org.kde.breeze.components built from plasma-workspace 6.8.4
  into %{_libdir}/ro-plasma-breeze-components/qml with ActionButton accent
  hover, 2 px focus ring and press ripple (0001). Activated via
  QML_IMPORT_PATH in /etc/xdg/plasma-workspace/env/ only for the matching
  plasma-workspace series.
