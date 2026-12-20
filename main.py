# -*- coding: utf-8 -*-
"""
Приложение «На связи»
Kivy 2.x
"""
import os
import json
import datetime
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.checkbox import CheckBox
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.utils import get_color_from_hex
import requests

# Замени на свой URL из Firebase
FIREBASE_URL = "https://nasvyazi-b19b0-default-rtdb.europe-west1.firebasedatabase.app/"


def fb_get(path):
    """Читать данные"""
    try:
        r = requests.get(f"{FIREBASE_URL}/{path}.json", timeout=10)
        return r.json()
    except Exception:
        return None


def fb_set(path, data):
    """Записать данные (перезаписать)"""
    try:
        r = requests.put(f"{FIREBASE_URL}/{path}.json", json=data, timeout=10)
        return r.json()
    except Exception:
        return None


def fb_push(path, data):
    """Добавить запись (автоматический ID)"""
    try:
        r = requests.post(f"{FIREBASE_URL}/{path}.json", json=data, timeout=10)
        return r.json()
    except Exception:
        return None

# ---------- Цвета (бело-зелёная тема) ----------
GREEN = get_color_from_hex("#2E7D32")
GREEN_LIGHT = get_color_from_hex("#A5D6A7")
WHITE = get_color_from_hex("#FFFFFF")
GRAY = get_color_from_hex("#E0E0E0")
RED = get_color_from_hex("#C62828")

Window.clearcolor = WHITE

# ---------- Пути ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

TECH_FILE = os.path.join(DATA_DIR, "tech.json")
PASS_FILE = os.path.join(DATA_DIR, "password.json")
REP_FILE = os.path.join(DATA_DIR, "reports.json")

# ---------- Техника по умолчанию ----------
DEFAULT_TECH = [
    "Арион 640 5978",
    "Бензовоз ГАЗ (бак)",
    "Бензовоз УРАЛ (бак)",
    "К-700А",
    "КАМАЗ В601КС",
    "КАМАЗ В662КС",
    "КАМАЗ Р742КТ",
    "КАМАЗ Р774КТ",
    "КАМАЗ У370КН/С121РЕ",
    "Кейс",
    "Комбайн CLAAS TUCANO 0014",
    "Комбайн LEXION, 8700",
    "Комбайн TUCANO 0743",
    "Комбайн TUCANO 0744",
    "ГАЗ САЗ 2507(самосвал)",
    "МАЗ 870",
    "МАНИТУ 2619 аренда",
    "МАНИТУ 8350",
    "МАНИТУ 8409",
    "Массей7724 2021",
    "Массей7724 2040",
    "Массей7724 2048",
    "Массей7724 9027",
    "Массей8737 4025",
    "Массей8737 7041",
    "Опрыскиватель STARA",
    "Опрыскиватель Барс 05/24",
    "Опрыскиватель Барс 06/25",
    "Погрузчик LONKING",
    "РСМ 3485 №314",
    "РСМ 3485 №315",
    "РСМ Бюллер 2400 764",
    "РСМ142 АКРОС",
    "РСМ2000",
    "РСМ2400 БЮЛЛЕР 5138",
    "РСМ2400 БЮЛЛЕР 6039",
    "РСМ2400 БЮЛЛЕР 8408",
    "РСМ 398",
    "РСМ 437",
    "РСМ 478",
    "РСМ 498",
    "РСМ 529",
    "РСМ 543",
    "РСМ 544",
    "РСМ 626",
    "РСМ 873",
    "Самоходный опрыскиватель",
]

DEFAULT_PASSWORD = "123456"  # 6 символов


# ---------- Загрузка / сохранение ----------
def load_json(path, default):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return default
    return default


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# ---------- Утилиты ----------
def make_button(text, on_press=None, bg=GREEN, color=WHITE, height=48):
    btn = Button(
        text=text,
        on_press=on_press,
        background_normal="",
        background_color=bg,
        color=color,
        size_hint_y=None,
        height=height,
        font_size="16sp",
    )
    return btn


# =====================================================================
# ЭКРАНЫ
# =====================================================================

class StartScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation="vertical", padding=30, spacing=20)
        root.add_widget(Label(
            text="На связи",
            font_size="34sp",
            color=GREEN,
            bold=True,
            size_hint_y=None, height=80
        ))
        root.add_widget(Label(text="Кто заходит?", font_size="20sp", color=GREEN))
        root.add_widget(make_button("Водитель", self.go_driver, height=60))
        root.add_widget(make_button("Глав. Инженер", self.go_engineer, height=60))
        self.add_widget(root)

    def go_driver(self, *a):
        self.manager.current = "driver"

    def go_engineer(self, *a):
        self.manager.current = "password"


class PasswordScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation="vertical", padding=30, spacing=20)
        root.add_widget(Label(text="Введите пароль", font_size="22sp", color=GREEN,
                              size_hint_y=None, height=50))
        self.pwd = TextInput(password=True, multiline=False, size_hint_y=None,
                             height=50, font_size="20sp")
        root.add_widget(self.pwd)
        self.error = Label(text="", color=RED, size_hint_y=None, height=30)
        root.add_widget(self.error)
        root.add_widget(make_button("Подтвердить", self.check))
        root.add_widget(make_button("Назад", lambda *a: setattr(self.manager, "current", "start"),
                                    bg=GRAY, color=GREEN))
        self.add_widget(root)

    def check(self, *a):
        pwd_data = fb_get("password") or {}
        stored = pwd_data.get("value", DEFAULT_PASSWORD)
        if self.pwd.text == stored:
            self.error.text = ""
            self.pwd.text = ""
            self.manager.current = "engineer"
            self.manager.get_screen("engineer").refresh()
        else:
            self.error.text = "Неверная запись"


class DriverScreen(Screen):
    """Экран водителя: ФИО, техника, литры/проценты."""
    def __init__(self, **kw):
        super().__init__(**kw)
        self.tech_list = []
        self.root_layout = BoxLayout(orientation="vertical", padding=20, spacing=15)
        self.rebuild()
        self.add_widget(self.root_layout)

    def rebuild(self):
        self.root_layout.clear_widgets()
        self.tech_list = fb_get("tech") or DEFAULT_TECH

        self.root_layout.add_widget(Label(
            text="Отчёт водителя", font_size="24sp", color=GREEN, bold=True,
            size_hint_y=None, height=50))

        # 1. ФИО
        self.root_layout.add_widget(Label(text="ФИО:", color=GREEN, size_hint_y=None, height=30))
        self.fio = TextInput(multiline=False, size_hint_y=None, height=45, font_size="18sp")
        self.root_layout.add_widget(self.fio)

        # 2. Техника
        self.root_layout.add_widget(Label(text="Техника:", color=GREEN, size_hint_y=None, height=30))
        self.spinner = Spinner(
            text=self.tech_list[0] if self.tech_list else "",
            values=self.tech_list,
            size_hint_y=None, height=45, font_size="18sp",
            background_normal="", background_color=GREEN_LIGHT, color=GREEN,
        )
        self.root_layout.add_widget(self.spinner)

        # 3. Литры
        self.root_layout.add_widget(Label(text="Остаток топлива (литры):", color=GREEN,
                                          size_hint_y=None, height=30))
        self.liters = TextInput(multiline=False, size_hint_y=None, height=45,
                                font_size="18sp", input_filter="float")
        self.root_layout.add_widget(self.liters)

        # чекбокс «в процентах»
        cb_row = BoxLayout(size_hint_y=None, height=40, spacing=10)
        cb_row.add_widget(Label(text="Техника измеряет в процентах", color=GREEN))
        self.percent_cb = CheckBox(active=False, color=GREEN)
        self.percent_cb.bind(active=self.toggle_percent)
        cb_row.add_widget(self.percent_cb)
        self.root_layout.add_widget(cb_row)

        # 4. Проценты (скрыто изначально)
        self.percent_label = Label(text="Остаток топлива (проценты):", color=GREEN,
                                   size_hint_y=None, height=30)
        self.percent = TextInput(multiline=False, size_hint_y=None, height=45,
                                 font_size="18sp", input_filter="float")
        self.percent_label.opacity = 0
        self.percent.opacity = 0
        self.percent.disabled = True
        self.root_layout.add_widget(self.percent_label)
        self.root_layout.add_widget(self.percent)

        # Кнопка отправить
        self.send_btn = make_button("Отправить", self.send_report, height=55)
        self.root_layout.add_widget(self.send_btn)

        self.root_layout.add_widget(make_button(
            "Назад", lambda *a: setattr(self.manager, "current", "start"),
            bg=GRAY, color=GREEN))

        # статус
        self.status = Label(text="", color=GREEN, size_hint_y=None, height=30)
        self.root_layout.add_widget(self.status)

    def toggle_percent(self, checkbox, value):
        if value:
            self.percent_label.opacity = 1
            self.percent.opacity = 1
            self.percent.disabled = False
            self.liters.opacity = 0.3
            self.liters.disabled = True
        else:
            self.percent_label.opacity = 0
            self.percent.opacity = 0
            self.percent.disabled = True
            self.liters.opacity = 1
            self.liters.disabled = False

    def send_report(self, *a):
        fio = self.fio.text.strip()
        tech = self.spinner.text
        if not fio or not tech:
            self.status.text = "Заполните ФИО и выберите технику"
            self.status.color = RED
            return

        if self.percent_cb.active:
            val = self.percent.text.strip()
            unit = "%"
        else:
            val = self.liters.text.strip()
            unit = "л"

        if not val:
            self.status.text = "Введите остаток топлива"
            self.status.color = RED
            return

        fb_push("reports", {
            "fio": fio,
            "tech": tech,
            "value": val,
            "unit": unit,
            "date": datetime.datetime.now().strftime("%d.%m.%Y %H:%M"),
            "ts": datetime.datetime.now().timestamp(),
        })

        self.status.text = "Отчёт отправлен!"
        self.status.color = GREEN
        self.fio.text = ""
        self.liters.text = ""
        self.percent.text = ""
        self.percent_cb.active = False

        # уведомления больше не нужны в этом месяце
        App.get_running_app().mark_report_sent()


