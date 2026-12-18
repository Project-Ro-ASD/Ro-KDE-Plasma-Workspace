# Ro wallpaper image overlay: put Ro's org.kde.image variant first in XDG_DATA_DIRS
# only for the plasma-workspace series it was built for.
_ro_wallpaper_image_base="/usr/share/ro-plasma-wallpaper-image"
_ro_wallpaper_image_series=$(cat "$_ro_wallpaper_image_base/plasma-series" 2>/dev/null)
_ro_wallpaper_image_version=$(rpm -q --qf '%{VERSION}' plasma-workspace 2>/dev/null)
case "$_ro_wallpaper_image_version" in
    "$_ro_wallpaper_image_series".*)
        XDG_DATA_DIRS="$_ro_wallpaper_image_base/xdg:${XDG_DATA_DIRS:-/usr/local/share:/usr/share}"
        export XDG_DATA_DIRS
        ;;
esac
unset _ro_wallpaper_image_base _ro_wallpaper_image_series _ro_wallpaper_image_version
