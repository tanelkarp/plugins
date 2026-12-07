#!/bin/sh
# Builds the upload file for a plugin: dist/<name>.zip
#   Plugins that work in both Claude and ChatGPT (they have a portable
#   plugins/<name>/plugin.json): the whole plugin folder. Both the Claude
#   app (Customize > Skills) and ChatGPT (plugin upload) accept it.
#   Claude-only plugins: just the skill folder with its licence files.
# Usage: ./build_zip.sh kava
# If tools/<plugin>/ exists, its Python scripts go into the zip's scripts/
# folder (the directory listing itself carries no scripts).
set -e
cd "$(dirname "$0")"
NAME="${1:?Usage: ./build_zip.sh <plugin-name>}"
SRC="plugins/$NAME"
SKILL="$SRC/skills/$NAME"
TOOLS="tools/$NAME"
[ -f "$SKILL/SKILL.md" ] || { echo "No skill at $SKILL" >&2; exit 1; }
rm -rf "dist/$NAME" "dist/$NAME.zip"
mkdir -p dist
if [ -f "$SRC/plugin.json" ]; then
  (cd plugins && zip -qr "../dist/$NAME.zip" "$NAME" -x '*/.DS_Store')
  echo "dist/$NAME.zip"
  exit 0
fi
mkdir -p "dist/$NAME"
cp -R "$SKILL"/. "dist/$NAME/"
for f in LICENSE NOTICE.md PRIVACY.md; do
  [ -f "$SRC/$f" ] && cp "$SRC/$f" "dist/$NAME/"
done
if [ -d "$TOOLS" ]; then
  mkdir -p "dist/$NAME/scripts"
  cp "$TOOLS"/*.py "dist/$NAME/scripts/"
  [ -f "$TOOLS/LICENSE" ] && cp "$TOOLS/LICENSE" "dist/$NAME/LICENSE-CODE"
fi
(cd dist && zip -qr "$NAME.zip" "$NAME" && rm -rf "$NAME")
echo "dist/$NAME.zip"
