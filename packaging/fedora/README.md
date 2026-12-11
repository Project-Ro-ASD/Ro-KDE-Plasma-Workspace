# Fedora packaging

`ro-plasma-notifications.spec` builds a new package `ro-plasma-notifications` (x86_64). `%prep` unpacks the Aurorae source archive (version pinned in `.roasd/upstreams.json`
and `aurorae_version` in the spec) and applies `patches/aurorae/*.patch`; only the `aurorae_v2` target is built and the package ships
`/usr/lib64/qt6/plugins/org.kde.kdecoration3/org.ro.notifications.so`. Runtime: `kwin`; Fedora's `aurorae` is recommended for the button tooltip
translations and the theme settings page.

It does not replace any Fedora package. The Ro-Infrastructure pipeline (`config/release.json`, component `ro-plasma-notifications`) takes the tagged release.

Local build (Fedora 44 container): `dnf builddep`, then `rpmbuild -ba` with the patches and the archive in `SOURCES`.

## Rebase onto a new Fedora Plasma

`.github/workflows/upstream-weekly.yml` runs every Monday (and on demand): when Fedora's `aurorae` is newer than the pinned `aurorae_version`
it tries the patches on the new Aurorae archive and opens an issue (once per version) saying whether they apply. The pinned version is never changed
automatically. To rebase: refresh the failing patch (if any), then change `aurorae_version` in the spec and `base_tag`, `tarball` and `tarball_sha256`
in `.roasd/upstreams.json`, add a spec changelog entry, run `tests/check-spec.sh`, build in a Fedora 44 container, check a window title bar, bump
VERSION and release.
