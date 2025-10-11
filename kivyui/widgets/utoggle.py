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
    ObjectProperty,
)
from kivy.graphics import Color, RoundedRectangle, Ellipse
from kivy.animation import Animation
from kivy.clock import Clock
from kivyui.data.colors import colors
from kivyui.behaviors import HoverBehavior
from kivyui.icons import Icon

KV = """
<UToggle>:
    size_hint: None, None
    size: root.toggle_width, root.toggle_height

<UToggleLabel>:
    size_hint_y: None
    height: self.texture_size[1]
    text_size: self.width, None
    color: root.label_color
    font_size: root.label_font_size
    bold: root.label_bold

<UToggleDescription>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    color: root.description_color
    font_size: '12sp'

<UToggleContainer>:
    orientation: 'vertical'
    spacing: 4
    size_hint_y: None
    height: self.minimum_height
"""


class UToggleLabel(Label):
    label_color = ListProperty([1, 1, 1, 1])
    label_font_size = StringProperty('14sp')
    label_bold = BooleanProperty(False)


class UToggleDescription(Label):
    description_color = ListProperty([0.6, 0.6, 0.6, 1])


class UToggleContainer(BoxLayout):
    pass


class UToggle(HoverBehavior, ButtonBehavior, BoxLayout):
    """
    Toggle/Switch moderne inspiré de NuxtUI
    
    Features:
    - Icônes Lucide (check/x)
    - Labels intégrés (on/off)
    - 5 tailles (xs, sm, md, lg, xl)
    - Loading state
    - Validation
    - Événements riches
    """
    
    # Propriétés principales
    active = BooleanProperty(False)
    color = StringProperty('green')
    size_variant = StringProperty('md')  # 'xs', 'sm', 'md', 'lg', 'xl'
    disabled = BooleanProperty(False)
    loading = BooleanProperty(False)
    
    # Labels intégrés
    active_label = StringProperty('')  # Label when active
    inactive_label = StringProperty('')  # Label when inactive
    show_icons = BooleanProperty(False)  # Show check/x icons
    active_icon = StringProperty('check')  # Icon when active
    inactive_icon = StringProperty('x')  # Icon when inactive
    
    # Validation
    required = BooleanProperty(False)
    error_message = StringProperty('')
    
    # Propriétés de taille
    toggle_width = NumericProperty(50)
    toggle_height = NumericProperty(24)
    thumb_size = NumericProperty(20)
    thumb_padding = NumericProperty(2)
    
    # Propriétés de couleur
    track_color = ListProperty([0.3, 0.3, 0.3, 1])
    thumb_color = ListProperty([0.95, 0.95, 0.95, 1])
    thumb_shadow_color = ListProperty([0, 0, 0, 0.2])
    
    # Position du thumb (propriété Kivy pour permettre l'animation)
    _thumb_x_pos = NumericProperty(0)
    
    # Callbacks
    on_change = ObjectProperty(None)
    
    # Events
    __events__ = ('on_toggle_change',)
    
    def __init__(self, **kwargs):
        # Initialiser les attributs avant super().__init__
        self._thumb_anim = None
        self._initialized = False
        self._icon_widget = None
        self._label_widget = None
        
        super().__init__(**kwargs)
        
        # Bindings pour les mises à jour
        self.bind(active=self._on_active_change)
        self.bind(size_variant=self._update_sizes)
        self.bind(pos=self._update_graphics, size=self._update_graphics)
        self.bind(active=self._update_colors, color=self._update_colors)
        self.bind(hovered=self._update_colors, disabled=self._update_colors)
        self.bind(loading=self._update_colors)
        
        # IMPORTANT: Redessiner quand le thumb bouge ou les couleurs changent
        self.bind(_thumb_x_pos=self._update_graphics)
        self.bind(track_color=self._update_graphics, thumb_color=self._update_graphics)
        
        # CRUCIAL: Mettre à jour la position du thumb quand le widget est positionné
        self.bind(pos=self._on_pos_change)
        
        # Initialisation
        self._update_sizes()
        self._update_colors()
        self._update_graphics()
        Clock.schedule_once(self._setup_content, 0)
    
    def _setup_content(self, dt):
        """Setup icon or label inside toggle"""
        # Clear existing content
        self.clear_widgets()
        
        if self.loading:
            # Show loading spinner
            from kivy.uix.anchorlayout import AnchorLayout
            anchor = AnchorLayout()
            spinner = Icon('loader-2', size=int(self.thumb_size * 0.6), color=self.thumb_color)
            anchor.add_widget(spinner)
            self.add_widget(anchor)
        elif self.show_icons:
            # Show check/x icon
            from kivy.uix.anchorlayout import AnchorLayout
            anchor = AnchorLayout()
            icon_name = self.active_icon if self.active else self.inactive_icon
            self._icon_widget = Icon(icon_name, size=int(self.thumb_size * 0.6), color=self.thumb_color)
            anchor.add_widget(self._icon_widget)
            self.add_widget(anchor)
        elif self.active_label or self.inactive_label:
            # Show on/off label
            from kivy.uix.anchorlayout import AnchorLayout
            anchor = AnchorLayout()
            label_text = self.active_label if self.active else self.inactive_label
            self._label_widget = Label(
                text=label_text,
                font_size=int(self.thumb_size * 0.5),
                color=self.thumb_color,
                bold=True
            )
            anchor.add_widget(self._label_widget)
            self.add_widget(anchor)
    
    def _update_sizes(self, *args):
        """Met à jour les tailles selon le variant"""
        size_map = {
            'xs': {'width': 32, 'height': 16, 'thumb': 12, 'padding': 2},
            'sm': {'width': 40, 'height': 20, 'thumb': 16, 'padding': 2},
            'md': {'width': 50, 'height': 24, 'thumb': 20, 'padding': 2},
            'lg': {'width': 60, 'height': 28, 'thumb': 24, 'padding': 2},
            'xl': {'width': 70, 'height': 32, 'thumb': 28, 'padding': 2}
        }
        
        sizes = size_map.get(self.size_variant, size_map['md'])
        self.toggle_width = sizes['width']
        self.toggle_height = sizes['height']
        self.thumb_size = sizes['thumb']
        self.thumb_padding = sizes['padding']
        
        # Refresh content with new size
        Clock.schedule_once(self._setup_content, 0)
    
    def _on_pos_change(self, *args):
        """Appelé quand la position du widget change"""
        # Mettre à jour la position du thumb sans animation lors du premier positionnement
        if not self._initialized and self.x != 0:
            self._initialized = True
            self._update_thumb_position(animate=False)
        elif self._initialized:
            # Après initialisation, mettre à jour avec animation
            self._update_thumb_position(animate=False)
    
    def _update_thumb_position(self, *args, animate=True):
        """Met à jour la position du thumb avec animation"""
        # Ne pas calculer si le widget n'est pas encore positionné
        if self.x == 0 and not self._initialized:
            return
        
        if self.active:
            target_x = self.x + self.toggle_width - self.thumb_size - self.thumb_padding
        else:
            target_x = self.x + self.thumb_padding
        
        # Animation fluide du thumb
        if animate and self._initialized:
            if self._thumb_anim:
                self._thumb_anim.cancel(self)
            
            self._thumb_anim = Animation(
                _thumb_x_pos=target_x,
                duration=0.2,
                transition='out_cubic'
            )
            self._thumb_anim.start(self)
        else:
            # Pas d'animation (initialisation ou changement de position)
            self._thumb_x_pos = target_x
    
    def _update_colors(self, *args):
        """Met à jour les couleurs selon l'état"""
        # Couleur du track
        if self.disabled:
            self.track_color = [0.3, 0.3, 0.3, 1]
        elif self.active:
            color_data = colors.get(self.color, colors['green'])
            base_color = color_data.get('fill', [0.3, 0.8, 0.3, 1])
            if self.hovered:
                self.track_color = [min(1, base_color[0] * 1.1), 
                                   min(1, base_color[1] * 1.1), 
                                   min(1, base_color[2] * 1.1), 
                                   base_color[3]]
            else:
                self.track_color = base_color
        else:
            if self.hovered:
                self.track_color = [0.4, 0.4, 0.4, 1]
            else:
                self.track_color = [0.3, 0.3, 0.3, 1]
        
        # Couleur du thumb
        if self.disabled:
            self.thumb_color = [0.6, 0.6, 0.6, 1]
        elif self.hovered:
            self.thumb_color = [1, 1, 1, 1]
        else:
            self.thumb_color = [0.95, 0.95, 0.95, 1]
    
    def _update_graphics(self, *args):
        """Met à jour les graphiques du toggle"""
        self.canvas.before.clear()
        with self.canvas.before:
            # Track (fond)
            Color(*self.track_color)
            RoundedRectangle(
                size=(self.toggle_width, self.toggle_height),
                pos=self.pos,
                radius=[self.toggle_height/2]
            )
            
            # Thumb (bouton)
            Color(*self.thumb_color)
            # Utiliser _thumb_x_pos qui est animé
            thumb_y = self.y + (self.toggle_height - self.thumb_size) / 2
            Ellipse(
                size=(self.thumb_size, self.thumb_size),
                pos=(self._thumb_x_pos, thumb_y)
            )
    
    def _on_active_change(self, instance, value):
        """Called when active state changes"""
        old_value = not value
        
        # Update thumb position
        self._update_thumb_position()
        
        # Update content (icon/label)
        Clock.schedule_once(self._setup_content, 0)
        
        # Dispatch event
        self.dispatch('on_toggle_change', old_value, value)
        
        # Call callback if provided
        if self.on_change:
            self.on_change(old_value, value)
    
    def on_release(self):
        """Bascule l'état du toggle"""
        if not self.disabled and not self.loading:
            self.active = not self.active
            # Forcer l'animation lors du clic
            self._update_thumb_position(animate=True)
    
    def validate(self):
        """Validate the toggle"""
        if self.required and not self.active:
            self.error_message = "Ce champ est requis"
            return False
        else:
            self.error_message = ""
            return True
    
    def on_toggle_change(self, old_value, new_value):
        """Event handler for toggle change"""
        pass
    
    def on_enter(self, *args):
        """Effet hover"""
        from kivy.core.window import Window
        if not self.disabled:
            Window.set_system_cursor('hand')
    
    def on_leave(self, *args):
        """Fin effet hover"""
        from kivy.core.window import Window
        Window.set_system_cursor('arrow')


