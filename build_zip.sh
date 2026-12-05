#!/bin/sh
# Builds dist/<plugin>.zip for uploading a skill by hand in the Claude app
# (Customize > Skills), and dist/<plugin>-plugin.zip (the whole plugin
# folder) for plugins that also ship a portable plugin.json for ChatGPT.
# Usage: ./build_zip.sh humanizer-et
# The skill zip holds one folder named after the skill, with its reference
# files and licence files.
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
if [ -f "$SRC/plugin.json" ]; then
  (cd plugins && zip -qr "../dist/$NAME-plugin.zip" "$NAME" -x '*/.DS_Store')
  echo "dist/$NAME-plugin.zip"
fi
