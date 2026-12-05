#!/bin/bash
# Сборка установочного пакета калькулятора.
# 1) PyInstaller собирает main.py в один готовый бинарный файл (--onefile).
#    PyInstaller ничего не устанавливает: он, как компилятор, упаковывает
#    скрипт вместе с Python и tkinter в один исполняемый файл.
# 2) Бинарник кладётся в пакет как /usr/bin/calculator, .py файлов в пакете нет.
# 3) dpkg-deb собирает из папки файл .deb.
set -e

PKG="calculator"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VERSION=$(awk '/^Version:/ {print $2}' "$ROOT/packaging/deb/DEBIAN/control")
ARCH=$(dpkg --print-architecture)
BUILD="$ROOT/build"
PKGDIR="$BUILD/${PKG}_${VERSION}_${ARCH}"

echo ">> 1. Очистка папки build"
rm -rf "$BUILD"
mkdir -p "$BUILD"

echo ">> 2. Установка PyInstaller во временное окружение build/venv"
# pip install в системный Python в новых Ubuntu запрещён, поэтому venv
python3 -m venv "$BUILD/venv"
"$BUILD/venv/bin/python" -c "import tkinter" 2>/dev/null || {
    echo "Ошибка: у python3 нет tkinter. Установите: sudo apt install python3-tk"
    exit 1
}
"$BUILD/venv/bin/pip" install -q -r "$ROOT/requirements-build.txt"

echo ">> 3. Сборка бинарника: pyinstaller --onefile main.py"
"$BUILD/venv/bin/pyinstaller" --noconfirm --clean --onefile --name "$PKG" \
    --distpath "$BUILD/dist" --workpath "$BUILD/work" --specpath "$BUILD" \
    --log-level WARN "$ROOT/main.py"

echo ">> 4. Структура пакета: бинарник в usr/bin/$PKG"
cp -r "$ROOT/packaging/deb" "$PKGDIR"
mkdir -p "$PKGDIR/usr/bin"
cp "$BUILD/dist/$PKG" "$PKGDIR/usr/bin/$PKG"

echo ">> 5. Зависимости: версия glibc, на которой собран бинарник"
GLIBC=$(dpkg-query -W -f='${Version}' libc6 | cut -d- -f1)
sed -i "s/@ARCH@/$ARCH/; s/@GLIBC@/$GLIBC/" "$PKGDIR/DEBIAN/control"
grep -E '^(Architecture|Depends):' "$PKGDIR/DEBIAN/control"

echo ">> 6. Права доступа"
find "$PKGDIR" -type d -exec chmod 755 {} \;
find "$PKGDIR" -type f -exec chmod 644 {} \;
chmod +x "$PKGDIR/usr/bin/$PKG"
chmod 755 "$PKGDIR/DEBIAN/postinst" "$PKGDIR/DEBIAN/prerm"

echo ">> 7. Сборка .deb"
dpkg-deb --build --root-owner-group "$PKGDIR"
echo ">> Готово: build/${PKG}_${VERSION}_${ARCH}.deb"
