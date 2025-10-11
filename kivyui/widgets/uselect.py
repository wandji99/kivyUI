from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.dropdown import DropDown
from kivy.uix.behaviors import ButtonBehavior
from kivy.properties import (
    StringProperty,
    BooleanProperty,
    AliasProperty,
    NumericProperty,
    ListProperty,
    ObjectProperty,
    OptionProperty,
)
from kivy.animation import Animation
from kivy.clock import Clock
from kivyui.data.colors import colors
from kivyui.behaviors import HoverBehavior
from kivyui.icons import Icon

KV = """
<USelect>:
    orientation: 'horizontal'
    spacing: 8
    padding: [12, 8, 12, 8]
    size_hint_y: None
    height: root.select_height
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
    
    # Leading icon container
    BoxLayout:
        id: leading_container
        size_hint_x: None
        width: self.minimum_width
        spacing: 8
    
    # Text label
    Label:
        text: root.display_text
        color: root.text_color
        font_size: root.font_size
        text_size: self.width, None
        halign: 'left'
        valign: 'middle'
    
    # Trailing icons container (clear + chevron)
    BoxLayout:
        id: trailing_container
        size_hint_x: None
        width: self.minimum_width
        spacing: 4

<USelectDropDown>:
    canvas.before:
        Color:
            rgba: root.dropdown_bg_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [8]
        Color:
            rgba: root.dropdown_border_color
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, 8, 8, 8, 8, 100)
            width: 1
    size_hint_x: None
    width: root.parent_width if root.parent_width > 0 else 200
    auto_width: False

<USelectOption>:
    size_hint_y: None
    height: 40
    padding: [12, 8, 12, 8]
    spacing: 8
    canvas.before:
        Color:
            rgba: root.option_bg_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [4]
    
    # Icon container
    BoxLayout:
        id: icon_container
        size_hint_x: None
        width: self.minimum_width
    
    # Text
    Label:
        text: root.option_text
        color: root.option_text_color
        font_size: '14sp'
        text_size: self.width, None
        halign: 'left'
        valign: 'middle'
    
    # Selected indicator
    BoxLayout:
        id: selected_indicator
        size_hint_x: None
        width: self.minimum_width

<USelectContainer>:
    orientation: 'vertical'
    spacing: 4
    size_hint_y: None
    height: self.minimum_height

<USelectLabel>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    color: 1, 1, 1, 1
    font_size: '14sp'
    bold: True

<USelectError>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    color: 0.9, 0.3, 0.3, 1
    font_size: '12sp'
"""


class USelectLabel(Label):
    pass


class USelectError(Label):
    pass


class USelectContainer(BoxLayout):
    pass


class USelectOption(HoverBehavior, ButtonBehavior, BoxLayout):
    option_text = StringProperty("")
    option_value = ObjectProperty(None)
    option_icon = StringProperty("")
    option_disabled = BooleanProperty(False)
    is_selected = BooleanProperty(False)
    select_widget = ObjectProperty(None)
    option_bg_color = ListProperty([0, 0, 0, 0])
    option_text_color = ListProperty([0.9, 0.9, 0.9, 1])

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(hovered=self._update_colors)
        self.bind(option_disabled=self._update_colors)
        self.bind(is_selected=self._update_colors)
        Clock.schedule_once(self._setup_ui, 0)
        self._update_colors()

    def _setup_ui(self, dt):
        """Setup icons and indicators"""
        # Add option icon if provided
        if self.option_icon:
            icon_container = self.ids.icon_container
            icon = Icon(
                self.option_icon,
                size=16,
                color=self.option_text_color
            )
            icon_container.add_widget(icon)
        
        # Add selected indicator
        if self.is_selected:
            indicator_container = self.ids.selected_indicator
            color_data = colors.get(self.select_widget.color if self.select_widget else 'blue', colors['blue'])
            check_color = color_data.get('fill', [0.3, 0.6, 1, 1])
            check_icon = Icon(
                'check',
                size=16,
                color=check_color
            )
            indicator_container.add_widget(check_icon)

    def _update_colors(self, *args):
        """Met à jour les couleurs selon l'état"""
        if self.option_disabled:
            self.option_bg_color = [0, 0, 0, 0]
            self.option_text_color = [0.4, 0.4, 0.4, 1]
        elif self.is_selected:
            color_data = colors.get(self.select_widget.color if self.select_widget else 'blue', colors['blue'])
            base_color = color_data.get('fill', [0.3, 0.6, 1, 1])
            self.option_bg_color = [base_color[0], base_color[1], base_color[2], 0.1]
            self.option_text_color = [1, 1, 1, 1]
        elif self.hovered and not self.option_disabled:
            self.option_bg_color = [0.15, 0.15, 0.15, 1]
            self.option_text_color = [1, 1, 1, 1]
        else:
            self.option_bg_color = [0, 0, 0, 0]
            self.option_text_color = [0.9, 0.9, 0.9, 1]

    def on_release(self):
        if self.select_widget and not self.option_disabled:
            self.select_widget.select_option(self.option_value, self.option_text)


