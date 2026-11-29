<!--
╔══════════════════════════════════════════════════════════════════════╗
║                        NEON CLOCK WIDGET                             ║
║              Неоновые часы-виджет на tkinter (без зависимостей)     ║
╠══════════════════════════════════════════════════════════════════════╣
║  Copyright © 2027 Корпорация Нофкинк. Все права защищены.           ║
║  Licensed under the MIT License.                                    ║
╚══════════════════════════════════════════════════════════════════════╝ 
-->

# 🌟 Neon Clock Widget

**Неоновые часы‑виджет на Tkinter — без внешних зависимостей.**  
Красивые неоновые часы на рабочем столе: настраиваемое свечение, прозрачность и цвета — всё в одном файле.

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/Tkinter-built--in-4B8BBE?style=for-the-badge&logo=python&logoColor=white)](https://docs.python.org/3/library/tkinter.html)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/Version-1.0.0-00eaff?style=for-the-badge)](https://github.com/Nofkink-Corporation/neon-clock/releases)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey?style=for-the-badge)]()

---

## ✨ Возможности

- 🕐 **Неоновое свечение** — многослойные тени вокруг цифр.
- 🎨 **Полная настройка цветов** — время, дата, день недели.
- 🪟 **Прозрачность окна** — от 10% до 100%.
- 🖱️ **Перетаскивание** — левой кнопкой мыши за любую часть виджета.
- ⚙️ **Контекстное меню** — правой кнопкой мыши → настройки / центрирование / выход.
- 🔄 **Горячее обновление** — изменения из CLI подхватываются за ~0.3 с.
- 📅 **Дата и день недели** — можно отключить.
- 🚀 **Без зависимостей** — только стандартная библиотека Python.
<details>
  <summary>⏱️ Посмотреть «живые» часы (встроенный виджет)</summary>
  <p>Часы ниже тикают в реальном времени и имитируют неоновый стиль.</p>
  <div style="
    background: #111;
    padding: 24px;
    border-radius: 12px;
    color: #fff;
    font-family: 'Courier New', monospace;
    box-shadow: 0 0 20px rgba(0,234,255,0.3);
    text-align: center;
  ">
    <h2 id="neon-clock-time" style="
      color: #00eaff;
      text-shadow: 0 0 10px #00eaff, 0 0 20px #00eaff;
      font-size: 3rem;
      margin: 0;
    ">00:00:00</h2>
    <p id="neon-clock-date" style="
      color: #aaa;
      margin-top: 8px;
      font-size: 1.1rem;
    "></p>
  </div>
  <script>
    function updateClock() {
      const now = new Date();
      const timeStr = now.toLocaleTimeString('ru-RU', {hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit'});
      const dateStr = now.toLocaleDateString('ru-RU');
      document.getElementById('neon-clock-time').textContent = timeStr;
      document.getElementById('neon-clock-date').textContent = dateStr;
    }
    updateClock();
    setInterval(updateClock, 1000);
  </script>
</details>

---
<div align="center">

[![Сайт Nofkink](https://shields.io)](https://nofkink.tilda.ws/)

</div>

**(C) Корпорация Нофкинк, 2026 г. Все права защищены**
