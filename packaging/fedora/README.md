# Fedora packaging

`ro-plasma-notifications.spec` builds a new package `ro-plasma-notifications` (x86_64). `%prep` unpacks the
`plasma-workspace` source archive (version pinned in `.roasd/upstreams.json` and `plasma_workspace_version` in the spec),
applies `patches/plasma-workspace/*.patch` and copies `standalone-CMakeLists.txt` over the archive's top-level
`CMakeLists.txt`, so only `applets/notifications` is built. The package ships
`/usr/lib64/qt6/plugins/plasma/applets/org.ro.notifications.so` plus the upstream licence files. Runtime:
`plasma-workspace` of the same major.minor series (6.8), so `libnotificationmanager`, `libplasma` and Qt match.

It does not replace any Fedora package. The Ro-Infrastructure pipeline (`config/release.json`, component
`ro-plasma-notifications`) takes the tagged release.

Local build (Fedora 44 container): `dnf builddep`, then `rpmbuild -ba` with the patches, `standalone-CMakeLists.txt` and
the archive in `SOURCES`.

## Rebase onto a new Fedora Plasma

`.github/workflows/upstream-weekly.yml` runs every Monday (and on demand): when Fedora's `plasma-workspace` is newer than
the pinned `plasma_workspace_version` it tries the patches on the new `plasma-workspace` archive and opens an issue (once
per version) saying whether they apply. The pinned version is never changed automatically. To rebase: refresh the failing
patch (if any), then change `plasma_workspace_version` (and the `Requires: plasma-workspace` series) in the spec and
`base_tag`, `tarball` and `tarball_sha256` in `.roasd/upstreams.json`, add a spec changelog entry, run
`tests/check-spec.sh`, build in a Fedora 44 container, check the applet in a panel, bump VERSION and release.
