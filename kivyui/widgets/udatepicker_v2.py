"""
UDatePicker V2 - Modern date picker inspired by NuxtUI Calendar

Features:
- Modern design with color system V2
- UPopover instead of DropDown
- Lucide icons
- Smooth animations
- Range selection support (optional)
- Better state management
- Keyboard navigation support
"""

from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.properties import (
    StringProperty,
    ListProperty,
    NumericProperty,
    BooleanProperty,
    ObjectProperty,
    AliasProperty,
)
from kivy.metrics import dp
from kivy.clock import Clock
from calendar import Calendar, month_name
from datetime import datetime, timedelta
from functools import partial

from kivyui.data.colors import get_color_for_variant

KV = """
<NavBarV2>:
    orientation: 'horizontal'
    size_hint_y: None
    height: dp(40)
    spacing: dp(8)

<WeekDayNamesV2>:
    size_hint_y: None
    height: dp(32)
    spacing: 0

<DayViewV2>:
    orientation: 'vertical'
    size_hint_y: None
    spacing: dp(4)

<WeekV2>:
    size_hint_y: None
    height: dp(40)
    spacing: dp(4)

<MonthViewV2>:
    cols: 3
    spacing: dp(8)
    size_hint_y: None
    height: dp(240)

<YearViewV2>:
    cols: 3
    spacing: dp(8)
    size_hint_y: None
    height: dp(240)
"""

Builder.load_string(KV)


