"""
Неоновые часы-виджет на tkinter (без внешних зависимостей).

Запуск GUI:            python neon_clock.py
Прозрачность:          python neon_clock.py --opacity 50
                       python neon_clock.py --alpha 0.5
Другие настройки:      python neon_clock.py --color "#ff003c" --glow 10
Показать настройки:    python neon_clock.py --show
Сброс:                 python neon_clock.py --reset
"""

import sys
import os
import json
import math
import argparse
import tkinter as tk
from tkinter import ttk, colorchooser, font as tkfont
from datetime import datetime

CONFIG_FILE = os.path.join(os.path.expanduser("~"), ".neon_clock.json")

DEFAULTS = {
    "font_family": "Segoe UI",
    "font_size": 90,
    "time_color": "#00eaff",
    "date_color": "#ff00d4",
    "weekday_color": "#a0ff00",
    "glow_layers": 6,
    "glow_spread": 8,
    "bg_alpha": 0.97,        # прозрачность окна (0.1 .. 1.0)
    "time_format": "%H:%M:%S",
    "show_date": True,
    "show_weekday": True,
    "show_seconds": True,
    "always_on_top": True,
}


# ============================================================
#  Конфиг
# ============================================================
def load_config():
    cfg = DEFAULTS.copy()
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            cfg.update(json.load(f))
    except Exception:
        pass
    return cfg