def create_toggle_with_label(text="", description="", **toggle_kwargs):
    """Fonction utilitaire pour créer un toggle avec label et description"""
    main_container = BoxLayout(orientation='vertical', spacing=4, size_hint_y=None)
    main_container.bind(minimum_height=main_container.setter('height'))
    
    # Horizontal container for toggle + label
    h_container = BoxLayout(orientation='horizontal', spacing=10, size_hint_y=None)
    h_container.bind(minimum_height=h_container.setter('height'))
    
    toggle = UToggle(**toggle_kwargs)
    h_container.add_widget(toggle)
    
    # Label and description in vertical container
    if text or description:
        text_container = BoxLayout(orientation='vertical', spacing=2, size_hint_y=None)
        text_container.bind(minimum_height=text_container.setter('height'))
        
        if text:
            label = UToggleLabel(text=text)
            text_container.add_widget(label)
        
        if description:
            desc = UToggleDescription(text=description)
            text_container.add_widget(desc)
        
        h_container.add_widget(text_container)
    
    main_container.add_widget(h_container)
    
    # Error message
    if toggle_kwargs.get('required', False):
        error_label = UToggleDescription(text='')
        error_label.description_color = [0.9, 0.3, 0.3, 1]
        toggle.bind(error_message=error_label.setter('text'))
        main_container.add_widget(error_label)
    
    return main_container, toggle


Builder.load_string(KV)