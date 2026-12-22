# Ro-KDE-Plasma-Workspace: the Ro-ASD image wallpaper page, derived from KDE Plasma's
# image wallpaper (plasma-workspace, wallpapers/image/imagepackage).
# Built as a noarch overlay from the plasma-workspace source archive plus the Ro patch in
# patches/plasma-workspace-wallpaper-image; no Fedora package is replaced.
%global plasma_workspace_version 6.8.4
%global plasma_workspace_series 6.8

Name:           ro-plasma-wallpaper-image
Version:        0.1.6
Release:        1%{?dist}
Summary:        Ro-ASD image wallpaper page, derived from KDE Plasma
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://github.com/Project-Ro-ASD/Ro-KDE-Plasma-Workspace
BuildArch:      noarch
Source0:        https://download.kde.org/stable/plasma/%{plasma_workspace_version}/plasma-workspace-%{plasma_workspace_version}.tar.xz
# Session script that enables the overlay for matching plasma-workspace series.
Source1:        ro-wallpaper-image.sh
# Login screen: plasmalogin.service drop-in and the script that writes its environment file.
Source100:      ro-wallpaper-image-greeter-env
Source101:      ro-wallpaper-image-greeter.conf
# Ro translation template and catalogs (po/ro-plasma-wallpaper-image/; tests/check-spec.sh checks that every .po is listed)
Source2:        ro-plasma-wallpaper-image.pot
Source3:        tr.po
Source4:        ar.po
Source5:        ast.po
Source6:        az.po
Source7:        be.po
Source8:        bg.po
Source9:        bs.po
Source10:       ca.po
Source11:       ca@valencia.po
Source12:       cs.po
Source13:       da.po
Source14:       de.po
Source15:       el.po
Source16:       en_GB.po
Source17:       eo.po
Source18:       es.po
Source19:       et.po
Source20:       eu.po
Source21:       fi.po
Source22:       fr.po
Source23:       ga.po
Source24:       gl.po
Source25:       he.po
Source26:       hi.po
Source27:       hsb.po
Source28:       hu.po
Source29:       ia.po
Source30:       id.po
Source31:       is.po
Source32:       it.po
Source33:       ja.po
Source34:       ka.po
Source35:       kk.po
Source36:       ko.po
Source37:       lt.po
Source38:       lv.po
Source39:       ml.po
Source40:       nb.po
Source41:       nds.po
Source42:       nl.po
Source43:       nn.po
Source44:       pa.po
Source45:       pl.po
Source46:       pt.po
Source47:       pt_BR.po
Source48:       ro.po
Source49:       ru.po
Source50:       sa.po
Source51:       sk.po
Source52:       sl.po
Source53:       sr.po
Source54:       sr@ijekavian.po
Source55:       sr@ijekavianlatin.po
Source56:       sr@latin.po
Source57:       sv.po
Source58:       ta.po
Source59:       tg.po
Source60:       tok.po
Source61:       uk.po
Source62:       vi.po
Source63:       zh_CN.po
Source64:       zh_TW.po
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
# noarch: %{_libdir} is /usr/lib here, so use the arch-independent wrapper from qt6-qtshadertools
%{_bindir}/qsb-qt6 --glsl "100 es,120,150" --hlsl 50 --msl 12 \
    -o wallpapers/image/imagepackage/contents/shaders/tint.frag.qsb \
    wallpapers/image/imagepackage/contents/shaders/tint.frag

