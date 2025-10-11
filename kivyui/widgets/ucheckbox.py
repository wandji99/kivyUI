from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.behaviors import ButtonBehavior
from kivy.properties import (
    StringProperty,
    BooleanProperty,
    AliasProperty,
    NumericProperty,
    ListProperty,
    OptionProperty,
)
from kivy.animation import Animation
from kivy.clock import Clock
from kivyui.data.colors import colors
from kivyui.behaviors import HoverBehavior
from kivyui.icons import Icon

KV = """
<UCheckbox>:
    size_hint: None, None
    size: root.checkbox_size, root.checkbox_size
    canvas.before:
        Color:
            rgba: root.background_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [root.radius_value]
        Color:
            rgba: root.border_color if root.show_border else (0, 0, 0, 0)
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, root.radius_value, root.radius_value, root.radius_value, root.radius_value, 100) if root.show_border else (0, 0, 0, 0, 0)
            width: root.border_width
    
    # Icon container (centered)
    AnchorLayout:
        anchor_x: 'center'
        anchor_y: 'center'
        BoxLayout:
            id: icon_container
            size_hint: None, None
            size: self.minimum_size
            opacity: root.icon_opacity

<UCheckboxLabel>:
    size_hint_y: None
    height: self.texture_size[1]
    text_size: self.width, None
    color: root.label_color
    font_size: root.label_font_size
    bold: root.label_bold

<UCheckboxDescription>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    color: root.description_color
    font_size: '12sp'

<UCheckboxContainer>:
    orientation: 'horizontal'
    spacing: 8
    size_hint_y: None
    height: self.minimum_height

<UCheckboxGroup>:
    orientation: 'vertical'
    spacing: 8
    size_hint_y: None
    height: self.minimum_height
"""


class UCheckboxLabel(Label):
    label_color = ListProperty([1, 1, 1, 1])
    label_font_size = StringProperty('14sp')
    label_bold = BooleanProperty(False)


class UCheckboxDescription(Label):
    description_color = ListProperty([0.6, 0.6, 0.6, 1])


class UCheckboxContainer(HoverBehavior, ButtonBehavior, BoxLayout):
    """Container cliquable pour checkbox + label"""
    
    checkbox = None
    
    def on_release(self):
        """Toggle checkbox when container is clicked"""
        if self.checkbox and not self.checkbox.disabled:
            self.checkbox.checked = not self.checkbox.checked
    
    def on_enter(self, *args):
        """Effet hover"""
        from kivy.core.window import Window
        if self.checkbox and not self.checkbox.disabled:
            Window.set_system_cursor('hand')
            self.checkbox.hovered = True
    
    def on_leave(self, *args):
        """Fin effet hover"""
        from kivy.core.window import Window
        Window.set_system_cursor('arrow')
        if self.checkbox:
            self.checkbox.hovered = False


