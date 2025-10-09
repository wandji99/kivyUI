from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput as KivyTextInput
from kivy.properties import (
    AliasProperty, StringProperty, ListProperty, 
    BooleanProperty, NumericProperty, ObjectProperty
)
from kivy.metrics import dp
from kivyui.data.colors import colors
from kivyui.behaviors import HoverBehavior

KV = """
#:import rgba kivy.utils.rgba

<UTextInputContainer>:
    orientation: 'vertical'
    spacing: dp(4)
    size_hint_y: None
    height: self.minimum_height

<UTextInputLabel>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    color: rgba('#f1f5f9')
    font_size: dp(14)
    bold: True

<UTextInputError>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    color: rgba('#ef4444')
    font_size: dp(12)

<UTextInputHint>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    color: rgba('#94a3b8')
    font_size: dp(12)

<UTextInput>:
    orientation: 'vertical'
    size_hint_y: None
    height: root.input_height
    canvas.before:
        Color:
            rgba: root.background_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [root.radius_value]
        Color:
            rgba: root.border_color
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, root.radius_value, root.radius_value, root.radius_value, root.radius_value, 100)
            width: root.border_width
    
    BoxLayout:
        orientation: 'horizontal'
        padding: root.padding_value
        spacing: dp(8)
        
        # Leading icon
        Widget:
            size_hint_x: None
            width: dp(20) if root.leading_icon else 0
            canvas:
                Color:
                    rgba: root.icon_color if root.leading_icon else [0,0,0,0]
                Rectangle:
                    pos: self.center_x - dp(10), self.center_y - dp(10)
                    size: dp(20), dp(20)
                    source: root._leading_icon
        
        # TextInput
        TextInput:
            id: ti
            size_hint_y: None
            height: self.minimum_height
            background_color: 0, 0, 0, 0
            cursor_color: root.cursor_color
            foreground_color: root.text_color
            multiline: root.multiline
            hint_text: root.hint_text
            hint_text_color: root.hint_text_color
            disabled: root.disabled
            password: root.password
            font_size: root.font_size
            on_text: root.text = self.text
            on_focus: root._on_focus(self.focus)
        
        # Trailing icon or clear button
        Widget:
            size_hint_x: None
            width: dp(20) if (root.trailing_icon or (root.clearable and root.text)) else 0
            canvas:
                Color:
                    rgba: root.icon_color if (root.trailing_icon or (root.clearable and root.text)) else [0,0,0,0]
                Rectangle:
                    pos: self.center_x - dp(10), self.center_y - dp(10)
                    size: dp(20), dp(20)
                    source: root._trailing_icon if root.trailing_icon else root._clear_icon
"""


class UTextInputLabel(BoxLayout):
    """Label au-dessus de l'input"""
    pass


class UTextInputError(BoxLayout):
    """Message d'erreur sous l'input"""
    pass


class UTextInputHint(BoxLayout):
    """Message d'aide sous l'input"""
    pass


class UTextInputContainer(BoxLayout):
    """Container pour input avec label et messages"""
    pass


