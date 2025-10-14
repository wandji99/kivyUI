from kivy.lang import Builder
from kivy.uix.dropdown import DropDown
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.properties import (
    StringProperty,
    ListProperty,
    NumericProperty,
    AliasProperty,
    ObjectProperty,
)
from kivy.clock import Clock
from calendar import Calendar, month_name
from datetime import datetime
from dateutil.relativedelta import relativedelta
from functools import partial


KV = """
#:import rgba kivy.utils.rgba
#:import dp kivy.metrics.dp


<WeekDayNames>:
    padding: [10,0,10,0]
    size_hint_y: None
    height: 44

<DatePicker>:
    left_icon: 'material-symbols--calendar-month-rounded.png'

<DayView>:
    spacing: 10
    orientation: 'vertical'
    size_hint_y: None
    height: 44*6
    padding: [10,0,10,10]

<Week>:
    size_hint_y: None
    height: 36

<MonthView>:
    cols: 3
    spacing: 10
    padding: [10,10,10,10]

<YearView>:
    cols: 3
    spacing: 10
    padding: [10,10,10,10]

<DatePickerDropDown>:
    canvas.before:
        Color:
            rgba: rgba('#0f172a')
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [10]
        Color:
            rgba: .5,.5,.5,1
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, 10, 10, 10, 10, 100)
    auto_width: False
    size_hint_x: None
    width: dp(320)
"""


