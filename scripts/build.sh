#!/bin/sh
set -eu

project_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
plugin_id=plugin.audio.radio.x.nz
version=$(sed -n '/<addon /s/.*version="\([^"]*\)".*/\1/p' "$project_dir/$plugin_id/addon.xml")
output_dir="$project_dir/dist"
output_file="$output_dir/$plugin_id-$version.zip"

mkdir -p "$output_dir"
rm -f "$output_file"
cd "$project_dir"
zip -qr "$output_file" "$plugin_id" \
    -x '*/__pycache__/*' '*.pyc' '*.pyo' '*.DS_Store'
printf '%s\n' "$output_file"
