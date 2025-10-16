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
    ObjectProperty,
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
        # Ring/Focus effect
        Color:
            rgba: root.ring_color
        RoundedRectangle:
            size: (self.width + root.ring_width * 2, self.height + root.ring_width * 2)
            pos: (self.x - root.ring_width, self.y - root.ring_width)
            radius: [root.radius_value + root.ring_width]
        
        # Background
        Color:
            rgba: root.background_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [root.radius_value]
        
        # Border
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

<UCheckboxHelp>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    color: root.help_color
    font_size: '11sp'
    italic: True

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


class UCheckboxHelp(Label):
    help_color = ListProperty([0.5, 0.5, 0.5, 1])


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
    color = StringProperty('primary')
    variant = StringProperty('solid')  # 'solid', 'outline', 'soft', 'ghost'
    size_variant = StringProperty('md')  # 'xs', 'sm', 'md', 'lg', 'xl'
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
    
    # Ring/Focus effect
    ring_width = NumericProperty(0)
    ring_color = ListProperty([0, 0, 0, 0])
    
    # Animation
    icon_opacity = NumericProperty(0)
    scale = NumericProperty(1.0)
    
    # Propriétés de couleur
    background_color = ListProperty([0, 0, 0, 0])
    border_color = ListProperty([0.5, 0.5, 0.5, 1])
    check_color = ListProperty([1, 1, 1, 1])
    
    # Validation
    required = BooleanProperty(False)
    error_message = StringProperty('')
    
    # Callbacks
    on_change = ObjectProperty(None, allownone=True)
    
    # Groupe (optionnel)
    group = None
    
    def __init__(self, **kwargs):
        # Extract callback before super().__init__
        self.on_change = kwargs.pop('on_change', None)
        
        super().__init__(**kwargs)
        self.bind(checked=self._on_checked_change)
        self.bind(indeterminate=self._on_indeterminate_change)
        self.bind(size_variant=self._update_sizes)
        self.bind(color=self._update_colors)
        self.bind(variant=self._update_colors)
        self.bind(hovered=self._update_colors, disabled=self._update_colors)
        
        self._update_sizes()
        self._update_colors()
        Clock.schedule_once(self._setup_icon, 0)
    
    def _update_sizes(self, *args):
        """Met à jour les tailles selon le variant"""
        size_map = {
            'xs': {'size': 14, 'radius': 2, 'border': 1.5, 'font': 10},
            'sm': {'size': 16, 'radius': 3, 'border': 1.5, 'font': 12},
            'md': {'size': 20, 'radius': 4, 'border': 2, 'font': 14},
            'lg': {'size': 24, 'radius': 5, 'border': 2, 'font': 16},
            'xl': {'size': 28, 'radius': 6, 'border': 2.5, 'font': 18}
        }
        
        # Backward compatibility
        if self.size_variant == 'small':
            self.size_variant = 'sm'
        elif self.size_variant == 'medium':
            self.size_variant = 'md'
        elif self.size_variant == 'large':
            self.size_variant = 'lg'
        
        sizes = size_map.get(self.size_variant, size_map['md'])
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
        
        # Call on_change callback
        if self.on_change and callable(self.on_change):
            self.on_change(self, self.checked)
    
    def _on_indeterminate_change(self, *args):
        """Handle indeterminate state change"""
        if self.indeterminate:
            self.checked = False  # Clear checked when indeterminate
        self._update_colors()
        self._animate_icon()
        Clock.schedule_once(self._setup_icon, 0)
    
    def _animate_icon(self):
        """Animate icon appearance/disappearance with scale effect"""
        if self.checked or self.indeterminate:
            # Scale + fade in
            anim = Animation(icon_opacity=1, scale=1.0, duration=0.2, t='out_back')
        else:
            # Scale + fade out
            anim = Animation(icon_opacity=0, scale=0.8, duration=0.15, t='in_cubic')
        anim.start(self)

    def _update_colors(self, *args):
        """Met à jour les couleurs selon l'état et le variant"""
        # Map color aliases
        color_name = self.color
        if color_name == 'primary':
            color_name = 'blue'
        elif color_name == 'success':
            color_name = 'green'
        elif color_name == 'warning':
            color_name = 'orange'
        elif color_name == 'error':
            color_name = 'red'
        
        color_data = colors.get(color_name, colors['blue'])
        base_color = color_data.get('fill', [0.3, 0.6, 1, 1])
        
        # Reset ring
        self.ring_width = 0
        self.ring_color = [0, 0, 0, 0]
        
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
            if self.variant == 'solid':
                self.background_color = base_color
                self.border_color = base_color
                self.check_color = color_data.get('font', [1, 1, 1, 1])
                self.show_border = True
                
                if self.hovered:
                    # Ring effect on hover
                    self.ring_width = 2
                    self.ring_color = [base_color[0], base_color[1], base_color[2], 0.3]
                    # Slightly brighter
                    self.background_color = [
                        min(1, base_color[0] * 1.1),
                        min(1, base_color[1] * 1.1),
                        min(1, base_color[2] * 1.1),
                        base_color[3]
                    ]
                    
            elif self.variant == 'outline':
                self.background_color = [0, 0, 0, 0]
                self.border_color = base_color
                self.check_color = base_color
                self.show_border = True
                
                if self.hovered:
                    self.ring_width = 2
                    self.ring_color = [base_color[0], base_color[1], base_color[2], 0.2]
                    self.background_color = [base_color[0], base_color[1], base_color[2], 0.1]
                    
            elif self.variant == 'soft':
                self.background_color = [base_color[0], base_color[1], base_color[2], 0.15]
                self.border_color = [base_color[0], base_color[1], base_color[2], 0.3]
                self.check_color = base_color
                self.show_border = True
                
                if self.hovered:
                    self.ring_width = 2
                    self.ring_color = [base_color[0], base_color[1], base_color[2], 0.2]
                    self.background_color = [base_color[0], base_color[1], base_color[2], 0.25]
                    
            else:  # ghost
                self.background_color = [0, 0, 0, 0]
                self.border_color = [0, 0, 0, 0]
                self.check_color = base_color
                self.show_border = False
                
                if self.hovered:
                    self.background_color = [base_color[0], base_color[1], base_color[2], 0.1]
        else:
            # État non coché
            if self.variant == 'ghost':
                self.background_color = [0, 0, 0, 0]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False
                
                if self.hovered:
                    self.background_color = [0.2, 0.2, 0.2, 0.1]
                    self.border_color = [0.3, 0.3, 0.3, 0.5]
                    self.show_border = True
            else:
                self.background_color = [0, 0, 0, 0]
                if self.hovered:
                    self.border_color = base_color
                    self.ring_width = 2
                    self.ring_color = [base_color[0], base_color[1], base_color[2], 0.15]
                else:
                    self.border_color = [0.3, 0.3, 0.3, 1]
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