class NavBar(BoxLayout):
    datepicker = ObjectProperty(None)
    _date_string = StringProperty("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.size_hint_y = None
        self.height = 44
        self.spacing = 30
        self.padding = [10, 10, 10, 10]

        from kivyui.widgets.ubutton import UButton

        self.prev_button = UButton(
            color="sky",
            variant="ghost",
            left_icon="material-symbols--arrow-back-ios-new-rounded.png",
            size_hint_x=None,
            width=44,
        )
        self.prev_button.bind(on_release=self.on_nav_button_press)

        self.month_label = UButton(color="sky", variant="ghost", text=self._date_string)
        self.month_label.bind(on_release=self.on_view_switch_press)

        self.next_button = UButton(
            color="sky",
            variant="ghost",
            left_icon="material-symbols--arrow-forward-ios-rounded.png",
            size_hint_x=None,
            width=44,
        )
        self.next_button.bind(on_release=self.on_nav_button_press)

        self.add_widget(self.prev_button)
        self.add_widget(self.month_label)
        self.add_widget(self.next_button)

        self.bind(_date_string=self._update_month_label)

    def _update_month_label(self, *args):
        if hasattr(self, "month_label"):
            self.month_label.text = self._date_string

    def on_nav_button_press(self, instance):
        delta = -1 if instance == self.prev_button else 1
        self.datepicker.change_view_date(delta)

    def on_view_switch_press(self, *args):
        self.datepicker.switch_to_next_view()


class Day(BoxLayout):
    text = StringProperty("")
    year = NumericProperty(0)
    month = NumericProperty(0)
    day_view = ObjectProperty(None)
    selected = NumericProperty(0)
    is_today = NumericProperty(0)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        from kivyui.widgets.ubutton import UButton

        self.add_widget(Widget())

        # 1. Create the button first
        self.button = UButton(
            color="sky", rounded=True, text=self.text, size_hint_x=None, width=36
        )
        self.button.bind(on_release=self._on_button_release)
        self.add_widget(self.button)
        self.add_widget(Widget())

        # 2. Set up bindings
        self.bind(
            text=self._update_button_text,
            selected=self._update_button_color,
            is_today=self._update_button_color,
        )

        # 3. Now, set the property which will trigger the bound callback
        today = datetime.now()
        if (
            self.year == today.year
            and self.month == today.month
            and int(self.text) == today.day
        ):
            self.is_today = 1

    def _update_button_text(self, *args):
        if hasattr(self, "button"):
            self.button.text = self.text

    def _update_button_color(self, *args):
        if hasattr(self, "button"):
            if self.selected:
                self.button.color = "green"
                self.button.variant = "solid"
            elif self.is_today:
                self.button.color = "blue"
                self.button.variant = "outline"
            else:
                self.button.color = "sky"
                self.button.variant = "ghost"

    def _on_button_release(self, *args):
        self.select_date(self)
        self.selected = 1

    def select_date(self, day_button):
        self.day_view.select_date(day_button)


class EmptyDay(Widget):
    pass


class Week(BoxLayout):
    pass


class DayView(BoxLayout):
    calendar = Calendar()
    datepicker = ObjectProperty(None)
    _timestamp = 0

    def __init__(self, timestamp, **kwargs):
        super().__init__(**kwargs)
        Clock.schedule_once(partial(self.set_month, timestamp))

    def set_month(self, timestamp, dt=0):
        self._timestamp = timestamp
        date = datetime.fromtimestamp(timestamp)
        cal = self.calendar.monthdatescalendar(date.year, date.month)
        self.clear_widgets()

        today = datetime.now()
        min_date = self.datepicker.min_date
        max_date = self.datepicker.max_date

        for w in cal:
            bl = Week()
            for d in w:
                if d.month == date.month:
                    day_widget = Day(
                        text=f"{d.day}", year=d.year, month=d.month, day_view=self
                    )

                    is_disabled = False
                    # Use datetime.date for comparison to ignore time
                    current_date_obj = datetime(d.year, d.month, d.day).date()
                    if min_date and current_date_obj < min_date.date():
                        is_disabled = True
                    if max_date and current_date_obj > max_date.date():
                        is_disabled = True
                    day_widget.button.disabled = is_disabled

                    if (
                        d.year == today.year
                        and d.month == today.month
                        and d.day == today.day
                    ):
                        day_widget.is_today = 1
                    bl.add_widget(day_widget)
                else:
                    bl.add_widget(Widget())
            self.add_widget(bl)

    def select_date(self, day_button):
        for w in self.children:
            for d in w.children:
                if isinstance(d, Day):
                    d.selected = 0
        self.datepicker._set_date(
            day_button.year, day_button.month, int(day_button.text)
        )


class MonthView(GridLayout):
    datepicker = ObjectProperty(None)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        from kivyui.widgets.ubutton import UButton

        for i in range(1, 13):
            btn = UButton(text=month_name[i][:3], color="sky", variant="ghost")
            btn.bind(on_release=partial(self.on_month_select, i))
            self.add_widget(btn)

    def on_month_select(self, month_index, *args):
        self.datepicker.select_month(month_index)


class YearView(GridLayout):
    datepicker = ObjectProperty(None)
    current_year = NumericProperty(datetime.now().year)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(current_year=self.update_years)
        self.update_years()

    def update_years(self, *args):
        self.clear_widgets()
        from kivyui.widgets.ubutton import UButton

        start_year = self.current_year - 4
        for i in range(9):
            year = start_year + i
            btn = UButton(text=str(year), color="sky", variant="ghost")
            btn.bind(on_release=partial(self.on_year_select, year))
            self.add_widget(btn)

    def on_year_select(self, year, *args):
        self.datepicker.select_year(year)


class DatePickerDropDown(DropDown):
    pass


class WeekDayNames(BoxLayout):
    def __init__(self, wn, **kwargs):
        super().__init__(**kwargs)
        for d in wn:
            self.add_widget(Label(text=d))


class DatePicker(BoxLayout):
    week_day_names = ListProperty(["L", "M", "M", "J", "V", "S", "D"])
    _selected_timestamp = NumericProperty(0)
    min_date = ObjectProperty(None, allownone=True)
    max_date = ObjectProperty(None, allownone=True)

    text = StringProperty("")
    color = StringProperty("sky")
    variant = StringProperty("outline")
    left_icon = StringProperty("material-symbols--calendar-month-rounded.png")
    placeholder = StringProperty("Sélectionner une date")
    date_format = StringProperty("%-d %b, %Y")

    _current_view = StringProperty("days")  # 'days', 'months', 'years'
    _view_date = ObjectProperty(datetime.now())

    __events__ = ("on_date_select",)

    def get_selected_date(self):
        if self._selected_timestamp > 0:
            return datetime.fromtimestamp(self._selected_timestamp)
        return None

    selected_date = AliasProperty(get_selected_date, None, bind=["_selected_timestamp"])

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        from kivyui.widgets.ubutton import UButton

        self.button = UButton(
            text=self.placeholder if not self.text else self.text,
            color=self.color,
            variant=self.variant,
            left_icon=self.left_icon,
        )
        self.button.bind(on_release=self._on_button_release)
        self.add_widget(self.button)

        self.dropdown = DatePickerDropDown()
        self.dropdown.bind(on_dismiss=self._on_dropdown_dismiss)

        self.navbar = NavBar(datepicker=self)
        self.weekday_names = WeekDayNames(self.week_day_names)
        self.view_container = BoxLayout(orientation="vertical", size_hint_y=None)
        self.view_container.bind(minimum_height=self.view_container.setter("height"))

        self.dropdown.add_widget(self.navbar)
        self.dropdown.add_widget(self.weekday_names)
        self.dropdown.add_widget(self.view_container)

        self.bind(
            text=self._update_button_text,
            color=self._update_button_color,
            variant=self._update_button_variant,
            left_icon=self._update_button_icon,
            placeholder=self._update_placeholder,
            _current_view=self.update_view,
            _view_date=self.update_view,
        )

        self.update_view()

    def _update_button_text(self, *args):
        if hasattr(self, "button"):
            self.button.text = self.text

    def _update_button_color(self, *args):
        if hasattr(self, "button"):
            self.button.color = self.color

    def _update_button_variant(self, *args):
        if hasattr(self, "button"):
            self.button.variant = self.variant

    def _update_button_icon(self, *args):
        if hasattr(self, "button"):
            self.button.left_icon = self.left_icon

    def _update_placeholder(self, *args):
        if hasattr(self, "button") and self._selected_timestamp == 0:
            self.button.text = self.placeholder

    def _on_button_release(self, *args):
        self.dropdown.open(self.button)

    def _on_dropdown_dismiss(self, *args):
        self._current_view = "days"

    def _set_text(self, timestamp):
        self.text = datetime.fromtimestamp(timestamp).strftime(self.date_format)
        self._selected_timestamp = timestamp

    def _set_date(self, year, month, day):
        timestamp = datetime(year, month, day).timestamp()
        self._set_text(timestamp)
        self.dropdown.dismiss()
        self.dispatch("on_date_select", self.selected_date)

    def clear_selection(self):
        self._selected_timestamp = 0
        self.text = ""
        if hasattr(self, "button"):
            self.button.text = self.placeholder

    def on_date_select(self, selected_date):
        pass

    def update_view(self, *args):
        self.view_container.clear_widgets()
        if self._current_view == "days":
            self.weekday_names.height = 44
            self.weekday_names.opacity = 1
            view = DayView(self._view_date.timestamp(), datepicker=self)
            self.navbar._date_string = self._view_date.strftime("%B %Y")
        elif self._current_view == "months":
            self.weekday_names.height = 0
            self.weekday_names.opacity = 0
            view = MonthView(datepicker=self)
            self.navbar._date_string = self._view_date.strftime("%Y")
        elif self._current_view == "years":
            self.weekday_names.height = 0
            self.weekday_names.opacity = 0
            view = YearView(datepicker=self, current_year=self._view_date.year)
            start_year = view.current_year - 4
            end_year = start_year + 8
            self.navbar._date_string = f"{start_year} - {end_year}"

        self.view_container.add_widget(view)

    def switch_to_next_view(self):
        if self._current_view == "days":
            self._current_view = "months"
        elif self._current_view == "months":
            self._current_view = "years"

    def change_view_date(self, delta):
        if self._current_view == "days":
            self._view_date += relativedelta(months=delta)
        elif self._current_view == "months":
            self._view_date += relativedelta(years=delta)
        elif self._current_view == "years":
            self.view_container.children[0].current_year += 9 * delta

    def select_month(self, month_index):
        self._view_date = self._view_date.replace(month=month_index)
        self._current_view = "days"

    def select_year(self, year):
        self._view_date = self._view_date.replace(year=year)
        self._current_view = "months"


Builder.load_string(KV)