class EngineerScreen(Screen):
    """Экран главного инженера: список отчётов + кнопки."""
    def __init__(self, **kw):
        super().__init__(**kw)
        root = BoxLayout(orientation="vertical", padding=10, spacing=10)

        # верхние кнопки
        top = BoxLayout(size_hint_y=None, height=50, spacing=8)
        top.add_widget(make_button("Техника", self.open_tech, height=50))
        top.add_widget(make_button("Пароль", self.open_password, height=50))
        top.add_widget(make_button("Очистить", self.confirm_clear_reports,
                                   bg=RED, color=WHITE, height=50))
        top.add_widget(make_button("Выход", lambda *a: setattr(self.manager, "current", "start"),
                                   bg=GRAY, color=GREEN, height=50))
        root.add_widget(top)

        # список отчётов
        self.scroll = ScrollView()
        self.list_layout = BoxLayout(orientation="vertical", spacing=8, size_hint_y=None)
        self.list_layout.bind(minimum_height=self.list_layout.setter("height"))
        self.scroll.add_widget(self.list_layout)
        root.add_widget(self.scroll)

        # нижняя кнопка формирования сводной таблицы
        root.add_widget(make_button("Сформировать таблицу", self.build_summary, height=55))

        self.add_widget(root)

    def refresh(self):
        self.list_layout.clear_widgets()
        data = fb_get("reports")
        reports = list(data.values()) if data else []
        reports.sort(key=lambda x: x["ts"], reverse=True)
        if not reports:
            self.list_layout.add_widget(Label(text="Пока нет отчётов", color=GREEN,
                                              size_hint_y=None, height=40))
            return
        for r in reversed(reports):
            row = BoxLayout(size_hint_y=None, height=70, spacing=8)
            txt = f"{r['date']}  |  {r['fio']}\n{r['tech']} — {r['value']} {r['unit']}"
            row.add_widget(Label(text=txt, color=GREEN, halign="left", valign="middle"))
            self.list_layout.add_widget(row)

    # ---------- Очистка отчётов ----------
    def confirm_clear_reports(self, *a):
        content = BoxLayout(orientation="vertical", spacing=12, padding=15)
        content.add_widget(Label(
            text="Удалить все присланные отчёты водителей?\nЭто действие нельзя отменить.",
            color=GREEN, halign="center"))

        btns = BoxLayout(size_hint_y=None, height=50, spacing=10)

        def do_clear(btn):
            fb_set("reports", {})
            popup.dismiss()
            self.refresh()
            self._toast("Все отчёты очищены")

        btns.add_widget(make_button("Да, очистить", do_clear, bg=RED, color=WHITE, height=50))
        btns.add_widget(make_button("Отмена", lambda *a: popup.dismiss(),
                                    bg=GRAY, color=GREEN, height=50))
        content.add_widget(btns)

        popup = Popup(title="Подтверждение", content=content,
                      size_hint=(0.9, 0.45))
        popup.open()

    # ---------- Кнопка «Техника» ----------
    def open_tech(self, *a):
        tech = fb_get("tech") or DEFAULT_TECH
        content = BoxLayout(orientation="vertical", spacing=8, padding=10)
        scroll = ScrollView()
        lst = BoxLayout(orientation="vertical", spacing=6, size_hint_y=None)
        lst.bind(minimum_height=lst.setter("height"))

        def make_row(t):
            row = BoxLayout(size_hint_y=None, height=45, spacing=6)
            ti = TextInput(text=t, multiline=False, font_size="16sp")
            row.add_widget(ti)
            def del_btn(btn, row=row):
                lst.remove_widget(row)
            row.add_widget(Button(text="✕", size_hint_x=None, width=50,
                                  background_normal="", background_color=RED,
                                  color=WHITE, on_press=del_btn))
            return row, ti

        inputs = []
        for t in tech:
            row, ti = make_row(t)
            lst.add_widget(row)
            inputs.append(ti)

        scroll.add_widget(lst)
        content.add_widget(scroll)

        def add_new(btn):
            row, ti = make_row("")
            lst.add_widget(row)
            inputs.append(ti)

        content.add_widget(make_button("Добавить технику", add_new, height=45))

        def save_changes(btn):
            new_list = [ti.text.strip() for ti in inputs if ti.text.strip()]
            fb_set("tech", new_list)
            popup.dismiss()

        content.add_widget(make_button("Сохранить и выйти", save_changes, height=50))

        popup = Popup(title="Техника", content=content, size_hint=(0.95, 0.9))
        popup.open()

    # ---------- Кнопка «Пароль» ----------

    def open_password(self, *a):
        try:
            content = BoxLayout(orientation="vertical", spacing=10, padding=10)

            content.add_widget(Label(
                text="Новый пароль (6 символов)",
                color=GREEN,
                size_hint_y=None,
                height=35,
            ))

            def limit_six(text, from_undo):
                return text[:6]

            inp = TextInput(
                multiline=False,
                password=True,
                size_hint_y=None,
                height=45,
                font_size="18sp",
                input_filter=limit_six,  # ← ограничение длины через фильтр
            )
            content.add_widget(inp)

            msg = Label(text="", color=RED, size_hint_y=None, height=30)
            content.add_widget(msg)

            # Сначала создаём popup, потом функцию, которая его использует
            popup = Popup(
                title="Изменение пароля",
                content=content,
                size_hint=(0.9, 0.55),
            )

            def save_pwd(btn, *_):
                if len(inp.text) != 6:
                    msg.text = "Пароль должен быть из 6 символов"
                    msg.color = RED
                    return
                try:
                    fb_set("password", {"value": inp.text})
                except Exception as e:
                    msg.text = "Ошибка сохранения: %s" % e
                    msg.color = RED
                    return
                msg.text = "Пароль сохранён"
                msg.color = GREEN
                Clock.schedule_once(lambda dt: popup.dismiss(), 0.8)

            content.add_widget(make_button("Сохранить", save_pwd, height=50))
            content.add_widget(make_button(
                "Отмена",
                lambda *a: popup.dismiss(),
                bg=GRAY,
                color=GREEN,
                height=45,
            ))

            popup.open()

        except Exception as e:
            # Если что-то пошло не так — покажем ошибку, а не упадём
            err = Popup(
                title="Ошибка",
                content=Label(text=str(e), color=RED),
                size_hint=(0.9, 0.4),
            )
            err.open()

    # ---------- Сводная таблица ----------
    def build_summary(self, *a):
        tech = fb_get("tech") or DEFAULT_TECH
        data = fb_get("reports")
        reports = list(data.values()) if data else []

        # Для каждой техники ищем последний отчёт
        last_by_tech = {}
        for r in reports:
            last_by_tech[r["tech"]] = r

        rows = []
        for t in tech:
            r = last_by_tech.get(t)
            if r:
                # Время берём из поля date (формат "дд.мм.гггг чч:мм")
                # Если хотите только время — используйте r["date"].split()[-1]
                rows.append((
                    r["fio"] or "—",
                    t or "—",
                    f"{r['value']} {r['unit']}" if r.get("value") else "—",
                    r["date"] if r.get("date") else "—",
                    "Есть данные",
                ))
            else:
                rows.append(("—", t or "—", "—", "—", "—"))

        content = BoxLayout(orientation="vertical", spacing=8, padding=8)
        scroll = ScrollView()
        grid = GridLayout(cols=5, spacing=4, size_hint_y=None)
        grid.bind(minimum_height=grid.setter("height"))

        # Заголовки
        for h in ("ФИО", "Техника", "Остаток", "Время", "Статус"):
            grid.add_widget(Label(text=h, color=GREEN, bold=True,
                                  size_hint_y=None, height=35))

        for fio, t, val, dt, st in rows:
            grid.add_widget(Label(text=fio, color=GREEN, size_hint_y=None, height=35))
            grid.add_widget(Label(text=t, color=GREEN, size_hint_y=None, height=35))
            grid.add_widget(Label(text=val, color=GREEN, size_hint_y=None, height=35))
            grid.add_widget(Label(text=dt, color=GREEN, size_hint_y=None, height=35))
            grid.add_widget(Label(text=st, color=GREEN, size_hint_y=None, height=35))

        scroll.add_widget(grid)
        content.add_widget(scroll)

        def export_excel(btn):
            self._export_excel(rows)

        content.add_widget(make_button("Сохранить в Excel", export_excel, height=50))

        popup = Popup(title="Сводная таблица", content=content, size_hint=(0.95, 0.9))
        popup.open()




    def _export_excel(self, rows):
            try:
                import openpyxl
            except ImportError:
                self._export_csv(rows)
                return

            from plyer import filechooser
            from openpyxl import Workbook

            wb = Workbook()
            ws = wb.active
            ws.title = "Отчёты"
            ws.append(["ФИО", "Техника", "Остаток", "Время", "Статус"])
            for r in rows:
                ws.append(list(r))

            def on_selection(selection):
                if selection:
                    path = selection[0]
                    if not path.endswith(".xlsx"):
                        path += ".xlsx"
                    wb.save(path)
                    self._toast(f"Сохранено: {path}")

            try:
                filechooser.save_file(
                    on_selection=on_selection,
                    filters=["*.xlsx"],
                    title="Куда сохранить таблицу?"
                )
            except Exception:
                path = os.path.join(DATA_DIR, "summary.xlsx")
                wb.save(path)
                self._toast(f"Сохранено: {path}")

    def _export_csv(self, rows):
            import csv
            path = os.path.join(DATA_DIR, "summary.csv")
            with open(path, "w", newline="", encoding="utf-8-sig") as f:
                w = csv.writer(f, delimiter=";")
                w.writerow(["ФИО", "Техника", "Остаток", "Время", "Статус"])
                for r in rows:
                    w.writerow(r)
            self._toast(f"Сохранено (CSV): {path}")
