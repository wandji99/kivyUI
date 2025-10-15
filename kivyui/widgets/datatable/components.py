"""
Composants réutilisables pour UDataTable
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.behaviors import ButtonBehavior
from kivy.properties import (
    ListProperty,
    StringProperty,
    NumericProperty,
    BooleanProperty,
    ObjectProperty,
    DictProperty,
)
from kivy.metrics import dp
from kivy.animation import Animation
from kivy.core.window import Window
from kivyui.behaviors import HoverBehavior


class SelectCheckbox(HoverBehavior, ButtonBehavior, Label):
    """Checkbox pour sélection de lignes avec animations"""
    
    checked = BooleanProperty(False)
    bg_color = ListProperty([0.3, 0.6, 0.95, 1])  # Bleu moderne
    check_color = ListProperty([0.3, 0.6, 0.95, 1])
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(checked=self._update_color)
    
    def _update_color(self, *args):
        """Met à jour la couleur selon l'état"""
        if self.checked:
            self.bg_color = [0.3, 0.6, 0.95, 1]
        else:
            self.bg_color = [0.8, 0.82, 0.85, 1]
    
    def on_enter(self, *args):
        """Effet hover"""
        if not self.checked:
            anim = Animation(bg_color=[0.5, 0.7, 0.95, 1], duration=0.15)
            anim.start(self)
        Window.set_system_cursor('hand')
    
    def on_leave(self, *args):
        """Fin effet hover"""
        if not self.checked:
            anim = Animation(bg_color=[0.8, 0.82, 0.85, 1], duration=0.15)
            anim.start(self)
        Window.set_system_cursor('arrow')


class DataTableActionButton(HoverBehavior, ButtonBehavior, Label):
    """Bouton d'action sur une ligne du tableau"""
    
    bg_color = ListProperty([0, 0, 0, 0])  # Transparent par défaut
    action_name = StringProperty('')
    
    def on_enter(self, *args):
        """Effet hover"""
        anim = Animation(bg_color=[0.94, 0.95, 0.97, 1], duration=0.15)
        anim.start(self)
        self.color = [0.3, 0.6, 0.95, 1]
        Window.set_system_cursor('hand')
    
    def on_leave(self, *args):
        """Fin effet hover"""
        anim = Animation(bg_color=[0, 0, 0, 0], duration=0.15)
        anim.start(self)
        self.color = [0.4, 0.4, 0.45, 1]
        Window.set_system_cursor('arrow')


class DataTableCell(Label):
    """Cellule individuelle du tableau"""

    align = StringProperty("left")
    is_header = BooleanProperty(False)
    column_width = NumericProperty(dp(120))

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint_x = None
        self.width = self.column_width
        self.bind(column_width=self._update_width)

    def _update_width(self, *args):
        """Met à jour la largeur"""
        self.width = self.column_width


class DataTableHeaderCell(HoverBehavior, ButtonBehavior, Label):
    """Cellule d'en-tête cliquable avec hover et tri"""

    align = StringProperty("left")
    column_width = NumericProperty(dp(120))
    cell_color = ListProperty([0.96, 0.97, 0.98, 1])  # Gris très clair
    sort_indicator = StringProperty("")  # '', '↑', '↓'
    base_text = StringProperty("")

    def __init__(self, **kwargs):
        self.base_text = kwargs.get('text', '')
        super().__init__(**kwargs)
        self.size_hint_x = None
        self.width = self.column_width
        self.bind(column_width=self._update_width)
        self.bind(sort_indicator=self._update_text)
        Window.set_system_cursor('arrow')

    def _update_width(self, *args):
        """Met à jour la largeur"""
        self.width = self.column_width

    def _update_text(self, *args):
        """Ajoute l'indicateur de tri au texte"""
        if self.sort_indicator:
            self.text = f"{self.base_text} {self.sort_indicator}"
        else:
            self.text = self.base_text

    def on_enter(self, *args):
        """Effet hover"""
        anim = Animation(cell_color=[0.92, 0.94, 0.96, 1], duration=0.15)
        anim.start(self)
        Window.set_system_cursor('hand')

    def on_leave(self, *args):
        """Fin effet hover"""
        anim = Animation(cell_color=[0.96, 0.97, 0.98, 1], duration=0.15)
        anim.start(self)
        Window.set_system_cursor('arrow')


class DataTableRow(HoverBehavior, ButtonBehavior, BoxLayout):
    """Ligne du tableau avec hover et sélection"""

    selected = BooleanProperty(False)
    row_data = DictProperty({})
    table = ObjectProperty(None)
    row_index = NumericProperty(-1)
    is_striped = BooleanProperty(False)
    row_color = ListProperty([1, 1, 1, 1])  # Blanc

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(selected=self._update_color)
        self.bind(hovered=self._update_color)
        self.bind(is_striped=self._update_color)
        self._update_color()

    def _update_color(self, *args):
        """Met à jour la couleur selon l'état avec animation"""
        target_color = None
        
        if self.selected:
            target_color = [0.93, 0.95, 0.99, 1]  # Bleu très clair
        elif self.hovered:
            target_color = [0.97, 0.98, 0.99, 1]  # Gris très clair
        elif self.is_striped:
            target_color = [0.98, 0.99, 0.99, 1]  # Presque blanc
        else:
            target_color = [1, 1, 1, 1]  # Blanc
        
        if target_color:
            anim = Animation(row_color=target_color, duration=0.15)
            anim.start(self)

    def on_enter(self, *args):
        """Effet hover"""
        super().on_enter(*args)
        if self.table and self.table.selectable:
            Window.set_system_cursor('hand')

    def on_leave(self, *args):
        """Fin effet hover"""
        super().on_leave(*args)
        Window.set_system_cursor('arrow')

    def on_release(self):
        """Gère le clic sur la ligne"""
        if self.table and self.table.selectable:
            self.table._select_row(self.row_index)


class DataTableHeader(BoxLayout):
    """En-tête du tableau"""
    pass


class PaginationButton(HoverBehavior, ButtonBehavior, Label):
    """Bouton de pagination avec états"""
    
    bg_color = ListProperty([1, 1, 1, 1])
    is_active = BooleanProperty(False)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(is_active=self._update_color)
        self._update_color()
    
    def _update_color(self, *args):
        """Met à jour la couleur selon l'état"""
        if self.is_active:
            self.bg_color = [0.3, 0.6, 0.95, 1]  # Bleu actif
            self.color = [1, 1, 1, 1]  # Texte blanc
        else:
            self.bg_color = [1, 1, 1, 1]  # Blanc
            self.color = [0.3, 0.3, 0.35, 1]  # Texte gris
    
    def on_enter(self, *args):
        """Effet hover"""
        if not self.is_active:
            anim = Animation(bg_color=[0.95, 0.96, 0.98, 1], duration=0.15)
            anim.start(self)
        Window.set_system_cursor('hand')
    
    def on_leave(self, *args):
        """Fin effet hover"""
        if not self.is_active:
            anim = Animation(bg_color=[1, 1, 1, 1], duration=0.15)
            anim.start(self)
        Window.set_system_cursor('arrow')
