# Ro-KDE-Plasma-Workspace: the Ro-ASD image wallpaper page, derived from KDE Plasma's
# image wallpaper (plasma-workspace, wallpapers/image/imagepackage).
# Built as a noarch overlay from the plasma-workspace source archive plus the Ro patch in
# patches/plasma-workspace-wallpaper-image; no Fedora package is replaced.
%global plasma_workspace_version 6.8.4
%global plasma_workspace_series 6.8

Name:           ro-plasma-wallpaper-image
Version:        0.1.0
Release:        1%{?dist}
Summary:        Ro-ASD image wallpaper page, derived from KDE Plasma
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://github.com/Project-Ro-ASD/Ro-KDE-Plasma-Workspace
BuildArch:      noarch
Source0:        https://download.kde.org/stable/plasma/%{plasma_workspace_version}/plasma-workspace-%{plasma_workspace_version}.tar.xz
# Session script that enables the overlay for matching plasma-workspace series.
Source1:        ro-wallpaper-image.sh
# Ro translation template and Turkish catalog (po/ro-plasma-wallpaper-image/).
Source2:        ro-plasma-wallpaper-image.pot
Source3:        tr.po
# Ro patches, in order (tests/check-spec.sh checks that every patches/plasma-workspace-wallpaper-image/*.patch is listed)
Patch0:         0001-image-accent-tint.patch

BuildRequires:  gettext
BuildRequires:  qt6-qtshadertools

Requires:       plasma-workspace >= %{plasma_workspace_series}
Requires:       plasma-workspace < 6.9

%description
The image wallpaper page of Ro-ASD. It is based on the Plasma image wallpaper
(wallpapers/image/imagepackage) from plasma-workspace %{plasma_workspace_version},
kept under the same plugin id org.kde.image, with an optional "Follow accent
colour" tint and accent colour swatches. It is installed as an overlay enabled
by an XDG_DATA_DIRS session script only when plasma-workspace matches the series
it was built for, without replacing any Fedora file.

%prep
%autosetup -p1 -n plasma-workspace-%{plasma_workspace_version}

%build
%{_libdir}/qt6/bin/qsb --glsl "100 es,120,150" --hlsl 50 --msl 12 \
    -o wallpapers/image/imagepackage/contents/shaders/tint.frag.qsb \
    wallpapers/image/imagepackage/contents/shaders/tint.frag

%install
install -d %{buildroot}%{_datadir}/ro-plasma-wallpaper-image/xdg/plasma/wallpapers
cp -a wallpapers/image/imagepackage %{buildroot}%{_datadir}/ro-plasma-wallpaper-image/xdg/plasma/wallpapers/org.kde.image
printf '%s\n' '%{plasma_workspace_series}' > %{buildroot}%{_datadir}/ro-plasma-wallpaper-image/plasma-series
install -d %{buildroot}%{_sysconfdir}/xdg/plasma-workspace/env
install -m 0644 %{SOURCE1} %{buildroot}%{_sysconfdir}/xdg/plasma-workspace/env/ro-wallpaper-image.sh
# Ro's own strings use the ro-plasma-wallpaper-image translation domain.
install -d %{buildroot}%{_datadir}/locale/tr/LC_MESSAGES
msgfmt --check -o %{buildroot}%{_datadir}/locale/tr/LC_MESSAGES/ro-plasma-wallpaper-image.mo %{SOURCE3}
%find_lang ro-plasma-wallpaper-image

%files -f ro-plasma-wallpaper-image.lang
%{_datadir}/ro-plasma-wallpaper-image/
%{_sysconfdir}/xdg/plasma-workspace/env/ro-wallpaper-image.sh

%changelog
* Fri Dec 18 2026 Project Ro-ASD <contact@roasd.org> - 0.1.0-1
- First package: the Plasma image wallpaper page from plasma-workspace 6.8.4
  installed as an overlay under the same org.kde.image plugin id, with an
  optional "Follow accent colour" tint, accent colour swatches and a custom
  colour picker. Enabled only for the matching plasma-workspace series.
