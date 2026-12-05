# Калькулятор — командный проект

Практические работы 2–4 по дисциплине «Технологии непрерывного цикла разработки ПО».

## Команда
- A: Сухарев Илья — интерфейс, сложение, вычитание, умножение, деление
- B: Алиев Элвин — остаток, степень, корень, floor, ceil
- C: Гаврилюк Матвей — sin, cos, работа с памятью

## Запуск
python main.py

## Тесты
```
python -m unittest discover -s tests -v
```

## Установочный пакет .deb

`main.py` собирается PyInstaller в один готовый бинарный файл (`--onefile`).
PyInstaller ничего не устанавливает: как компилятор, он упаковывает скрипт
вместе с интерпретатором Python и tkinter в исполняемый файл.
В пакет кладётся только этот бинарник: `/usr/bin/calculator`. Исходников `.py` в пакете нет,
ярлык запускает программу напрямую (`Exec=/usr/bin/calculator`).

Сборка и проверка (Ubuntu или WSL):
```
sudo apt install python3 python3-venv python3-tk dpkg-dev
bash packaging/build_deb.sh
sudo apt install ./build/calculator_1.1.0_amd64.deb
calculator
sudo apt remove calculator
```

### Зависимости для сборки
Нужны только тому, кто собирает пакет.

| Что | Зачем |
| --- | --- |
| python3 | запускает PyInstaller |
| python3-venv | окружение `build/venv`: в нём `pip install pyinstaller`, систему не трогает |
| python3-tk | модуль tkinter, PyInstaller кладёт его внутрь бинарника |
| dpkg-dev | `dpkg-deb`, собирает файл `.deb` |
| pyinstaller (`requirements-build.txt`) | собирает `main.py` в бинарник |

### Зависимости для работы
Поле `Depends` в `DEBIAN/control`, их сам ставит `apt`. `python3` там больше нет.

| Пакет | Зачем |
| --- | --- |
| libc6 (>= версия glibc сборочной машины) | стандартная библиотека C. PyInstaller её не упаковывает, она всегда берётся из системы |
| libxcb1 | связь окна программы с графическим сервером, тоже берётся из системы |

Поле `Architecture` — `amd64`, а не `all`: бинарник собран под конкретный процессор.