def save_config(cfg):
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(cfg, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("Не удалось сохранить:", e)


def blend(color_hex, alpha):
    """Смешать hex-цвет с чёрным на alpha (0..1)."""
    c = color_hex.lstrip("#")
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    return f"#{int(r * alpha):02x}{int(g * alpha):02x}{int(b * alpha):02x}"


# ============================================================
#  GUI
# ============================================================
class NeonClock:
    def __init__(self, root):
        self.root = root
        self.cfg = load_config()
        self._last_mtime = self._mtime()
        self._drag = None
        self._placed = False

        root.overrideredirect(True)
        root.configure(bg="black")
        root.attributes("-topmost", bool(self.cfg["always_on_top"]))
        root.attributes("-alpha", float(self.cfg["bg_alpha"]))

        self.frame = tk.Frame(root, bg="black")
        self.frame.pack(padx=20, pady=20)

        self.time_glow, self.date_glow, self.week_glow = [], [], []
        self.textbox = None
        self.time_main = self.date_main = self.week_main = None

        self._build()
        self._center()

        self._tick()
        self._watch_config()

    # ---------- Слежение за файлом ----------
    def _mtime(self):
        try:
            return os.path.getmtime(CONFIG_FILE)
        except Exception:
            return 0

    def _watch_config(self):
        m = self._mtime()
        if m != self._last_mtime:
            self._last_mtime = m
            new_cfg = load_config()
            if new_cfg != self.cfg:
                self.cfg = new_cfg
                self._rebuild()
        self.root.after(300, self._watch_config)

    # ---------- Построение ----------
    def _build(self):
        # Контейнер для наложения слоёв
        self.textbox = tk.Frame(self.frame, bg="black")
        self.textbox.pack()

        n = int(self.cfg["glow_layers"])
        for _ in range(n):
            self.time_glow.append(tk.Label(self.textbox, bg="black"))
            self.date_glow.append(tk.Label(self.textbox, bg="black"))
            self.week_glow.append(tk.Label(self.textbox, bg="black"))

        self.time_main = tk.Label(self.textbox, bg="black")
        self.date_main = tk.Label(self.textbox, bg="black")
        self.week_main = tk.Label(self.textbox, bg="black")

        self._apply()
        self._bind_events()

    def _apply(self):
        c = self.cfg
        fam, size = c["font_family"], int(c["font_size"])

        f_time = tkfont.Font(family=fam, size=size, weight="bold")
        f_date = tkfont.Font(family=fam, size=max(12, size // 4))
        f_week = tkfont.Font(family=fam, size=max(10, size // 5))

        n = len(self.time_glow)
        for i in range(n):
            depth = (n - i)
            a = max(0.08, 0.6 / depth)
            self.time_glow[i].configure(fg=blend(c["time_color"], a), font=f_time)
            self.date_glow[i].configure(fg=blend(c["date_color"], a), font=f_date)
            self.week_glow[i].configure(fg=blend(c["weekday_color"], a), font=f_week)

        self.time_main.configure(fg=c["time_color"], font=f_time)
        self.date_main.configure(fg=c["date_color"], font=f_date)
        self.week_main.configure(fg=c["weekday_color"], font=f_week)

        self.root.attributes("-alpha", float(c["bg_alpha"]))
        self.root.attributes("-topmost", bool(c["always_on_top"]))

    # ---------- Размещение (place с явными координатами) ----------
    def _layout(self):
        self.root.update_idletasks()

        c = self.cfg
        spread = int(c["glow_spread"])
        self.textbox.update_idletasks()

        # Определяем размеры блоков через reqwidth/reqheight главных меток
        tw = self.time_main.winfo_reqwidth()
        th = self.time_main.winfo_reqheight()

        dw = self.date_main.winfo_reqwidth() if c["show_date"] else 0
        dh = self.date_main.winfo_reqheight() if c["show_date"] else 0

        ww = self.week_main.winfo_reqwidth() if c["show_weekday"] else 0
        wh = self.week_main.winfo_reqheight() if c["show_weekday"] else 0

        box_w = max(tw, dw, ww) + spread * 2 + 20
        box_h = th + dh + wh + spread * 2 + 10
        self.textbox.configure(width=box_w, height=box_h)
        self.textbox.pack_propagate(False)

        cx = box_w // 2

        # Y-координаты
        y_time = spread + 2
        y_date = y_time + th
        y_week = y_date + dh

        # Время
        for i, lbl in enumerate(self.time_glow):
            angle = (i / max(1, len(self.time_glow))) * 2 * math.pi
            dx = int(math.cos(angle) * spread)
            dy = int(math.sin(angle) * spread)
            lbl.place(x=cx, y=y_time, anchor="n")
            lbl.place_configure(x=cx + dx, y=y_time + dy)
        self.time_main.place(x=cx, y=y_time, anchor="n")

        # Дата
        if c["show_date"]:
            for i, lbl in enumerate(self.date_glow):
                angle = (i / max(1, len(self.date_glow))) * 2 * math.pi
                dx = int(math.cos(angle) * spread)
                dy = int(math.sin(angle) * spread)
                lbl.place(x=cx + dx, y=y_date + dy, anchor="n")
            self.date_main.place(x=cx, y=y_date, anchor="n")
        else:
            for lbl in self.date_glow:
                lbl.place_forget()
            self.date_main.place_forget()

        # День недели
        if c["show_weekday"]:
            for i, lbl in enumerate(self.week_glow):
                angle = (i / max(1, len(self.week_glow))) * 2 * math.pi
                dx = int(math.cos(angle) * spread)
                dy = int(math.sin(angle) * spread)
                lbl.place(x=cx + dx, y=y_week + dy, anchor="n")
            self.week_main.place(x=cx, y=y_week, anchor="n")
        else:
            for lbl in self.week_glow:
                lbl.place_forget()
            self.week_main.place_forget()

        # Поднять чёткий текст
        self.time_main.lift()
        if c["show_date"]:
            self.date_main.lift()
        if c["show_weekday"]:
            self.week_main.lift()

    # ---------- Тик ----------
    def _tick(self):
        now = datetime.now()
        fmt = self.cfg["time_format"]
        if not self.cfg["show_seconds"] and "%S" in fmt:
            fmt = "%H:%M"

        t = now.strftime(fmt)
        d = now.strftime("%d.%m.%Y")
        wd = ["Понедельник", "Вторник", "Среда", "Четверг",
              "Пятница", "Суббота", "Воскресенье"][now.weekday()]

        for l in self.time_glow: l.configure(text=t)
        for l in self.date_glow: l.configure(text=d)
        for l in self.week_glow: l.configure(text=wd)
        self.time_main.configure(text=t)
        self.date_main.configure(text=d)
        self.week_main.configure(text=wd)

        if not self._placed:
            self._layout()
            self._center()
            self._placed = True

        self.root.after(500, self._tick)

    # ---------- Центрирование ----------
    def _center(self):
        self.root.update_idletasks()
        w = self.root.winfo_width()
        h = self.root.winfo_height()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.root.geometry(f"+{(sw - w) // 2}+{(sh - h) // 2}")

    # ---------- События ----------
    def _bind_events(self):
        widgets = (self.time_glow + self.date_glow + self.week_glow +
                   [self.time_main, self.date_main, self.week_main,
                    self.frame, self.textbox])
        for w in widgets:
            w.bind("<Button-1>", self._start_move)
            w.bind("<B1-Motion>", self._do_move)
            w.bind("<Button-3>", self._show_menu)

    def _start_move(self, e):
        self._drag = (e.x_root - self.root.winfo_x(),
                      e.y_root - self.root.winfo_y())

    def _do_move(self, e):
        if self._drag:
            x = e.x_root - self._drag[0]
            y = e.y_root - self._drag[1]
            self.root.geometry(f"+{x}+{y}")

    def _show_menu(self, e):
        menu = tk.Menu(self.root, tearoff=0)
        menu.add_command(label="⚙  Настройки…", command=self.open_settings)
        menu.add_command(label="⦿  Центрировать", command=self._center)
        menu.add_separator()
        menu.add_command(label="✕  Выход", command=self.root.destroy)
        menu.tk_popup(e.x_root, e.y_root)

    # ---------- Перестройка ----------
    def _rebuild(self):
        for l in self.time_glow + self.date_glow + self.week_glow + \
                 [self.time_main, self.date_main, self.week_main]:
            try:
                l.destroy()
            except Exception:
                pass
        self.time_glow.clear(); self.date_glow.clear(); self.week_glow.clear()
        try:
            self.textbox.destroy()
        except Exception:
            pass
        self._placed = False
        self._build()
        self._tick()

    # ---------- Настройки ----------
    def open_settings(self):
        win = tk.Toplevel(self.root)
        win.title("Настройки часов")
        win.configure(bg="#1e1e1e")
        win.attributes("-topmost", True)

        pad = {"padx": 8, "pady": 4}
        row = [0]

        def label(text):
            tk.Label(win, text=text, fg="white", bg="#1e1e1e",
                     anchor="w").grid(row=row[0], column=0, sticky="w", **pad)

        def nxt():
            row[0] += 1

        label("Шрифт:")
        font_var = tk.StringVar(value=self.cfg["font_family"])
        ttk.Combobox(win, textvariable=font_var,
                     values=sorted(set(tkfont.families())),
                     width=26).grid(row=row[0], column=1, **pad); nxt()

        label("Размер:")
        size_var = tk.IntVar(value=int(self.cfg["font_size"]))
        tk.Spinbox(win, from_=24, to=200, textvariable=size_var,
                   width=10).grid(row=row[0], column=1, sticky="w", **pad); nxt()

        label("Формат:")
        fmt_var = tk.StringVar(value=self.cfg["time_format"])
        ttk.Combobox(win, textvariable=fmt_var,
                     values=["%H:%M:%S", "%H:%M", "%I:%M %p"],
                     width=26).grid(row=row[0], column=1, **pad); nxt()

        def color_picker(initial):
            ch = {"c": initial}
            def pick():
                c = colorchooser.askcolor(color=ch["c"], parent=win)[1]
                if c:
                    ch["c"] = c
                    btn.configure(bg=c)
            btn = tk.Button(win, bg=initial, width=6, command=pick)
            return btn, ch

        label("Цвет времени:")
        b1, col1 = color_picker(self.cfg["time_color"])
        b1.grid(row=row[0], column=1, sticky="w", **pad); nxt()

        label("Цвет даты:")
        b2, col2 = color_picker(self.cfg["date_color"])
        b2.grid(row=row[0], column=1, sticky="w", **pad); nxt()

        label("Цвет дня недели:")
        b3, col3 = color_picker(self.cfg["weekday_color"])
        b3.grid(row=row[0], column=1, sticky="w", **pad); nxt()

        label("Слоёв свечения:")
        layers_var = tk.IntVar(value=int(self.cfg["glow_layers"]))
        tk.Scale(win, from_=0, to=12, orient="horizontal", variable=layers_var,
                 bg="#1e1e1e", fg="white", highlightthickness=0,
                 length=170).grid(row=row[0], column=1, **pad); nxt()

        label("Разброс:")
        spread_var = tk.IntVar(value=int(self.cfg["glow_spread"]))
        tk.Scale(win, from_=0, to=30, orient="horizontal", variable=spread_var,
                 bg="#1e1e1e", fg="white", highlightthickness=0,
                 length=170).grid(row=row[0], column=1, **pad); nxt()

        label("Прозрачность (%):")
        alpha_var = tk.IntVar(value=int(round(float(self.cfg["bg_alpha"]) * 100)))
        tk.Scale(win, from_=10, to=100, orient="horizontal", variable=alpha_var,
                 bg="#1e1e1e", fg="white", highlightthickness=0,
                 length=170).grid(row=row[0], column=1, **pad); nxt()

        show_date_var = tk.BooleanVar(value=bool(self.cfg["show_date"]))
        tk.Checkbutton(win, text="Дата", variable=show_date_var,
                       fg="white", bg="#1e1e1e", selectcolor="#1e1e1e").grid(
            row=row[0], column=0, sticky="w", **pad); nxt()

        show_week_var = tk.BooleanVar(value=bool(self.cfg["show_weekday"]))
        tk.Checkbutton(win, text="День недели", variable=show_week_var,
                       fg="white", bg="#1e1e1e", selectcolor="#1e1e1e").grid(
            row=row[0], column=0, sticky="w", **pad); nxt()

        show_sec_var = tk.BooleanVar(value=bool(self.cfg["show_seconds"]))
        tk.Checkbutton(win, text="Секунды", variable=show_sec_var,
                       fg="white", bg="#1e1e1e", selectcolor="#1e1e1e").grid(
            row=row[0], column=0, sticky="w", **pad); nxt()

        top_var = tk.BooleanVar(value=bool(self.cfg["always_on_top"]))
        tk.Checkbutton(win, text="Поверх всех окон", variable=top_var,
                       fg="white", bg="#1e1e1e", selectcolor="#1e1e1e").grid(
            row=row[0], column=0, sticky="w", **pad); nxt()

        def apply():
            self.cfg.update({
                "font_family": font_var.get(),
                "font_size": int(size_var.get()),
                "time_format": fmt_var.get(),
                "time_color": col1["c"],
                "date_color": col2["c"],
                "weekday_color": col3["c"],
                "glow_layers": int(layers_var.get()),
                "glow_spread": int(spread_var.get()),
                "bg_alpha": alpha_var.get() / 100.0,
                "show_date": show_date_var.get(),
                "show_weekday": show_week_var.get(),
                "show_seconds": show_sec_var.get(),
                "always_on_top": top_var.get(),
            })
            save_config(self.cfg)
            self._last_mtime = self._mtime()
            self._rebuild()
            win.destroy()

        def reset():
            self.cfg = DEFAULTS.copy()
            save_config(self.cfg)
            self._last_mtime = self._mtime()
            self._rebuild()
            win.destroy()
            self.open_settings()

        btns = tk.Frame(win, bg="#1e1e1e")
        btns.grid(row=row[0], column=0, columnspan=2, pady=10)
        tk.Button(btns, text="Применить", command=apply, width=12).pack(side="left", padx=4)
        tk.Button(btns, text="Сброс", command=reset, width=10).pack(side="left", padx=4)
        tk.Button(btns, text="Отмена", command=win.destroy, width=10).pack(side="left", padx=4)


def run_gui():
    root = tk.Tk()
    NeonClock(root)
    root.mainloop()


# ============================================================
#  CLI
# ============================================================
def cli():
    p = argparse.ArgumentParser(
        prog="neon_clock",
        description="Часы-виджет. Без аргументов — запуск. С аргументами — правка настроек."
    )
    p.add_argument("--alpha", type=float, help="Прозрачность окна 0.1..1.0")
    p.add_argument("--opacity", type=float, help="Прозрачность в %% 10..100")
    p.add_argument("--color", help="Цвет времени (#RRGGBB)")
    p.add_argument("--date-color", help="Цвет даты")
    p.add_argument("--weekday-color", help="Цвет дня недели")
    p.add_argument("--size", type=int, help="Размер шрифта")
    p.add_argument("--font", help="Семейство шрифта")
    p.add_argument("--format", help="Формат strftime")
    p.add_argument("--glow", type=int, help="Слоёв свечения 0..12")
    p.add_argument("--spread", type=int, help="Разброс свечения 0..30")
    p.add_argument("--seconds", choices=["on", "off"])
    p.add_argument("--date", choices=["on", "off"])
    p.add_argument("--weekday", choices=["on", "off"])
    p.add_argument("--top", choices=["on", "off"])
    p.add_argument("--show", action="store_true", help="Показать текущие настройки")
    p.add_argument("--reset", action="store_true", help="Сбросить к дефолтам")

    args = p.parse_args()

    # Нет аргументов → запускаем GUI
    if len(sys.argv) == 1:
        run_gui()
        return

    cfg = load_config()

    if args.reset:
        save_config(DEFAULTS.copy())
        print("✔ Настройки сброшены")
        return

    changed = []

    if args.alpha is not None:
        cfg["bg_alpha"] = max(0.1, min(1.0, args.alpha))
        changed.append(f"alpha={cfg['bg_alpha']:.2f}")
    if args.opacity is not None:
        v = max(10, min(100, args.opacity))
        cfg["bg_alpha"] = v / 100.0
        changed.append(f"alpha={cfg['bg_alpha']:.2f} ({v:.0f}%)")
    if args.color:
        cfg["time_color"] = args.color; changed.append(f"time_color={args.color}")
    if args.date_color:
        cfg["date_color"] = args.date_color; changed.append(f"date_color={args.date_color}")
    if args.weekday_color:
        cfg["weekday_color"] = args.weekday_color; changed.append(f"weekday_color={args.weekday_color}")
    if args.size:
        cfg["font_size"] = args.size; changed.append(f"size={args.size}")
    if args.font:
        cfg["font_family"] = args.font; changed.append(f"font={args.font}")
    if args.format:
        cfg["time_format"] = args.format; changed.append(f"format={args.format}")
    if args.glow is not None:
        cfg["glow_layers"] = max(0, min(12, args.glow))
        changed.append(f"glow={cfg['glow_layers']}")
    if args.spread is not None:
        cfg["glow_spread"] = max(0, min(30, args.spread))
        changed.append(f"spread={cfg['glow_spread']}")
    if args.seconds:
        cfg["show_seconds"] = args.seconds == "on"; changed.append(f"seconds={args.seconds}")
    if args.date:
        cfg["show_date"] = args.date == "on"; changed.append(f"date={args.date}")
    if args.weekday:
        cfg["show_weekday"] = args.weekday == "on"; changed.append(f"weekday={args.weekday}")
    if args.top:
        cfg["always_on_top"] = args.top == "on"; changed.append(f"top={args.top}")

    if changed:
        save_config(cfg)
        print("✔ Обновлено:", ", ".join(changed))
        print("  Запущенный виджет применит изменения в течение ~0.3 с.")

    if args.show or not changed:
        print("\nТекущие настройки:")
        for k in ("bg_alpha", "time_color", "date_color", "weekday_color",
                  "font_family", "font_size", "time_format",
                  "glow_layers", "glow_spread",
                  "show_seconds", "show_date", "show_weekday", "always_on_top"):
            print(f"  {k:16} = {cfg[k]}")


if __name__ == "__main__":
    cli()