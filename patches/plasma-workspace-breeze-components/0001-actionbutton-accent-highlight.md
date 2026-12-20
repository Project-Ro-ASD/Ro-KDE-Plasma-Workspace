## 0001-actionbutton-accent-highlight

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/plasma-workspace-6.8.4.tar.xz)
- Fedora 44 package version checked: plasma-workspace-6.8.4-1.fc44
- Affected upstream files:
  - lookandfeel/components/ActionButton.qml
- Layer: QML visual highlight only (keeps size, layout, insets, padding, labels, icons, mnemonics, shortcuts, and click/focus behaviour unchanged; no C++, D-Bus, or session-management backend code is touched)
- Reason (Ro-ASD): on the shut down / restart / log out confirmation screen (`ksmserver-logout-greeter`), `LogoutButton` inherits `ActionButton` from `org.kde.breeze.components`. Upstream draws the hover/focus circle and press ripple with `Kirigami.Theme.textColor` at 0.15 opacity and never reads the system accent. Because `Logout.qml` and `LogoutButton.qml` use `Kirigami.Theme.Complementary`, `Kirigami.Theme.focusColor` and `Kirigami.Theme.hoverColor` already carry the user's accent from `kdeglobals` (`[Colors:Complementary]` `DecorationFocus`/`DecorationHover`). This patch changes `background` to:
  - use an `Item` container of the exact same implicit and explicit size so the focus ring is not faded by the fill circle's opacity;
  - fill the circle with `Kirigami.Theme.hoverColor` (hovered) or `Kirigami.Theme.focusColor` (focused) at 0.30 opacity (software rendering keeps a readable tinted `backgroundColor` fallback at 0.85 when hovered/focused and 0.6 when idle);
  - draw a full-opacity 2 px `Kirigami.Theme.focusColor` border ring when `root.activeFocus` is true;
  - tint the press ripple with `Kirigami.Theme.focusColor` (0.30 opacity, 0.45 on software rendering).
- Override considered: yes. `org.kde.breeze.components` sets `prefer :/qt/qml/org/kde/breeze/components/` in its `qmldir` and compiles its QML into `libcomponents.so`, so editing the `.qml` file on disk has no effect. The other `ActionButton` users (KDE's stock login and lock screens) are replaced by `ro-plasma-login` on Ro-ASD. Patching `LogoutButton.qml` instead would live in `plasma-desktop` rather than `plasma-workspace` and require overriding the whole `org.kde.plasma.desktop` shell package. Building `org.kde.breeze.components` into `%{_libdir}/ro-plasma-breeze-components/qml` and prepending `QML_IMPORT_PATH` with a `plasma-workspace` series guard avoids replacing any Fedora file and falls back cleanly on a series mismatch.
- Upstreamable: no (Ro-ASD visual choice; upstream Breeze intentionally uses neutral `textColor` highlights).
- Verification: `patch -p1 --fuzz=0 --dry-run` succeeds against `plasma-workspace-6.8.4`; offscreen PySide6 QML renders comparing upstream vs patched `ActionButton` under RoDark and RoLight palettes with accent `rgb(146,110,228)` saved to `~/Documents/Ro-Theme-gorseller/kapatma-vurgu/{once,sonra}.png`. Full RPM compilation requires `extra-cmake-modules`, `qt6-qtdeclarative-devel` and `libplasma-devel` (verified in CI/Fedora 44 container).
- Upgrade risk: low; only the `background` block of `lookandfeel/components/ActionButton.qml` is touched. On the next Plasma release check `ActionButton.qml` background layout, `lookandfeel/CMakeLists.txt` source list for `components`, and rebuild `ro-plasma-breeze-components`.
