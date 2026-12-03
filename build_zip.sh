#!/bin/sh
# Builds dist/<plugin>.zip for uploading a skill by hand in the Claude app
# (Customize > Skills). Usage: ./build_zip.sh humanizer-et
# The zip holds one folder named after the skill, with its licence files.
set -e
cd "$(dirname "$0")"
NAME="${1:?Usage: ./build_zip.sh <plugin-name>}"
SRC="plugins/$NAME"
SKILL="$SRC/skills/$NAME"
[ -f "$SKILL/SKILL.md" ] || { echo "No skill at $SKILL" >&2; exit 1; }
rm -rf "dist/$NAME" "dist/$NAME.zip"
mkdir -p "dist/$NAME"
cp "$SKILL/SKILL.md" "dist/$NAME/"
[ -d "$SKILL/scripts" ] && cp -R "$SKILL/scripts" "dist/$NAME/"
for f in LICENSE LICENSE-CODE NOTICE.md PRIVACY.md; do
  [ -f "$SRC/$f" ] && cp "$SRC/$f" "dist/$NAME/"
done
find "dist/$NAME" -name '__pycache__' -prune -exec rm -rf {} + -o -name '.DS_Store' -exec rm -f {} +
(cd dist && zip -qr "$NAME.zip" "$NAME" && rm -rf "$NAME")
echo "dist/$NAME.zip"
