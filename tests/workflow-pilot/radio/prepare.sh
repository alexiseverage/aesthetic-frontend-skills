#!/bin/sh
set -eu
here=$(dirname "$0")
mkdir "$2"
mkdir "$2/.agents"
cp -R "$1/skills" "$2/.agents/"
cp "$here"/*.txt "$2/"
for version in first second; do
  mkdir "$2/$version"
  cp "$here"/../fixture/* "$2/$version/"
  cat "$here/$version.css" >> "$2/$version/theme.css"
done
