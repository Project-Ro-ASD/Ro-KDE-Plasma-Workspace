# AGENTS.md

This repository holds the patches that turn KDE Aurorae's v2 window decoration engine into Ro-ASD's decoration plugin `org.ro.notifications` (a derived work: Aurorae's copyright and licence notices stay).

## Read first

Before making any implementation change, read README.md, docs/ARCHITECTURE.md, docs/PATCH-PROVENANCE-TEMPLATE.md, .roasd/component.json and .roasd/upstreams.json.

## Scope

This repository may own only KWin-side changes that Ro-Theme cannot express as configuration: today the Aurorae v2 decoration drawing (`v2/`).

Do not move these responsibilities into this repository:
- colour schemes, Aurorae themes (SVGs, `*rc`), `kwinrc` defaults: Ro-Theme
- Qt widget style: Ro-Style
- generic desktop/system defaults: ro-asd-defaults

## Working rules

- Never vendor a full KDE source tree into this repository.
- Prefer theme or `kwinrc` configuration (Ro-Theme) over a source patch; prefer a narrow patch over a fork.
- Do not change KWin or Aurorae setting semantics, accessibility or input behaviour.
- One patch should have one reason; every patch needs a provenance note (docs/PATCH-PROVENANCE-TEMPLATE.md).
- Do not commit build directories, `.so` files, RPMs, `.orig`/`.rej` files.
- Production packaging is a new package `ro-plasma-notifications` (plugin `org.ro.notifications.so`) built from the Aurorae source archive plus these patches; it does not replace any Fedora package. No signing keys here.
- Never remove or rewrite Aurorae copyright/licence headers; describe the work as Aurorae-derived.

## Git workflow

Do not work directly on main. Use feature/, patch/ or docs/ branches, open a pull request, keep commits scoped and use conventional prefixes.

## Validation

    python3 scripts/validate.py
    bash tests/check-patches.sh
    bash tests/check-spec.sh
