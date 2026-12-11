# AGENTS.md

This repository holds the patches that turn KDE Plasma's notifications applet (`plasma-workspace`, `applets/notifications`)
into Ro-ASD's own applet `org.ro.notifications` (a derived work: KDE's copyright and licence notices stay). It follows the
model: Ro-KDE-KWin.

## Read first

Before making any implementation change, read README.md, docs/ARCHITECTURE.md, docs/PATCH-PROVENANCE-TEMPLATE.md,
.roasd/component.json and .roasd/upstreams.json.

## Scope

This repository may own only Plasma-side changes that Ro-Theme cannot express as configuration: today the applet identity
(plugin id, metadata, QML module import URI) of `applets/notifications`.

Do not move these responsibilities into this repository:
- colour schemes, Plasma styles, theme files, panel configuration: Ro-Theme
- Qt widget style: Ro-Style
- generic desktop/system defaults: ro-asd-defaults

## Working rules

- Never vendor a full KDE source tree into this repository.
- Prefer theme or Plasma configuration (Ro-Theme) over a source patch; prefer a narrow patch over a fork.
- Do not change the notification backend, D-Bus interfaces, accessibility or input behaviour.
- One patch should have one reason; every patch needs a provenance note (docs/PATCH-PROVENANCE-TEMPLATE.md).
- Do not commit build directories, `.so` files, RPMs, `.orig`/`.rej` files.
- Production packaging is a new package `ro-plasma-notifications` (plugin `org.ro.notifications.so`) built from the
  `plasma-workspace` source archive plus these patches; it does not replace any Fedora package. No signing keys here.
- Never remove or rewrite KDE copyright/licence headers; describe the work as KDE-derived.

## Git workflow

Do not work directly on main. Use feature/, patch/ or docs/ branches, open a pull request, keep commits scoped and use
conventional prefixes.

## Validation

    python3 scripts/validate.py
    bash tests/check-patches.sh
    bash tests/check-spec.sh
