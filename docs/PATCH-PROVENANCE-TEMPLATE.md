# Patch provenance template

Copy this file next to the patch with the same base name and a `.md` extension:

    patches/plasma-workspace/0001-notifications-example-change.patch
    patches/plasma-workspace/0001-notifications-example-change.md

`scripts/validate.py` fails if a `.patch` file has no matching `.md` note.

---

## 0001-notifications-example-change

- Upstream repository: https://invent.kde.org/plasma/plasma-workspace.git
- Upstream base tag/commit: vXX.YY.Z (commit SHA)
- Fedora 44 package version checked: plasma-workspace-XX.YY.Z-N.fc44
- Affected upstream files:
  - applets/notifications/...
- Layer: applet identity / QML only (confirm no notification backend, D-Bus or drawing code is touched)
- Reason (Ro-ASD): ...
- Override considered: yes/no, why it was not enough
- Upstreamable: yes/no, link to KDE merge request or bug if any
- Verification: how it was built and tested, screenshots if visual
- Upgrade risk: low/medium/high, what to check on the next Plasma release