class NavBarV2(BoxLayout):
    """Navigation bar with prev/next buttons and month/year label"""
    datepicker = ObjectProperty(None)
    _date_string = StringProperty("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        from kivyui.widgets.ubutton import UButton

        # Previous button
        self.prev_button = UButton(
            color=self.datepicker.color if self.datepicker else "primary",
            variant="ghost",
            left_icon="chevron-left",
            size_hint_x=None,
            width=dp(40),
            size_variant="sm",
        )
        self.prev_button.bind(on_release=self.on_prev)

        # Month/Year label (clickable to switch views)
        self.month_label = UButton(
            color=self.datepicker.color if self.datepicker else "primary",
            variant="ghost",
            text=self._date_string,
            size_variant="sm",
        )
        self.month_label.bind(on_release=self.on_label_click)

        # Next button
        self.next_button = UButton(
            color=self.datepicker.color if self.datepicker else "primary",
            variant="ghost",
            left_icon="chevron-right",
            size_hint_x=None,
            width=dp(40),
            size_variant="sm",
        )
        self.next_button.bind(on_release=self.on_next)

        self.add_widget(self.prev_button)
        self.add_widget(self.month_label)
        self.add_widget(self.next_button)

        self.bind(_date_string=self._update_label)

    def _update_label(self, *args):
        if hasattr(self, "month_label"):
            self.month_label.text = self._date_string

    def on_prev(self, *args):
        self.datepicker.change_view_date(-1)

    def on_next(self, *args):
        self.datepicker.change_view_date(1)

    def on_label_click(self, *args):
        self.datepicker.switch_to_next_view()


class DayButtonV2(BoxLayout):
    """Individual day button with modern styling"""
    text = StringProperty("")
    year = NumericProperty(0)
    month = NumericProperty(0)
    day_view = ObjectProperty(None)
    selected = BooleanProperty(False)
    is_today = BooleanProperty(False)
    is_in_range = BooleanProperty(False)
    is_range_start = BooleanProperty(False)
    is_range_end = BooleanProperty(False)
    disabled = BooleanProperty(False)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        from kivyui.widgets.ubutton import UButton

        # Use FloatLayout for proper centering
        from kivy.uix.floatlayout import FloatLayout
        container = FloatLayout()

        self.button = UButton(
            text=self.text,
            color=self.day_view.datepicker.color if self.day_view else "primary",
            variant="ghost",
            size_hint=(None, None),
            size=(dp(36), dp(36)),
            pos_hint={"center_x": 0.5, "center_y": 0.5},
            size_variant="sm",
            rounded=True,
        )
        self.button.bind(on_release=self._on_click)
        container.add_widget(self.button)
        self.add_widget(container)

        # Bind properties to update button appearance
        self.bind(
            text=self._update_appearance,
            selected=self._update_appearance,
            is_today=self._update_appearance,
            is_in_range=self._update_appearance,
            is_range_start=self._update_appearance,
            is_range_end=self._update_appearance,
            disabled=self._update_appearance,
        )

        # Check if today
        today = datetime.now()
        if (
            self.year == today.year
            and self.month == today.month
            and int(self.text) == today.day
        ):
            self.is_today = True

    def _update_appearance(self, *args):
        if not hasattr(self, "button"):
            return

        self.button.text = self.text
        self.button.disabled = self.disabled

        if self.disabled:
            self.button.variant = "ghost"
            self.button.opacity = 0.4
        elif self.selected or self.is_range_start or self.is_range_end:
            self.button.variant = "solid"
            self.button.opacity = 1.0
        elif self.is_in_range:
            self.button.variant = "soft"
            self.button.opacity = 1.0
        elif self.is_today:
            self.button.variant = "outline"
            self.button.opacity = 1.0
        else:
            self.button.variant = "ghost"
            self.button.opacity = 1.0

    def _on_click(self, *args):
        if not self.disabled:
            self.day_view.select_date(self)


class WeekV2(BoxLayout):
    """Week row containing 7 days"""
    pass


class DayViewV2(BoxLayout):
    """Calendar grid view showing days of the month"""
    calendar = Calendar()
    datepicker = ObjectProperty(None)
    _timestamp = NumericProperty(0)

    def __init__(self, timestamp, **kwargs):
        super().__init__(**kwargs)
        # Set fixed height for 6 weeks max
        self.size_hint_y = None
        self.height = dp(40) * 6 + dp(4) * 5  # 6 weeks + 5 spacings
        Clock.schedule_once(partial(self.set_month, timestamp), 0)

    def set_month(self, timestamp, dt=0):
        self._timestamp = timestamp
        date = datetime.fromtimestamp(timestamp)
        cal = self.calendar.monthdatescalendar(date.year, date.month)
        self.clear_widgets()

        today = datetime.now()
        min_date = self.datepicker.min_date
        max_date = self.datepicker.max_date
        selected_date = self.datepicker.selected_date
        range_start = self.datepicker.range_start
        range_end = self.datepicker.range_end

        for w in cal:
            week = WeekV2()
            for d in w:
                if d.month == date.month:
                    day_widget = DayButtonV2(
                        text=f"{d.day}",
                        year=d.year,
                        month=d.month,
                        day_view=self,
                    )

                    # Check if disabled
                    current_date_obj = datetime(d.year, d.month, d.day).date()
                    if min_date and current_date_obj < min_date.date():
                        day_widget.disabled = True
                    if max_date and current_date_obj > max_date.date():
                        day_widget.disabled = True

                    # Check if selected
                    if selected_date and current_date_obj == selected_date.date():
                        day_widget.selected = True

                    # Check if in range
                    if (
                        self.datepicker.mode == "range"
                        and range_start
                        and range_end
                    ):
                        if range_start.date() <= current_date_obj <= range_end.date():
                            day_widget.is_in_range = True
                        if current_date_obj == range_start.date():
                            day_widget.is_range_start = True
                        if current_date_obj == range_end.date():
                            day_widget.is_range_end = True

                    # Check if today
                    if current_date_obj == today.date():
                        day_widget.is_today = True

                    week.add_widget(day_widget)
                else:
                    week.add_widget(Widget())
            self.add_widget(week)

    def select_date(self, day_button):
        """Handle date selection"""
        selected_date = datetime(day_button.year, day_button.month, int(day_button.text))

        if self.datepicker.mode == "single":
            # Clear previous selection
            for w in self.children:
                for d in w.children:
                    if isinstance(d, DayButtonV2):
                        d.selected = False
            day_button.selected = True
            self.datepicker._set_date(selected_date)
        elif self.datepicker.mode == "range":
            self.datepicker._set_range_date(selected_date)
            # Refresh view to update range display
            self.set_month(self._timestamp)


class MonthViewV2(GridLayout):
    """Grid view for month selection"""
    datepicker = ObjectProperty(None)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        from kivyui.widgets.ubutton import UButton

        for i in range(1, 13):
            btn = UButton(
                text=month_name[i][:3],
                color=self.datepicker.color if self.datepicker else "primary",
                variant="ghost",
                size_variant="sm",
            )
            btn.bind(on_release=partial(self.on_month_select, i))
            self.add_widget(btn)

    def on_month_select(self, month_index, *args):
        self.datepicker.select_month(month_index)


class YearViewV2(GridLayout):
    """Grid view for year selection"""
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
            btn = UButton(
                text=str(year),
                color=self.datepicker.color if self.datepicker else "primary",
                variant="ghost",
                size_variant="sm",
            )
            btn.bind(on_release=partial(self.on_year_select, year))
            self.add_widget(btn)

    def on_year_select(self, year, *args):
        self.datepicker.select_year(year)


class WeekDayNamesV2(BoxLayout):
    """Week day names header"""

    def __init__(self, names, **kwargs):
        super().__init__(**kwargs)
        for name in names:
            lbl = Label(
                text=name,
                font_size=dp(12),
                color=(0.6, 0.6, 0.6, 1),
                size_hint_x=1,
            )
            self.add_widget(lbl)


class UDatePickerV2(BoxLayout):
    """
    Modern date picker widget inspired by NuxtUI Calendar
    
    Features:
    - Single or range selection mode
    - Modern design with color system V2
    - Lucide icons
    - Min/max date constraints
    - Customizable appearance
    
    Usage:
        picker = UDatePickerV2(
            color='primary',
            mode='single',  # or 'range'
            placeholder='Select date'
        )
        picker.bind(on_date_select=callback)
    """

    # Appearance
    color = StringProperty("primary")
    variant = StringProperty("outline")
    placeholder = StringProperty("Select date")
    date_format = StringProperty("%d %b, %Y")

    # Mode
    mode = StringProperty("single")  # 'single' or 'range'

    # Constraints
    min_date = ObjectProperty(None, allownone=True)
    max_date = ObjectProperty(None, allownone=True)

    # Week day names
    week_day_names = ListProperty(["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"])

    # Internal state
    _selected_timestamp = NumericProperty(0)
    _range_start_timestamp = NumericProperty(0)
    _range_end_timestamp = NumericProperty(0)
    _current_view = StringProperty("days")  # 'days', 'months', 'years'
    _view_date = ObjectProperty(datetime.now())

    # Events
    __events__ = ("on_date_select", "on_range_select")

    def get_selected_date(self):
        if self._selected_timestamp > 0:
            return datetime.fromtimestamp(self._selected_timestamp)
        return None

    selected_date = AliasProperty(get_selected_date, None, bind=["_selected_timestamp"])

    def get_range_start(self):
        if self._range_start_timestamp > 0:
            return datetime.fromtimestamp(self._range_start_timestamp)
        return None

    range_start = AliasProperty(get_range_start, None, bind=["_range_start_timestamp"])

    def get_range_end(self):
        if self._range_end_timestamp > 0:
            return datetime.fromtimestamp(self._range_end_timestamp)
        return None

    range_end = AliasProperty(get_range_end, None, bind=["_range_end_timestamp"])

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Set size_hint to prevent layout issues
        self.size_hint_y = None
        self.height = dp(50)
        
        from kivyui.widgets.ubutton import UButton
        from kivyui.widgets.upopover import UPopover

        # Trigger button - this is the ONLY widget in the main container
        self.button = UButton(
            text=self.placeholder,
            color=self.color,
            variant=self.variant,
            left_icon="calendar",
            size_variant="md",
        )
        self.button.bind(on_release=self._on_button_click)
        self.add_widget(self.button)

        # Popover container - separate from main widget tree
        # Height calculation: navbar(40) + weekdays(32) + days(260) + padding(32) + spacing(24) = ~388
        self.popover = UPopover(
            trigger=self.button,
            mode="bottom",
            arrow=True,
            color=self.color,
            variant="elevated",
            card_size=(dp(352), dp(400)),
        )

        # Calendar container - goes INSIDE the popover
        # Use size_hint_y=None for all children to prevent overlap
        self.calendar_container = BoxLayout(
            orientation="vertical",
            spacing=dp(8),
            padding=dp(12),
            size_hint_y=None,
        )
        # Bind to calculate total height
        self.calendar_container.bind(
            minimum_height=self.calendar_container.setter("height")
        )

        # Navigation bar
        self.navbar = NavBarV2(datepicker=self)
        self.calendar_container.add_widget(self.navbar)

        # Week day names
        self.weekday_names = WeekDayNamesV2(self.week_day_names)
        self.calendar_container.add_widget(self.weekday_names)

        # View container - must have size_hint_y=None to prevent overlap
        self.view_container = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(260)
        )
        self.calendar_container.add_widget(self.view_container)

        # Add calendar to popover body
        self.popover.body.add_widget(self.calendar_container)

        # Bindings
        self.bind(
            _current_view=self.update_view,
            _view_date=self.update_view,
            _selected_timestamp=self._update_button_text,
            _range_start_timestamp=self._update_button_text,
            _range_end_timestamp=self._update_button_text,
        )

        # Initialize view
        Clock.schedule_once(lambda dt: self.update_view(), 0)

    def _on_button_click(self, *args):
        self.popover.open()

    def _update_button_text(self, *args):
        if not hasattr(self, "button"):
            return

        if self.mode == "single":
            if self._selected_timestamp > 0:
                self.button.text = datetime.fromtimestamp(
                    self._selected_timestamp
                ).strftime(self.date_format)
            else:
                self.button.text = self.placeholder
        elif self.mode == "range":
            if self._range_start_timestamp > 0 and self._range_end_timestamp > 0:
                start_str = datetime.fromtimestamp(
                    self._range_start_timestamp
                ).strftime(self.date_format)
                end_str = datetime.fromtimestamp(self._range_end_timestamp).strftime(
                    self.date_format
                )
                self.button.text = f"{start_str} - {end_str}"
            elif self._range_start_timestamp > 0:
                self.button.text = (
                    datetime.fromtimestamp(self._range_start_timestamp).strftime(
                        self.date_format
                    )
                    + " - ..."
                )
            else:
                self.button.text = self.placeholder

    def _set_date(self, date):
        """Set selected date (single mode)"""
        self._selected_timestamp = date.timestamp()
        self.popover.dismiss()
        self.dispatch("on_date_select", self.selected_date)

    def _set_range_date(self, date):
        """Set range date (range mode)"""
        if self._range_start_timestamp == 0:
            # First click - set start
            self._range_start_timestamp = date.timestamp()
            self._range_end_timestamp = 0
        elif self._range_end_timestamp == 0:
            # Second click - set end
            if date.timestamp() >= self._range_start_timestamp:
                self._range_end_timestamp = date.timestamp()
                self.popover.dismiss()
                self.dispatch("on_range_select", self.range_start, self.range_end)
            else:
                # Clicked before start, reset
                self._range_start_timestamp = date.timestamp()
                self._range_end_timestamp = 0
        else:
            # Both set, reset and start new selection
            self._range_start_timestamp = date.timestamp()
            self._range_end_timestamp = 0

    def clear_selection(self):
        """Clear current selection"""
        self._selected_timestamp = 0
        self._range_start_timestamp = 0
        self._range_end_timestamp = 0
        if hasattr(self, "button"):
            self.button.text = self.placeholder

    def update_view(self, *args):
        """Update the current view (days/months/years)"""
        self.view_container.clear_widgets()

        if self._current_view == "days":
            self.weekday_names.opacity = 1
            self.weekday_names.height = dp(32)
            view = DayViewV2(self._view_date.timestamp(), datepicker=self)
            self.navbar._date_string = self._view_date.strftime("%B %Y")
        elif self._current_view == "months":
            self.weekday_names.opacity = 0
            self.weekday_names.height = 0
            view = MonthViewV2(datepicker=self)
            self.navbar._date_string = self._view_date.strftime("%Y")
        elif self._current_view == "years":
            self.weekday_names.opacity = 0
            self.weekday_names.height = 0
            view = YearViewV2(datepicker=self, current_year=self._view_date.year)
            start_year = view.current_year - 4
            end_year = start_year + 8
            self.navbar._date_string = f"{start_year} - {end_year}"

        self.view_container.add_widget(view)

    def switch_to_next_view(self):
        """Switch to next view level"""
        if self._current_view == "days":
            self._current_view = "months"
        elif self._current_view == "months":
            self._current_view = "years"

    def change_view_date(self, delta):
        """Navigate forward/backward in current view"""
        if self._current_view == "days":
            # Change month
            if delta > 0:
                self._view_date = self._view_date.replace(day=1) + timedelta(days=32)
                self._view_date = self._view_date.replace(day=1)
            else:
                self._view_date = self._view_date.replace(day=1) - timedelta(days=1)
                self._view_date = self._view_date.replace(day=1)
        elif self._current_view == "months":
            # Change year
            self._view_date = self._view_date.replace(year=self._view_date.year + delta)
        elif self._current_view == "years":
            # Change year range
            if hasattr(self.view_container, "children") and self.view_container.children:
                self.view_container.children[0].current_year += 9 * delta

    def select_month(self, month_index):
        """Select a month and switch to days view"""
        self._view_date = self._view_date.replace(month=month_index)
        self._current_view = "days"

    def select_year(self, year):
        """Select a year and switch to months view"""
        self._view_date = self._view_date.replace(year=year)
        self._current_view = "months"

    def on_date_select(self, selected_date):
        """Event handler for date selection"""
        pass

    def on_range_select(self, start_date, end_date):
        """Event handler for range selection"""
        pass