%install
install -d %{buildroot}%{_datadir}/ro-plasma-wallpaper-image/xdg/plasma/wallpapers
cp -a wallpapers/image/imagepackage %{buildroot}%{_datadir}/ro-plasma-wallpaper-image/xdg/plasma/wallpapers/org.kde.image
printf '%s\n' '%{plasma_workspace_series}' > %{buildroot}%{_datadir}/ro-plasma-wallpaper-image/plasma-series
install -d %{buildroot}%{_sysconfdir}/xdg/plasma-workspace/env
install -m 0644 %{SOURCE1} %{buildroot}%{_sysconfdir}/xdg/plasma-workspace/env/ro-wallpaper-image.sh
install -Dm0755 %{SOURCE100} %{buildroot}%{_libexecdir}/ro-plasma-wallpaper-image/greeter-env
install -Dm0644 %{SOURCE101} %{buildroot}%{_prefix}/lib/systemd/system/plasmalogin.service.d/ro-wallpaper-image.conf
# Ro's own strings use the ro-plasma-wallpaper-image translation domain.
for po in \
    %{SOURCE3} %{SOURCE4} %{SOURCE5} %{SOURCE6} %{SOURCE7} %{SOURCE8} %{SOURCE9} %{SOURCE10} %{SOURCE11} %{SOURCE12} \
    %{SOURCE13} %{SOURCE14} %{SOURCE15} %{SOURCE16} %{SOURCE17} %{SOURCE18} %{SOURCE19} %{SOURCE20} %{SOURCE21} %{SOURCE22} \
    %{SOURCE23} %{SOURCE24} %{SOURCE25} %{SOURCE26} %{SOURCE27} %{SOURCE28} %{SOURCE29} %{SOURCE30} %{SOURCE31} %{SOURCE32} \
    %{SOURCE33} %{SOURCE34} %{SOURCE35} %{SOURCE36} %{SOURCE37} %{SOURCE38} %{SOURCE39} %{SOURCE40} %{SOURCE41} %{SOURCE42} \
    %{SOURCE43} %{SOURCE44} %{SOURCE45} %{SOURCE46} %{SOURCE47} %{SOURCE48} %{SOURCE49} %{SOURCE50} %{SOURCE51} %{SOURCE52} \
    %{SOURCE53} %{SOURCE54} %{SOURCE55} %{SOURCE56} %{SOURCE57} %{SOURCE58} %{SOURCE59} %{SOURCE60} %{SOURCE61} %{SOURCE62} \
    %{SOURCE63} %{SOURCE64}; do
    lang=$(basename "$po" .po)
    install -d %{buildroot}%{_datadir}/locale/$lang/LC_MESSAGES
    msgfmt --check -o %{buildroot}%{_datadir}/locale/$lang/LC_MESSAGES/ro-plasma-wallpaper-image.mo "$po"
done
%find_lang ro-plasma-wallpaper-image

%files -f ro-plasma-wallpaper-image.lang
%{_datadir}/ro-plasma-wallpaper-image/
%{_sysconfdir}/xdg/plasma-workspace/env/ro-wallpaper-image.sh
%{_libexecdir}/ro-plasma-wallpaper-image/
%dir %{_prefix}/lib/systemd/system/plasmalogin.service.d
%{_prefix}/lib/systemd/system/plasmalogin.service.d/ro-wallpaper-image.conf

%changelog
* Tue Dec 22 2026 Ro-ASD Maintainers <maintainers@project-ro-asd.org> - 0.1.6-1
- Wallpaper settings no longer log a TypeError when the page switches the
  wallpaper while its configuration is not set yet
- Wallpaper settings header wraps in a narrow window, so the Follow accent colour
  switch is no longer cut off

* Sat Dec 19 2026 Ro-ASD Maintainers <maintainers@project-ro-asd.org> - 0.1.5-1
- Reset balance and Reset intensity are clickable only away from the default and
  then draw their icon in the text colour

* Sat Dec 19 2026 Ro-ASD Maintainers <maintainers@project-ro-asd.org> - 0.1.4-1
- Wallpaper settings header keeps its height while Follow accent colour is off
  (#25)
- Reset balance and Reset intensity buttons are no longer greyed out

* Sat Dec 19 2026 Ro-ASD Maintainers <maintainers@project-ro-asd.org> - 0.1.3-1
- The greeter drop-in files are listed under %files, not %install

* Sat Dec 19 2026 Ro-ASD Maintainers <maintainers@project-ro-asd.org> - 0.1.2-1
- Login screen uses the Ro Image plugin too: plasmalogin.service drop-in sets
  XDG_DATA_DIRS for the greeter (it does not run plasma-workspace env scripts)

* Sat Dec 19 2026 Ro-ASD Maintainers <maintainers@project-ro-asd.org> - 0.1.1-1
- First release; the release check counts translations in the package file list

* Sat Dec 19 2026 Ro-ASD Maintainers <maintainers@project-ro-asd.org> - 0.1.0-1
- Translations for 62 languages

* Fri Dec 18 2026 Project Ro-ASD <contact@roasd.org> - 0.1.0-1
- First package: the Plasma image wallpaper page from plasma-workspace 6.8.4
  installed as an overlay under the same org.kde.image plugin id, with an
  optional "Follow accent colour" tint, accent colour swatches and a custom
  colour picker. Enabled only for the matching plasma-workspace series.
