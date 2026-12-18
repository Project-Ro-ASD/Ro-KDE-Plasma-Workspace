## 0001-image-accent-tint

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - wallpapers/image/imagepackage/contents/config/main.xml (new FollowAccent, TintSource, TintColor entries)
  - wallpapers/image/imagepackage/contents/ui/config.qml (cfg_* properties for the new entries, passed to ThumbnailsComponent)
  - wallpapers/image/imagepackage/contents/ui/ThumbnailsComponent.qml (one action in the header with the tint bar; effective tint colour and theme passed to the grid delegates)
  - wallpapers/image/imagepackage/contents/ui/WallpaperDelegate.qml (RoAccentTint around the thumbnail preview and its blurred background, so grid thumbnails preview the tint before Apply)
  - wallpapers/image/imagepackage/contents/ui/main.qml (tint around ImageStackView when FollowAccent is on)
  - new files: contents/ui/RoAccentTintBar.qml, contents/ui/RoAccentTint.qml, contents/shaders/tint.frag
- Layer: QML and config only, additive (the plugin id `org.kde.image`, page layout and stock strings/behaviour stay;
  no C++, D-Bus, notification backend or drawing code is touched)
- Reason (Ro-ASD): the stock Image wallpaper page has no option to tint the picture with the system accent colour.
  This patch adds an optional "Follow accent colour" switch with a row of accent swatches and a custom colour picker;
  when it is off no layer is created and the wallpaper is rendered as stock. While the switch is on, each thumbnail in
  the image grid is tinted live with the unsaved selection (system accent or the picked swatch/custom colour), before
  Apply. The .qsb shader is compiled at build time by the spec (and by tests/build-image-pkg.sh locally), not stored in
  the patch.
- Override considered: yes. The tint is a fragment shader layered over the wallpaper image and a row of controls in the
  config page; neither can be expressed by Plasma style or colour scheme configuration (Ro-Theme).
- Upstreamable: maybe; the tint is Ro-specific and uses Ro's own swatch palette, so it is kept as a local patch.
- Verification: tests/build-image-pkg.sh applies the patch to the 6.8.4 tarball with --fuzz=0, copies the imagepackage
  and compiles tint.frag.qsb; `$HOME/.local/share/ro-dev/try-image.sh .work/image-pkg /tmp/ro-image-check.png` renders
  the bar (switch off / swatches + eyedropper + switch on) and the tint (original, dark blue, dark yellow, light blue)
  with no QML errors.
- Upgrade risk: low/medium; the patch touches the image wallpaper QML and its config schema. On the next Plasma release
  check that main.xml entries, the ThumbnailsComponent header `actions` list and WallpaperDelegate thumbnail contents,
  and main.qml's ImageStackView structure are unchanged, and rebuild tint.frag.qsb.
