## 0001-image-accent-tint

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - wallpapers/image/imagepackage/contents/config/main.xml (new FollowAccent, TintSource, TintColor, TintStrength, TintBalance entries)
  - wallpapers/image/imagepackage/contents/ui/config.qml (cfg_* properties for the new entries including TintBalance, passed to ThumbnailsComponent)
  - wallpapers/image/imagepackage/contents/ui/ThumbnailsComponent.qml (header re-laid out with Balance/Intensity sliders on the left, accent swatches in the centre and the Follow accent switch with the Add/Get New/slideshow actions on the right, sliders hidden (opacity, so the header keeps its height) when FollowAccent is off; in a narrow window the three groups go below each other, the switch first; tint options passed to the grid delegates)
  - wallpapers/image/imagepackage/contents/ui/WallpaperDelegate.qml (RoAccentTint around the thumbnail preview and its blurred background with strength and balance, so grid thumbnails preview the tint before Apply)
  - wallpapers/image/imagepackage/contents/ui/main.qml (tint around ImageStackView when FollowAccent is on, with strength and balance)
  - new files: contents/ui/RoAccentTintBar.qml, contents/ui/RoAccentTintSliders.qml, contents/ui/RoAccentTint.qml, contents/shaders/tint.frag
- Layer: QML and config only, additive (the plugin id `org.kde.image`, page layout and stock strings/behaviour stay;
  no C++, D-Bus, notification backend or drawing code is touched)
- Translations: Ro's new QML strings (Follow accent colour, Balance, Intensity, Reset balance, Reset intensity,
  Select Accent Colour and the follow switch tooltip) use their own translation domain `ro-plasma-wallpaper-image`
  instead of KDE's `plasma_wallpaper_org.kde.image`. KDE's own strings stay on the KDE domain. The catalogs live in
  `po/ro-plasma-wallpaper-image/` (`ro-plasma-wallpaper-image.pot` and `tr.po`); the spec compiles `tr.po` with
  `msgfmt` into `%{_datadir}/locale/tr/LC_MESSAGES/ro-plasma-wallpaper-image.mo` and lists it with `%find_lang`.
- Reason (Ro-ASD): the stock Image wallpaper page has no option to tint the picture with the system accent colour.
  This patch adds an optional "Follow accent colour" switch with a row of accent swatches, a custom colour picker and,
  in the header next to them (sliders left, swatches centre, switch and actions right), a balance slider (-100..100,
  step 5, centred at 0, double-click resets, its own reset button) and an intensity slider (0-100 %, step 5, its own
  reset button; 0 % shows the original picture and disables the shader layer). The sliders can shrink to 4 grid units
  so the header does not overlap at narrow widths. Balance remaps the
  luminance before the accent ramp (`t = pow(t, exp2(-balance * 1.6))`) so positive values lift mid-tones toward the
  accent and negative values push toward shadow; the strength mix stays after it. Thumbnails and the real wallpaper
  use the same balance and strength path. When the switch is off no layer is created and the wallpaper is rendered as
  stock. While the switch is on, each thumbnail in
  the image grid is tinted live with the unsaved selection (system accent or the picked swatch/custom colour), before
  Apply. The .qsb shader is compiled at build time by the spec (and by tests/build-image-pkg.sh locally), not stored in
  the patch.
- Override considered: yes. The tint is a fragment shader layered over the wallpaper image and a row of controls in the
  config page; neither can be expressed by Plasma style or colour scheme configuration (Ro-Theme).
- Upstreamable: maybe; the tint is Ro-specific and uses Ro's own swatch palette, so it is kept as a local patch.
- Verification: tests/build-image-pkg.sh applies the patch to the 6.8.4 tarball with --fuzz=0, copies the imagepackage
  and compiles tint.frag.qsb; `$HOME/.local/share/ro-dev/try-image.sh .work/image-pkg /tmp/ro-image-check.png` renders
  the bar (switch off / swatches + eyedropper + intensity slider + switch on) and the tint (original, dark blue,
  dark yellow, light blue, 50 % dark blue) with no QML errors; the balance shader was also rendered at -0.6 and +0.6
  (positive brighter than negative) and the sliders row was instantiated without QML errors; `msgfmt --check -o /dev/null
  po/ro-plasma-wallpaper-image/tr.po` passes.
- Upgrade risk: low/medium; the patch touches the image wallpaper QML and its config schema. On the next Plasma release
  check that main.xml entries, the ThumbnailsComponent header `actions` list and WallpaperDelegate thumbnail contents,
  and main.qml's ImageStackView structure are unchanged, and rebuild tint.frag.qsb.
