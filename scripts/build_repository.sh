#!/bin/sh
set -eu

project_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
site_dir="$project_dir/site"
plugin_id=plugin.audio.radio.x.nz
repository_id=repository.thenib.kodi.radio.nz
plugin_version=$(sed -n '/<addon /s/.*version="\([^"]*\)".*/\1/p' "$project_dir/$plugin_id/addon.xml")
repository_version=$(sed -n '/<addon /s/.*version="\([^"]*\)".*/\1/p' "$project_dir/$repository_id/addon.xml")

mkdir -p "$site_dir/zips/$plugin_id" "$site_dir/zips/$repository_id"
find "$site_dir/zips" -type f -name '*.zip' -delete

cd "$project_dir"
zip -qr "$site_dir/zips/$plugin_id/$plugin_id-$plugin_version.zip" "$plugin_id" \
    -x '*/__pycache__/*' '*.pyc' '*.pyo' '*.DS_Store'
zip -qr "$site_dir/zips/$repository_id/$repository_id-$repository_version.zip" "$repository_id" \
    -x '*/__pycache__/*' '*.pyc' '*.pyo' '*.DS_Store'

cp "$project_dir/$plugin_id/icon.png" "$site_dir/zips/$plugin_id/icon.png"
cp "$project_dir/$plugin_id/icon-radio-x-joe-dirt.png" \
    "$site_dir/zips/$plugin_id/icon-radio-x-joe-dirt.png"
cp "$project_dir/$plugin_id/fanart.jpg" "$site_dir/zips/$plugin_id/fanart.jpg"
cp "$project_dir/$repository_id/icon.png" "$site_dir/zips/$repository_id/icon.png"
cp "$project_dir/$repository_id/fanart.jpg" "$site_dir/zips/$repository_id/fanart.jpg"

{
    printf '%s\n' '<?xml version="1.0" encoding="UTF-8"?>' '<addons>'
    sed '1d' "$project_dir/$plugin_id/addon.xml"
    sed '1d' "$project_dir/$repository_id/addon.xml"
    printf '%s\n' '</addons>'
} > "$site_dir/radio-x-addons.xml"

md5 -q "$site_dir/radio-x-addons.xml" > "$site_dir/radio-x-addons.xml.md5"
cp "$project_dir/stream-overrides.json" "$site_dir/stream-overrides.json"
cp "$project_dir/site-index.html" "$site_dir/index.html"
touch "$site_dir/.nojekyll"

cp "$site_dir/zips/$repository_id/$repository_id-$repository_version.zip" \
    "$site_dir/repository.thenib.kodi.radio.nz.zip"
printf '%s\n' "$site_dir"