class UTextInput(HoverBehavior, BoxLayout):
    """
    Widget TextInput moderne pour Kivy, inspiré de NuxtUI
    
    Propriétés:
    - text: Texte de l'input
    - hint_text: Placeholder
    - color: Thème de couleur
    - variant: Style (outline, none)
    - size_variant: Taille (xs, sm, md, lg, xl)
    - disabled: Désactivé
    - error: État d'erreur
    - leading_icon: Icône à gauche
    - trailing_icon: Icône à droite
    - clearable: Bouton X pour effacer
    - multiline: Multiligne
    - password: Mode mot de passe
    """
    
    # Propriétés principales
    text = StringProperty('')
    hint_text = StringProperty('')
    color = StringProperty('blue')
    variant = StringProperty('outline')  # 'outline', 'none'
    size_variant = StringProperty('md')  # 'xs', 'sm', 'md', 'lg', 'xl'
    
    # États
    disabled = BooleanProperty(False)
    error = BooleanProperty(False)
    focused = BooleanProperty(False)
    
    # Icônes
    leading_icon = StringProperty('')
    trailing_icon = StringProperty('')
    clearable = BooleanProperty(False)
    
    # Options
    multiline = BooleanProperty(False)
    password = BooleanProperty(False)
    
    # Dimensions
    input_height = NumericProperty(dp(40))
    radius_value = NumericProperty(dp(8))
    border_width = NumericProperty(1)
    font_size = NumericProperty(dp(14))
    
    # Couleurs
    background_color = ListProperty([0, 0, 0, 0])
    border_color = ListProperty([0.5, 0.5, 0.5, 1])
    text_color = ListProperty([1, 1, 1, 1])
    hint_text_color = ListProperty([0.6, 0.6, 0.6, 1])
    cursor_color = ListProperty([1, 1, 1, 1])
    icon_color = ListProperty([0.6, 0.6, 0.6, 1])
    
    # Événements
    __events__ = ('on_text_validate',)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Bindings
        self.bind(size_variant=self._update_sizes)
        self.bind(color=self._update_colors)
        self.bind(variant=self._update_colors)
        self.bind(error=self._update_colors)
        self.bind(disabled=self._update_colors)
        self.bind(focused=self._update_colors)
        self.bind(hovered=self._update_colors)
        
        # Initialisation
        self._update_sizes()
        self._update_colors()
    
    def _get_leading_icon(self):
        if self.leading_icon:
            return f'kivyui/data/icons/{self.leading_icon}'
        return ''
    
    _leading_icon = AliasProperty(_get_leading_icon, None, bind=['leading_icon'])
    
    def _get_trailing_icon(self):
        if self.trailing_icon:
            return f'kivyui/data/icons/{self.trailing_icon}'
        return ''
    
    _trailing_icon = AliasProperty(_get_trailing_icon, None, bind=['trailing_icon'])
    
    def _get_clear_icon(self):
        return 'kivyui/data/icons/material-symbols--close-rounded.png'
    
    _clear_icon = AliasProperty(_get_clear_icon, None)
    
    def _get_padding_value(self):
        padding_map = {
            'xs': [dp(8), dp(4), dp(8), dp(4)],
            'sm': [dp(10), dp(6), dp(10), dp(6)],
            'md': [dp(12), dp(8), dp(12), dp(8)],
            'lg': [dp(14), dp(10), dp(14), dp(10)],
            'xl': [dp(16), dp(12), dp(16), dp(12)]
        }
        return padding_map.get(self.size_variant, padding_map['md'])
    
    padding_value = AliasProperty(_get_padding_value, None, bind=['size_variant'])
    
    def _update_sizes(self, *args):
        """Met à jour les tailles selon le variant"""
        size_map = {
            'xs': {'height': dp(32), 'font': dp(12), 'radius': dp(6)},
            'sm': {'height': dp(36), 'font': dp(13), 'radius': dp(7)},
            'md': {'height': dp(40), 'font': dp(14), 'radius': dp(8)},
            'lg': {'height': dp(44), 'font': dp(15), 'radius': dp(9)},
            'xl': {'height': dp(48), 'font': dp(16), 'radius': dp(10)}
        }
        
        sizes = size_map.get(self.size_variant, size_map['md'])
        self.input_height = sizes['height']
        self.font_size = sizes['font']
        self.radius_value = sizes['radius']
    
    def _update_colors(self, *args):
        """Met à jour les couleurs selon l'état"""
        color_data = colors.get(self.color, colors['blue'])
        
        if self.disabled:
            # État désactivé
            self.background_color = [0.1, 0.1, 0.1, 0.5]
            self.border_color = [0.3, 0.3, 0.3, 1]
            self.text_color = [0.5, 0.5, 0.5, 1]
            self.hint_text_color = [0.4, 0.4, 0.4, 1]
            self.icon_color = [0.4, 0.4, 0.4, 1]
        elif self.error:
            # État erreur
            self.background_color = [0.05, 0.05, 0.05, 1]
            self.border_color = [0.94, 0.27, 0.27, 1]  # Rouge
            self.text_color = [1, 1, 1, 1]
            self.hint_text_color = [0.6, 0.6, 0.6, 1]
            self.icon_color = [0.94, 0.27, 0.27, 1]
        elif self.focused:
            # État focus
            self.background_color = [0.05, 0.05, 0.05, 1]
            self.border_color = color_data.get('fill', [0.3, 0.6, 1, 1])
            self.text_color = [1, 1, 1, 1]
            self.hint_text_color = [0.6, 0.6, 0.6, 1]
            self.icon_color = color_data.get('fill', [0.3, 0.6, 1, 1])
            self.border_width = 2
        elif self.hovered:
            # État hover
            self.background_color = [0.05, 0.05, 0.05, 1]
            self.border_color = [0.6, 0.6, 0.6, 1]
            self.text_color = [1, 1, 1, 1]
            self.hint_text_color = [0.6, 0.6, 0.6, 1]
            self.icon_color = [0.7, 0.7, 0.7, 1]
            self.border_width = 1
        else:
            # État normal
            if self.variant == 'outline':
                self.background_color = [0, 0, 0, 0]
                self.border_color = [0.5, 0.5, 0.5, 1]
            else:  # none
                self.background_color = [0.05, 0.05, 0.05, 1]
                self.border_color = [0, 0, 0, 0]
            
            self.text_color = [1, 1, 1, 1]
            self.hint_text_color = [0.6, 0.6, 0.6, 1]
            self.icon_color = [0.6, 0.6, 0.6, 1]
            self.border_width = 1
    
    def _on_focus(self, focused):
        """Gère le changement de focus"""
        self.focused = focused
    
    def clear(self):
        """Efface le texte"""
        self.text = ''
        if hasattr(self, 'ids') and 'ti' in self.ids:
            self.ids.ti.text = ''
    
    # Événement
    def on_text_validate(self):
        """Événement déclenché lors de la validation (Enter)"""
        pass


def create_input_with_label(label_text="", error_message="", hint_message="", **input_kwargs):
    """Fonction utilitaire pour créer un input avec label et messages"""
    from kivy.uix.label import Label
    
    container = UTextInputContainer()
    
    # Label
    if label_text:
        label = Label(
            text=label_text,
            size_hint_y=None,
            height=dp(20),
            font_size=dp(14),
            bold=True,
            color=(1, 1, 1, 1)
        )
        container.add_widget(label)
    
    # Input
    text_input = UTextInput(**input_kwargs)
    container.add_widget(text_input)
    
    # Message d'erreur
    error_label = Label(
        text=error_message,
        size_hint_y=None,
        height=dp(16) if error_message else 0,
        font_size=dp(12),
        color=(0.94, 0.27, 0.27, 1)
    )
    container.add_widget(error_label)
    
    # Message d'aide
    if hint_message and not error_message:
        hint_label = Label(
            text=hint_message,
            size_hint_y=None,
            height=dp(16),
            font_size=dp(12),
            color=(0.58, 0.64, 0.72, 1)
        )
        container.add_widget(hint_label)
    
    return container, text_input


Builder.load_string(KV)
