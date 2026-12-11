# Architecture

## Purpose

Ro-KDE-Plasma-Workspace keeps the Ro-ASD window manager differences that KWin and Aurorae cannot express through configuration. Today that is one
behaviour: the caption of the Ro decoration themes is centred on the whole title bar (Ro-Theme-Docs WD-25).

## Where each title bar property lives

| Property | Owner | How |
|---|---|---|
| Title bar colours, button SVGs, corner radius, title height and alignment (`TitleAlignment=Center`) | Ro-Theme | Aurorae themes RoDark / RoLight in `/usr/share/ro-aurorae/themes` |
| Decoration plugin, buttons layout (`ButtonsOnRight=IAX`) | Ro-Theme | `/etc/xdg/kwinrc` `[org.kde.kdecoration2]` |
| Caption centred on the whole title bar | **this repository** | patch 0001 |
| Separate plugin `org.ro.notifications`, theme directory `ro-aurorae/themes` | **this repository** | patch 0002 |

## Why a patch

Checked against Aurorae 6.8.4: `Decoration::updateCaption` (v2/decoration.cpp) makes the caption area the space between the left and the right
button groups, and `Decoration::paint` aligns the text inside it. With buttons on the right only, a centred caption is therefore centred left of the
window centre (about 42 px for three buttons). No theme or `kwinrc` key changes the area.

## Downstream model

As in Ro-Style: (A) a name-preserving rebuild of Fedora `aurorae` would race Fedora updates and need a Ro-Repo override; (B) a separate plugin built
from the same source next to Fedora's. B was chosen (patch 0002). The Ro themes move to their own directory so that the window decoration settings
list them once (only under this plugin). If `ro-plasma-notifications` is missing while Ro-Theme points `kwinrc` at it, KWin falls back to its default
decoration; Ro-Theme therefore requires this package.

## Out of scope

KWin itself (effects, compositing, window rules), the KDE settings pages, the Aurorae v1 (QML) engine.