# =====================================================================
# ПРИЛОЖЕНИЕ
# =====================================================================

class NaSvyaziApp(App):
    def build(self):
        self.title = "На связи"
        sm = ScreenManager()
        sm.add_widget(StartScreen(name="start"))
        sm.add_widget(PasswordScreen(name="password"))
        sm.add_widget(DriverScreen(name="driver"))
        sm.add_widget(EngineerScreen(name="engineer"))
        self.sm = sm

        # Планировщик уведомлений
        self._schedule_notifications()
        Clock.schedule_interval(self._tick_notifications, 60)
        return sm

    # ---------- Уведомления ----------
    def _schedule_notifications(self):
        """Запускает фоновый таймер через Android AlarmManager, если доступно."""
        try:
            from android import mActivity  # noqa
            from jnius import autoclass
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            # Простейший вариант: используем native-уведомления через plyer
            from plyer import notification
            self._notification_api = notification
        except Exception:
            self._notification_api = None

    def _tick_notifications(self, dt):
        """Проверка каждую минуту: 1-е число месяца, 04:00–06:00 МСК, каждые 30 мин."""
        now = datetime.datetime.utcnow() + datetime.timedelta(hours=3)  # МСК
        if now.day != 1:
            return
        if not (4 <= now.hour < 6):
            return

        # Проверяем, слал ли уже отчёт в этом месяце
        reports = load_json(REP_FILE, [])
        month_prefix = now.strftime("%m.%Y")
        for r in reports:
            if r["date"].endswith(month_prefix) or (month_prefix in r["date"]):
                return  # уже есть отчёт — не шлём

        # Отправляем каждые 30 минут: минуты 0 и 30
        if now.minute not in (0, 30):
            return

        self._send_notification(
            "Пришлите пожалуйста показания остатков топлива начиная с 8:00 и до 10:00"
        )

    def _send_notification(self, text):
        if self._notification_api:
            try:
                self._notification_api.notify(title="На связи", message=text, app_name="На связи")
                return
            except Exception:
                pass
        print("NOTIFICATION:", text)

    def mark_report_sent(self):
        """Вызывается после отправки отчёта водителем."""
        # Факт отправки фиксируется в reports.json — метод-заглушка
        pass


if __name__ == "__main__":
    NaSvyaziApp().run()