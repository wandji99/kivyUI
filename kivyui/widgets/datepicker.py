from kivy.lang import Builder
from kivy.uix.dropdown import DropDown
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.properties import StringProperty, ListProperty, NumericProperty, AliasProperty, ObjectProperty
from kivy.clock import Clock
from calendar import Calendar
from datetime import datetime
from dateutil.relativedelta import relativedelta
from functools import partial


KV = """
#:import rgba kivy.utils.rgba


<WeekDayNames>:
    padding: [10,0,10,0]
    size_hint_y: None
    height: 44
    
<DatePicker>:
    left_icon: 'material-symbols--calendar-month-rounded.png'

<Month>:
    spacing: 10
    orientation: 'vertical'
    size_hint_y: None
    height: 44*6
    padding: [10,0,10,10]
    
<Week>:
    size_hint_y: None
    height: 36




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
    size_hint_x: None
    width: self.height/8*7
    auto_width: True
"""


class NavBar(BoxLayout):
    month_object = ObjectProperty(None)
    _date_string = StringProperty("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = None
        self.height = 44
        self.spacing = 30
        self.padding = [10, 10, 10, 10]
        
        # Import local pour éviter l'import circulaire
        from kivyui.widgets.ubutton import UButton
        
        self.prev_button = UButton(
            color='sky',
            variant='ghost',
            left_icon='material-symbols--arrow-back-ios-new-rounded.png',
            size_hint_x=None,
            width=44
        )
        self.prev_button.bind(on_release=lambda x: self.change_month(-1))
        
        self.month_label = UButton(
            color='sky',
            variant='ghost',
            text=self._date_string
        )
        
        self.next_button = UButton(
            color='sky',
            variant='ghost',
            left_icon='material-symbols--arrow-forward-ios-rounded.png',
            size_hint_x=None,
            width=44
        )
        self.next_button.bind(on_release=lambda x: self.change_month(1))
        
        self.add_widget(self.prev_button)
        self.add_widget(self.month_label)
        self.add_widget(self.next_button)
        
        self.bind(_date_string=self._update_month_label)

    def _update_month_label(self, *args):
        if hasattr(self, 'month_label'):
            self.month_label.text = self._date_string

    def change_month(self, add_month=1):
        dt = datetime.fromtimestamp(self.month_object._timestamp)
        dt = dt + relativedelta(months=add_month)
        dt = int(dt.timestamp())
        self.month_object.set_month(dt)
        self._date_string = datetime.fromtimestamp(dt).strftime("%B %Y")


class Day(BoxLayout):
    text = StringProperty("")
    year = NumericProperty(0)
    month = NumericProperty(0)
    month_object = ObjectProperty(None)
    selected = NumericProperty(0)  # 0 = False, 1 = True
    is_today = NumericProperty(0)  # 0 = False, 1 = True

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Import local pour éviter l'import circulaire
        from kivyui.widgets.ubutton import UButton
        
        self.add_widget(Widget())  # Spacer gauche
        
        # Vérifier si c'est aujourd'hui
        today = datetime.now()
        if self.year == today.year and self.month == today.month and int(self.text) == today.day:
            self.is_today = 1
        
        self.button = UButton(
            color='sky',
            rounded=True,
            text=self.text,
            size_hint_x=None,
            width=36
        )
        self.button.bind(on_release=self._on_button_release)
        self.add_widget(self.button)
        
        self.add_widget(Widget())  # Spacer droite
        
        self.bind(text=self._update_button_text)
        self.bind(selected=self._update_button_color)
        self.bind(is_today=self._update_button_color)

    def _update_button_text(self, *args):
        if hasattr(self, 'button'):
            self.button.text = self.text

    def _update_button_color(self, *args):
        if hasattr(self, 'button'):
            if self.selected:
                self.button.color = 'green'
                self.button.variant = 'solid'
            elif self.is_today:
                self.button.color = 'blue'
                self.button.variant = 'outline'
            else:
                self.button.color = 'sky'
                self.button.variant = 'ghost'

    def _on_button_release(self, *args):
        self.select_date(self)
        self.selected = 1

    def select_date(self, day_button):
        self.month_object.select_date(day_button)


class EmptyDay(Widget):
    pass


class Week(BoxLayout):
    pass


class Month(BoxLayout):
    calendar = Calendar()
    datepicker = ObjectProperty(None)
    _timestamp = 0

    def __init__(self,timestamp,**kwargs):
        super().__init__(**kwargs)
        Clock.schedule_once(partial(self.set_month,timestamp))

    def set_month(self, timestamp, dt=0):
        self._timestamp = timestamp
        date = datetime.fromtimestamp(timestamp)
        cal = self.calendar.monthdatescalendar(date.year, date.month)
        self.clear_widgets()
        
        today = datetime.now()
        
        for w in cal:
            bl = Week()
            for d in w:
                if d.month == date.month:
                    day_widget = Day(
                        text=f"{d.day}", 
                        year=d.year, 
                        month=d.month, 
                        month_object=self
                    )
                    # Marquer aujourd'hui
                    if d.year == today.year and d.month == today.month and d.day == today.day:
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
        self.datepicker._set_date(day_button.year, day_button.month, int(day_button.text))


class DatePickerDropDown(DropDown):
    pass


class WeekDayNames(BoxLayout):
    def __init__(self, wn, **kwargs):
        super().__init__(**kwargs)
        for d in wn:
            self.add_widget(Label(text=d))


class DatePicker(BoxLayout):
    week_day_names = ListProperty(['L','M','M','J','V','S','D'])  # Français
    _selected_timestamp = NumericProperty(0)  # 0 = pas de sélection
    
    # Propriétés héritées de UButton pour la compatibilité
    text = StringProperty('')
    color = StringProperty('sky')
    variant = StringProperty('outline')
    left_icon = StringProperty('material-symbols--calendar-month-rounded.png')
    placeholder = StringProperty('Sélectionner une date')
    date_format = StringProperty('%-d %b, %Y')
    
    # Événements
    __events__ = ('on_date_select',)

    def get_selected_date(self):
        if self._selected_timestamp > 0:
            return datetime.fromtimestamp(self._selected_timestamp)
        return None

    selected_date = AliasProperty(get_selected_date, None, bind=['_selected_timestamp'])
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Import local pour éviter l'import circulaire
        from kivyui.widgets.ubutton import UButton
        
        # Créer le bouton principal
        self.button = UButton(
            text=self.placeholder if not self.text else self.text,
            color=self.color,
            variant=self.variant,
            left_icon=self.left_icon
        )
        self.button.bind(on_release=self._on_button_release)
        self.add_widget(self.button)
        
        # Créer le dropdown
        self.dropdown = DatePickerDropDown()
        self.dropdown.bind(on_dismiss=self._on_dropdown_dismiss)
        
        now = datetime.now().timestamp()
        self.month = Month(now, datepicker=self)
        self.navbar = NavBar(month_object=self.month)
        
        # Ne pas définir de date par défaut
        if self._selected_timestamp == 0:
            self.navbar._date_string = datetime.fromtimestamp(now).strftime("%B %Y")
        else:
            self._set_text(self._selected_timestamp)
        
        self.dropdown.add_widget(self.navbar)
        self.dropdown.add_widget(WeekDayNames(self.week_day_names))
        self.dropdown.add_widget(self.month)
        
        # Lier les propriétés au bouton
        self.bind(text=self._update_button_text)
        self.bind(color=self._update_button_color)
        self.bind(variant=self._update_button_variant)
        self.bind(left_icon=self._update_button_icon)
        self.bind(placeholder=self._update_placeholder)
    
    def _update_button_text(self, *args):
        if hasattr(self, 'button'):
            self.button.text = self.text
    
    def _update_button_color(self, *args):
        if hasattr(self, 'button'):
            self.button.color = self.color
    
    def _update_button_variant(self, *args):
        if hasattr(self, 'button'):
            self.button.variant = self.variant
    
    def _update_button_icon(self, *args):
        if hasattr(self, 'button'):
            self.button.left_icon = self.left_icon
    
    def _update_placeholder(self, *args):
        if hasattr(self, 'button') and self._selected_timestamp == 0:
            self.button.text = self.placeholder
    
    def _on_button_release(self, *args):
        """Callback quand le bouton est cliqué"""
        self.dropdown.open(self.button)
    
    def _on_dropdown_dismiss(self, *args):
        """Callback quand le dropdown se ferme"""
        pass

    def _set_text(self, timestamp):
        self.text = datetime.fromtimestamp(timestamp).strftime(self.date_format)
        self._selected_timestamp = timestamp
        if hasattr(self, 'navbar'):
            self.navbar._date_string = datetime.fromtimestamp(timestamp).strftime("%B %Y")

    def _set_date(self, year, month, day):
        timestamp = datetime(year, month, day).timestamp()
        self._set_text(timestamp)
        # Fermer le dropdown après sélection
        self.dropdown.dismiss()
        # Déclencher l'événement
        self.dispatch('on_date_select', self.selected_date)
    
    def clear_selection(self):
        """Efface la sélection de date"""
        self._selected_timestamp = 0
        self.text = ''
        if hasattr(self, 'button'):
            self.button.text = self.placeholder
    
    # Événement
    def on_date_select(self, selected_date):
        """Événement déclenché lors de la sélection d'une date"""
        pass




Builder.load_string(KV)