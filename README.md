<!--
╔══════════════════════════════════════════════════════════════════════╗
║                        NEON CLOCK WIDGET                            ║
║              Неоновые часы-виджет на tkinter (без зависимостей)     ║
╠══════════════════════════════════════════════════════════════════════╣
║  Copyright © 2027 Корпорация Нофкинк. Все права защищены.           ║
║  Licensed under the MIT License.                                    ║
╚══════════════════════════════════════════════════════════════════════╝
-->

<div align="center">

# 🌟 Neon Clock Widget

### Неоновые часы-виджет на tkinter — без внешних зависимостей

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/Tkinter-built--in-4B8BBE?style=for-the-badge&logo=python&logoColor=white)](https://docs.python.org/3/library/tkinter.html)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/Version-1.0.0-00eaff?style=for-the-badge)](https://github.com/Nofkink-Corporation/neon-clock/releases)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey?style=for-the-badge)]()

**Красивые неоновые часы на рабочем столе. Настраиваемое свечение, прозрачность и цвета — всё в одном файле.**

[Возможности](#-возможности) · [Установка](#-установка) · [Использование](#-использование) · [CLI](#️-cli-параметры) · [Лицензия](#-лицензия)

</div>

---

## ✨ Возможности

<table>
<tr>
<td width="50%">

- 🕐 **Неоновое свечение** — многослойные тени вокруг цифр
- 🎨 **Полная настройка цветов** — время, дата, день недели
- 🪟 **Прозрачность окна** — от 10% до 100%
- 🖱️ **Перетаскивание** — ЛКМ за любую часть виджета

</td>
<td width="50%">

- ⚙️ **Контекстное меню** — ПКМ → настройки / центрирование / выход
- 🔄 **Горячее обновление** — изменения из CLI подхватываются за ~0.3 с
- 📅 **Дата и день недели** — можно отключить
- 🚀 **Без зависимостей** — только стандартная библиотека Python

</td>
</tr>
</table>

---

## 📦 Установка

```bash
# 1. Клонируйте репозиторий
git clone https://github.com/Nofkink-Corporation/neon-clock.git
cd neon-clock

# 2. Запустите (Python 3.8+ и tkinter должны быть установлены)
python neon_clock.py
💡 Никаких pip install не требуется — используется только стандартная библиотека Python.

🚀 Использование
Запуск GUI
bash
python neon_clock.py
Быстрые настройки через CLI
bash
# Прозрачность 50%
python neon_clock.py --opacity 50

# Свой цвет и свечение
python neon_clock.py --color "#ff003c" --glow 10

# Показать текущие настройки
python neon_clock.py --show

# Сброс к дефолтам
python neon_clock.py --reset
⚡ Если виджет уже запущен — изменения применятся автоматически в течение ~0.3 секунды.

🎛️ CLI-параметры
Параметр	Описание	Пример
--alpha	Прозрачность 0.1..1.0	--alpha 0.5
--opacity	Прозрачность 10..100 (%)	--opacity 50
--color	Цвет времени #RRGGBB	--color "#00eaff"
--date-color	Цвет даты	--date-color "#ff00d4"
--weekday-color	Цвет дня недели	--weekday-color "#a0ff00"
--size	Размер шрифта	--size 120
--font	Семейство шрифта	--font "Consolas"
--format	Формат strftime	--format "%H:%M"
--glow	Слоёв свечения 0..12	--glow 8
--spread	Разброс свечения 0..30	--spread 12
--seconds	Секунды on/off	--seconds off
--date	Дата on/off	--date off
--weekday	День недели on/off	--weekday off
--top	Поверх всех окон on/off	--top off
--show	Показать текущие настройки	--show
--reset	Сбросить к дефолтам	--reset
--version	Версия и копирайт	--version
🖱️ Управление мышью
Действие	Результат
ЛКМ + перетаскивание	Перемещение виджета
ПКМ	Контекстное меню
ПКМ → Настройки…	Окно настроек
ПКМ → Центрировать	Центрирование на экране
ПКМ → Выход	Закрыть виджет
🖼️ Скриншот
<div align="center">
text
   ╔══════════════════════════════════╗
   ║                                  ║
   ║        21:47:05                  ║
   ║        28.11.2026                ║
   ║        Суббота                   ║
   ║                                  ║
   ╚══════════════════════════════════╝
Неоновое свечение, настраиваемые цвета, плавная работа.

</div>
📁 Конфигурация
Настройки хранятся в файле:

ОС	Путь
Windows	%USERPROFILE%\.neon_clock.json
Linux	~/.neon_clock.json
macOS	~/.neon_clock.json
Файл создаётся автоматически при первом сохранении. Запущенный виджет следит за изменениями и применяет их без перезапуска.

🛠️ Структура проекта
text
neon-clock/
├── neon_clock.py     # Основной файл (GUI + CLI)
├── README.md         # Этот файл
├── LICENSE           # MIT License
└── .gitignore        # Игнорирование .neon_clock.json и __pycache__
🧩 Требования
Python 3.8 или выше

tkinter (входит в стандартную поставку Python)

Любая ОС: Windows, Linux, macOS

🤝 Вклад в проект
Форкните репозиторий

Создайте ветку (git checkout -b feature/amazing-feature)

Закоммитьте изменения (git commit -m 'Add amazing feature')

Запушьте (git push origin feature/amazing-feature)

Откройте Pull Request

📜 Лицензия
text
MIT License

Copyright © 2027 Корпорация Нофкинк

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
📄 Файл .gitignore (рекомендуется)
gitignore
# Конфигурация виджета (у каждого пользователя своя)
.neon_clock.json

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
dist/
*.egg-info/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Логи
*.log
<div align="center">
© 2027 Корпорация Нофкинк
Все права защищены.

Сделано с ❤️ и неоном

⬆ Наверх

</div> ```