class USelectDropDown(DropDown):
    dropdown_bg_color = ListProperty([0.1, 0.1, 0.1, 1])
    dropdown_border_color = ListProperty([0.3, 0.3, 0.3, 1])
    parent_width = NumericProperty(0)


class USelect(HoverBehavior, ButtonBehavior, BoxLayout):
    # Propriétés principales
    selected_value = ObjectProperty(None, allownone=True)
    placeholder = StringProperty("Sélectionner une option")
    options = ListProperty([])
    color = StringProperty("blue")
    variant = OptionProperty("outline", options=["outline", "soft", "ghost", "none"])
    size_variant = StringProperty("medium")  # 'small', 'medium', 'large'
    disabled = BooleanProperty(False)
    loading = BooleanProperty(False)
    clearable = BooleanProperty(False)
    searchable = BooleanProperty(False)  # Pour une future implémentation
    multiple = BooleanProperty(False)  # Pour une future implémentation

    # Icônes
    leading_icon = StringProperty("")
    trailing_icon = StringProperty("chevron-down")
    placeholder_icon = StringProperty("")

    # Propriétés de style
    select_height = NumericProperty(40)
    radius_value = NumericProperty(6)
    border_width = NumericProperty(1)
    font_size = NumericProperty(14)
    show_border = BooleanProperty(True)

    # Propriétés de couleur
    background_color = ListProperty([0, 0, 0, 0])
    border_color = ListProperty([0.5, 0.5, 0.5, 1])
    text_color = ListProperty([1, 1, 1, 1])
    icon_color = ListProperty([0.7, 0.7, 0.7, 1])

    # Validation
    required = BooleanProperty(False)
    error_message = StringProperty("")
    
    # Animation
    chevron_rotation = NumericProperty(0)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(size_variant=self._update_sizes)
        self.bind(variant=self._update_colors)
        self.bind(color=self._update_colors, hovered=self._update_colors)
        self.bind(disabled=self._update_colors, selected_value=self._update_colors)
        self.bind(loading=self._update_colors)
        self.bind(options=self._update_dropdown)

        # Créer le dropdown
        self.dropdown = USelectDropDown()
        self.dropdown.bind(on_select=self._on_dropdown_select)
        self.dropdown.bind(on_dismiss=self._on_dropdown_dismiss)

        self._update_sizes()
        self._update_colors()
        Clock.schedule_once(self._setup_icons, 0)
        self._update_dropdown()

    def _update_sizes(self, *args):
        """Met à jour les tailles selon le variant"""
        size_map = {
            "small": {"height": 32, "font": 12, "radius": 4},
            "medium": {"height": 40, "font": 14, "radius": 6},
            "large": {"height": 48, "font": 16, "radius": 8},
        }

        sizes = size_map.get(self.size_variant, size_map["medium"])
        self.select_height = sizes["height"]
        self.font_size = sizes["font"]
        self.radius_value = sizes["radius"]

    def _setup_icons(self, dt):
        """Setup leading and trailing icons"""
        leading_container = self.ids.leading_container
        trailing_container = self.ids.trailing_container
        
        # Leading icon
        icon_to_show = self.leading_icon
        if not icon_to_show and self.selected_value is None and self.placeholder_icon:
            icon_to_show = self.placeholder_icon
        
        if icon_to_show:
            self.leading_icon_widget = Icon(
                icon_to_show,
                size=18,
                color=self.icon_color
            )
            leading_container.add_widget(self.leading_icon_widget)
        
        # Clear button (if clearable and has value)
        if self.clearable and self.selected_value is not None:
            self.clear_btn = Icon(
                'x',
                size=16,
                color=self.icon_color
            )
            self.clear_btn.bind(on_touch_down=self._on_clear_touch)
            trailing_container.add_widget(self.clear_btn)
        
        # Trailing icon (chevron or loading)
        if self.loading:
            # For loading, just show the icon without animation for now
            # (rotation animation requires more complex setup)
            self.trailing_icon_widget = Icon(
                'loader-2',
                size=18,
                color=self.icon_color
            )
            trailing_container.add_widget(self.trailing_icon_widget)
        else:
            self.trailing_icon_widget = Icon(
                self.trailing_icon,
                size=18,
                color=self.icon_color
            )
            trailing_container.add_widget(self.trailing_icon_widget)
    
    def _on_clear_touch(self, instance, touch):
        """Handle clear button touch"""
        if instance.collide_point(*touch.pos):
            self.clear_selection()
            return True
        return False

    def _update_colors(self, *args):
        """Met à jour les couleurs selon l'état et le variant"""
        color_data = colors.get(self.color, colors["blue"])
        base_color = color_data.get("fill", [0.3, 0.6, 1, 1])

        if self.disabled or self.loading:
            # État désactivé ou loading
            self.background_color = [0.05, 0.05, 0.05, 1] if self.variant != 'none' else [0, 0, 0, 0]
            self.border_color = [0.2, 0.2, 0.2, 1]
            self.text_color = [0.5, 0.5, 0.5, 1]
            self.icon_color = [0.4, 0.4, 0.4, 1]
            self.show_border = self.variant == 'outline'
        elif self.hovered:
            # État hover selon variant
            if self.variant == 'outline':
                self.background_color = [0.05, 0.05, 0.05, 1]
                self.border_color = base_color
                self.show_border = True
            elif self.variant == 'soft':
                self.background_color = [base_color[0], base_color[1], base_color[2], 0.15]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False
            elif self.variant == 'ghost':
                self.background_color = [0.1, 0.1, 0.1, 1]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False
            else:  # none
                self.background_color = [0.05, 0.05, 0.05, 1]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False
            
            self.text_color = [1, 1, 1, 1]
            self.icon_color = base_color
        else:
            # État normal selon variant
            if self.variant == 'outline':
                self.background_color = [0, 0, 0, 0]
                self.border_color = [0.3, 0.3, 0.3, 1]
                self.show_border = True
            elif self.variant == 'soft':
                self.background_color = [base_color[0], base_color[1], base_color[2], 0.1]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False
            elif self.variant == 'ghost':
                self.background_color = [0, 0, 0, 0]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False
            else:  # none
                self.background_color = [0, 0, 0, 0]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False
            
            if self.selected_value is not None:
                self.text_color = [1, 1, 1, 1]
            else:
                self.text_color = [0.6, 0.6, 0.6, 1]  # Placeholder
            self.icon_color = [0.6, 0.6, 0.6, 1]

    def _update_dropdown(self, *args):
        """Met à jour les options du dropdown"""
        self.dropdown.clear_widgets()

        for option in self.options:
            if isinstance(option, dict):
                text = option.get("text", str(option.get("value", "")))
                value = option.get("value", text)
                icon = option.get("icon", "")
                disabled = option.get("disabled", False)
            elif isinstance(option, (list, tuple)) and len(option) >= 2:
                text, value = option[0], option[1]
                icon = option[2] if len(option) > 2 else ""
                disabled = option[3] if len(option) > 3 else False
            else:
                text = str(option)
                value = option
                icon = ""
                disabled = False

            option_widget = USelectOption(
                option_text=text,
                option_value=value,
                option_icon=icon,
                option_disabled=disabled,
                is_selected=(value == self.selected_value),
                select_widget=self
            )
            self.dropdown.add_widget(option_widget)

    def _on_dropdown_select(self, dropdown, option_widget):
        """Callback quand une option est sélectionnée"""
        # Cette méthode est appelée par le dropdown de Kivy, pas notre logique
        pass

    def select_option(self, value, text):
        """Sélectionne une option"""
        self.selected_value = value
        self.dropdown.dismiss()
        self.validate()
        self._refresh_icons()
    
    def _refresh_icons(self):
        """Refresh icons after selection change"""
        # Clear and rebuild icons
        if hasattr(self, 'ids'):
            leading_container = self.ids.leading_container
            trailing_container = self.ids.trailing_container
            
            leading_container.clear_widgets()
            trailing_container.clear_widgets()
            
            Clock.schedule_once(lambda dt: self._setup_icons(0), 0)

    def _get_display_text(self):
        """Retourne le texte à afficher"""
        if self.selected_value is not None:
            # Trouver le texte correspondant à la valeur
            for option in self.options:
                if isinstance(option, dict):
                    if option.get("value") == self.selected_value:
                        return option.get("text", str(self.selected_value))
                elif isinstance(option, (list, tuple)) and len(option) >= 2:
                    if option[1] == self.selected_value:
                        return option[0]
                else:
                    if option == self.selected_value:
                        return str(option)
            return str(self.selected_value)
        return self.placeholder

    display_text = AliasProperty(
        _get_display_text, None, bind=["selected_value", "placeholder", "options"]
    )



    def on_release(self):
        """Ouvre le dropdown"""
        if not self.disabled and not self.loading:
            self.dropdown.parent_width = self.width
            self.dropdown.open(self)
            # Animate chevron rotation
            self._animate_chevron(180)
    
    def _on_dropdown_dismiss(self, *args):
        """Called when dropdown is dismissed"""
        self._animate_chevron(0)
    
    def _animate_chevron(self, angle):
        """Animate chevron rotation by changing the icon"""
        if hasattr(self, 'trailing_icon_widget') and not self.loading:
            # Simple approach: change icon instead of rotating
            # chevron-down (closed) vs chevron-up (open)
            if angle == 180:
                self.trailing_icon_widget.icon_name = 'chevron-up'
            else:
                self.trailing_icon_widget.icon_name = 'chevron-down'

    def validate(self):
        """Valide la sélection"""
        if self.required and self.selected_value is None:
            self.error_message = "Ce champ est requis"
            return False
        else:
            self.error_message = ""
            return True

    def clear_selection(self):
        """Efface la sélection"""
        self.selected_value = None
        self.error_message = ""
        self._refresh_icons()

    def set_options(self, options):
        """Définit les options du select"""
        self.options = options

    def get_selected_text(self):
        """Retourne le texte de l'option sélectionnée"""
        return self.display_text if self.selected_value is not None else None

    def on_enter(self, *args):
        """Effet hover"""
        from kivy.core.window import Window

        if not self.disabled:
            Window.set_system_cursor("hand")

    def on_leave(self, *args):
        """Fin effet hover"""
        from kivy.core.window import Window

        Window.set_system_cursor("arrow")


def create_select_with_label(text="", options=None, **select_kwargs):
    """Fonction utilitaire pour créer un select avec label"""
    container = USelectContainer()

    if text:
        label = USelectLabel(text=text)
        container.add_widget(label)

    select_widget = USelect(options=options or [], **select_kwargs)
    container.add_widget(select_widget)

    # Ajouter le message d'erreur
    error_label = USelectError()
    select_widget.bind(error_message=error_label.setter("text"))
    container.add_widget(error_label)

    return container, select_widget


def create_country_select(**kwargs):
    """Fonction utilitaire pour créer un select de pays"""
    countries = [
        {"text": "France", "value": "FR"},
        {"text": "Allemagne", "value": "DE"},
        {"text": "Espagne", "value": "ES"},
        {"text": "Italie", "value": "IT"},
        {"text": "Royaume-Uni", "value": "GB"},
        {"text": "États-Unis", "value": "US"},
        {"text": "Canada", "value": "CA"},
        {"text": "Japon", "value": "JP"},
        {"text": "Australie", "value": "AU"},
        {"text": "Brésil", "value": "BR"},
    ]

    return USelect(options=countries, placeholder="Sélectionner un pays", **kwargs)


Builder.load_string(KV)
