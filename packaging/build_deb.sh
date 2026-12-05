#!/bin/bash
# Сборка установочного пакета .deb
set -e

PKG="calculator"
VERSION="1.0.0"

# корень проекта = папка на уровень выше этого скрипта
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BUILD="$ROOT/build/${PKG}_${VERSION}_all"

echo ">> Очистка старой сборки"
rm -rf "$ROOT/build"
mkdir -p "$BUILD"

echo ">> Копирование файлов пакета"
cp -r "$ROOT/packaging/deb/." "$BUILD/"
mkdir -p "$BUILD/usr/lib/$PKG"
cp -r "$ROOT/calculator" "$ROOT/main.py" "$BUILD/usr/lib/$PKG/"
find "$BUILD" -name "__pycache__" -type d -prune -exec rm -rf {} +

echo ">> Права доступа"
find "$BUILD" -type d -exec chmod 755 {} +
find "$BUILD" -type f -exec chmod 644 {} +
chmod 755 "$BUILD/usr/bin/$PKG"
for f in postinst prerm; do
    [ -f "$BUILD/DEBIAN/$f" ] && chmod 755 "$BUILD/DEBIAN/$f"
done

echo ">> Сборка"
dpkg-deb --build --root-owner-group "$BUILD"
echo ">> Готово: build/${PKG}_${VERSION}_all.deb"
