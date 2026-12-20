# Ro breeze components overlay: put Ro's org.kde.breeze.components variant first
# in QML_IMPORT_PATH only for the plasma-workspace series it was built for.
_ro_breeze_components_base="@LIBDIR@/ro-plasma-breeze-components"
_ro_breeze_components_series=$(cat "$_ro_breeze_components_base/plasma-series" 2>/dev/null)
_ro_breeze_components_version=$(rpm -q --qf '%{VERSION}' plasma-workspace 2>/dev/null)
case "$_ro_breeze_components_version" in
    "$_ro_breeze_components_series".*)
        QML_IMPORT_PATH="$_ro_breeze_components_base/qml${QML_IMPORT_PATH:+:$QML_IMPORT_PATH}"
        export QML_IMPORT_PATH
        ;;
esac
unset _ro_breeze_components_base _ro_breeze_components_series _ro_breeze_components_version