class UCheckboxGroup(BoxLayout):
    """Groupe de checkboxes pour gérer les sélections multiples"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.checkboxes = []
    
    def add_checkbox(self, checkbox):
        """Ajoute une checkbox au groupe"""
        self.checkboxes.append(checkbox)
        checkbox.group = self
    
    def get_checked_values(self):
        """Retourne la liste des valeurs cochées"""
        return [cb.value for cb in self.checkboxes if cb.checked]
    
    def set_checked_values(self, values):
        """Coche les checkboxes correspondant aux valeurs"""
        for cb in self.checkboxes:
            cb.checked = cb.value in values
    
    def check_all(self):
        """Coche toutes les checkboxes"""
        for cb in self.checkboxes:
            cb.checked = True
    
    def uncheck_all(self):
        """Décoche toutes les checkboxes"""
        for cb in self.checkboxes:
            cb.checked = False


class UCheckbox(HoverBehavior, ButtonBehavior, BoxLayout):
    # Propriétés principales
    checked = BooleanProperty(False)
    indeterminate = BooleanProperty(False)  # État "partiellement coché"
    color = StringProperty('blue')
    size_variant = StringProperty('medium')  # 'small', 'medium', 'large'
    disabled = BooleanProperty(False)
    value = StringProperty('')  # Valeur associée à la checkbox
    
    # Icônes personnalisables
    check_icon = StringProperty('check')
    indeterminate_icon = StringProperty('minus')
    
    # Propriétés de style
    checkbox_size = NumericProperty(20)
    radius_value = NumericProperty(4)
    border_width = NumericProperty(2)
    show_border = BooleanProperty(True)
    
    # Animation
    icon_opacity = NumericProperty(0)
    
    # Propriétés de couleur
    background_color = ListProperty([0, 0, 0, 0])
    border_color = ListProperty([0.5, 0.5, 0.5, 1])
    check_color = ListProperty([1, 1, 1, 1])
    
    # Validation
    required = BooleanProperty(False)
    error_message = StringProperty('')
    
    # Groupe (optionnel)
    group = None
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(checked=self._on_checked_change)
        self.bind(indeterminate=self._on_indeterminate_change)
        self.bind(size_variant=self._update_sizes)
        self.bind(color=self._update_colors)
        self.bind(hovered=self._update_colors, disabled=self._update_colors)
        
        self._update_sizes()
        self._update_colors()
        Clock.schedule_once(self._setup_icon, 0)
    
    def _update_sizes(self, *args):
        """Met à jour les tailles selon le variant"""
        size_map = {
            'small': {'size': 16, 'radius': 3, 'border': 1.5, 'font': 12},
            'medium': {'size': 20, 'radius': 4, 'border': 2, 'font': 14},
            'large': {'size': 24, 'radius': 5, 'border': 2, 'font': 16}
        }
        
        sizes = size_map.get(self.size_variant, size_map['medium'])
        self.checkbox_size = sizes['size']
        self.radius_value = sizes['radius']
        self.border_width = sizes['border']
        self.check_font_size = sizes['font']
    
    def _setup_icon(self, dt):
        """Setup the check/indeterminate icon"""
        icon_container = self.ids.icon_container
        icon_container.clear_widgets()
        
        # Determine which icon to show
        if self.indeterminate:
            icon_name = self.indeterminate_icon
        elif self.checked:
            icon_name = self.check_icon
        else:
            return  # No icon when unchecked
        
        # Create icon
        icon_size = int(self.checkbox_size * 0.6)
        self.check_icon_widget = Icon(
            icon_name,
            size=icon_size,
            color=self.check_color
        )
        icon_container.add_widget(self.check_icon_widget)
    
    def _on_checked_change(self, *args):
        """Handle checked state change"""
        if self.checked:
            self.indeterminate = False  # Clear indeterminate when checked
        self._update_colors()
        self._animate_icon()
        Clock.schedule_once(self._setup_icon, 0)
    
    def _on_indeterminate_change(self, *args):
        """Handle indeterminate state change"""
        if self.indeterminate:
            self.checked = False  # Clear checked when indeterminate
        self._update_colors()
        self._animate_icon()
        Clock.schedule_once(self._setup_icon, 0)
    
    def _animate_icon(self):
        """Animate icon appearance/disappearance"""
        if self.checked or self.indeterminate:
            # Fade in
            anim = Animation(icon_opacity=1, duration=0.15, t='out_cubic')
        else:
            # Fade out
            anim = Animation(icon_opacity=0, duration=0.15, t='in_cubic')
        anim.start(self)

    def _update_colors(self, *args):
        """Met à jour les couleurs selon l'état"""
        color_data = colors.get(self.color, colors['blue'])
        base_color = color_data.get('fill', [0.3, 0.6, 1, 1])
        
        if self.disabled:
            # État désactivé
            if self.checked or self.indeterminate:
                self.background_color = [0.15, 0.15, 0.15, 1]
                self.border_color = [0.15, 0.15, 0.15, 1]
            else:
                self.background_color = [0, 0, 0, 0]
                self.border_color = [0.2, 0.2, 0.2, 1]
            self.check_color = [0.4, 0.4, 0.4, 1]
            self.show_border = True
        elif self.checked or self.indeterminate:
            # État coché ou indeterminate
            if self.hovered:
                # Plus lumineux au hover
                self.background_color = [
                    min(1, base_color[0] * 1.15),
                    min(1, base_color[1] * 1.15),
                    min(1, base_color[2] * 1.15),
                    base_color[3]
                ]
            else:
                self.background_color = base_color
            self.border_color = self.background_color
            self.check_color = color_data.get('font', [1, 1, 1, 1])
            self.show_border = True
        else:
            # État non coché
            self.background_color = [0, 0, 0, 0]  # Transparent
            if self.hovered:
                self.border_color = base_color
            else:
                self.border_color = [0.3, 0.3, 0.3, 1]  # Gris neutre
            self.check_color = [1, 1, 1, 1]
            self.show_border = True
        
        # Update icon color if it exists
        if hasattr(self, 'check_icon_widget'):
            self.check_icon_widget.icon_color = self.check_color
    
    def on_release(self):
        """Bascule l'état de la checkbox"""
        if not self.disabled:
            if self.indeterminate:
                # From indeterminate to checked
                self.indeterminate = False
                self.checked = True
            else:
                # Toggle checked
                self.checked = not self.checked
    
    def validate(self):
        """Validate the checkbox"""
        if self.required and not self.checked:
            self.error_message = "Ce champ est requis"
            return False
        else:
            self.error_message = ""
            return True
    
    def on_enter(self, *args):
        """Effet hover"""
        from kivy.core.window import Window
        if not self.disabled:
            Window.set_system_cursor('hand')
    
    def on_leave(self, *args):
        """Fin effet hover"""
        from kivy.core.window import Window
        Window.set_system_cursor('arrow')