def create_checkbox_with_label(text="", description="", help_text="", value="", **checkbox_kwargs):
    """Fonction utilitaire pour créer une checkbox avec label, description et help text
    
    Args:
        text: Label principal
        description: Description sous le label
        help_text: Texte d'aide en italique (nouveau)
        value: Valeur associée
        **checkbox_kwargs: Arguments pour UCheckbox
    
    Returns:
        tuple: (container, checkbox)
    """
    main_container = BoxLayout(orientation='vertical', spacing=4, size_hint_y=None)
    main_container.bind(minimum_height=main_container.setter('height'))
    
    # Container horizontal pour checkbox + label
    container = UCheckboxContainer()
    
    checkbox = UCheckbox(value=value or text, **checkbox_kwargs)
    container.checkbox = checkbox
    container.add_widget(checkbox)
    
    # Label et description dans un container vertical
    if text or description or help_text:
        text_container = BoxLayout(orientation='vertical', spacing=2, size_hint_y=None)
        text_container.bind(minimum_height=text_container.setter('height'))
        
        if text:
            label = UCheckboxLabel(text=text)
            text_container.add_widget(label)
        
        if description:
            desc = UCheckboxDescription(text=description)
            text_container.add_widget(desc)
        
        if help_text:
            help_label = UCheckboxHelp(text=help_text)
            text_container.add_widget(help_label)
        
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