def create_checkbox_with_label(text="", description="", value="", **checkbox_kwargs):
    """Fonction utilitaire pour créer une checkbox avec label et description"""
    main_container = BoxLayout(orientation='vertical', spacing=4, size_hint_y=None)
    main_container.bind(minimum_height=main_container.setter('height'))
    
    # Container horizontal pour checkbox + label
    container = UCheckboxContainer()
    
    checkbox = UCheckbox(value=value or text, **checkbox_kwargs)
    container.checkbox = checkbox
    container.add_widget(checkbox)
    
    # Label et description dans un container vertical
    if text or description:
        text_container = BoxLayout(orientation='vertical', spacing=2, size_hint_y=None)
        text_container.bind(minimum_height=text_container.setter('height'))
        
        if text:
            label = UCheckboxLabel(text=text)
            text_container.add_widget(label)
        
        if description:
            desc = UCheckboxDescription(text=description)
            text_container.add_widget(desc)
        
        container.add_widget(text_container)
    
    main_container.add_widget(container)
    
    # Error message
    if checkbox_kwargs.get('required', False):
        error_label = UCheckboxDescription(text='')
        error_label.description_color = [0.9, 0.3, 0.3, 1]
        checkbox.bind(error_message=error_label.setter('text'))
        main_container.add_widget(error_label)
    
    return main_container, checkbox


def create_checkbox_group(items, **checkbox_kwargs):
    """Fonction utilitaire pour créer un groupe de checkboxes"""
    group = UCheckboxGroup()
    checkboxes = []
    
    for item in items:
        if isinstance(item, str):
            text = item
            value = item
            description = ''
        elif isinstance(item, dict):
            text = item.get('text', '')
            value = item.get('value', text)
            description = item.get('description', '')
        else:
            text = str(item)
            value = str(item)
            description = ''
        
        container, checkbox = create_checkbox_with_label(
            text=text,
            description=description,
            value=value,
            **checkbox_kwargs
        )
        
        group.add_widget(container)
        group.add_checkbox(checkbox)
        checkboxes.append(checkbox)
    
    return group, checkboxes


Builder.load_string(KV)