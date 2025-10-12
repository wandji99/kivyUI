"""
ULoading - Widget d'indicateur de chargement moderne
Inspiré de NuxtUI
"""
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.properties import (
    StringProperty,
    NumericProperty,
    BooleanProperty,
    ListProperty,
    AliasProperty,
)
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.graphics import Color, Ellipse, Line, Rectangle, Rotate, PushMatrix, PopMatrix

from kivyui.data.colors import colors

KV = """
<ULoadingSpinner>:
    size_hint: None, None
    size: root.spinner_size, root.spinner_size

<ULoadingDots>:
    orientation: 'horizontal'
    spacing: dp(8)
    size_hint: None, None
    size: self.minimum_width, dp(20)

<ULoadingDot>:
    size_hint: None, None
    size: dp(8), dp(8)
    canvas.before:
        Color:
            rgba: root.dot_color
        Ellipse:
            size: self.size
            pos: self.pos

<ULoadingBar>:
    size_hint_y: None
    height: dp(6)
    canvas.before:
        Color:
            rgba: root.bar_bg_color
        Rectangle:
            size: self.size
            pos: self.pos
        Color:
            rgba: root.bar_color
        Rectangle:
            size: root.bar_width if root.bar_width > 0 else dp(1), self.height
            pos: self.x, self.y

<ULoadingContent>:
    orientation: 'vertical'
    spacing: dp(12)
    size_hint_y: None
    height: self.minimum_height

<ULoadingText>:
    size_hint_y: None
    height: self.texture_size[1]
    text_size: self.width, None
    font_size: dp(14)
    color: root.text_color
    halign: 'center'
    valign: 'middle'

<ULoading>:
    orientation: 'vertical'
    spacing: 0
    padding: root.loading_padding
"""

Builder.load_string(KV)


class ULoadingSpinner(BoxLayout):
    """Spinner circulaire rotatif"""

    spinner_size = NumericProperty(40)
    spinner_color = ListProperty([0.3, 0.6, 1, 1])
    spinner_width = NumericProperty(3)
    rotation_angle = NumericProperty(0)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._animation = None
        self._color_instruction = None
        self._line_instruction = None
        self.bind(pos=self._update_spinner, size=self._update_spinner)
        self.bind(rotation_angle=self._update_spinner)
        Clock.schedule_once(lambda dt: self._start_animation(), 0.1)

    def _update_spinner(self, *args):
        """Dessine le spinner"""
        if not self.canvas:
            return
            
        self.canvas.before.clear()
        
        with self.canvas.before:
            PushMatrix()
            # Rotation autour du centre
            Rotate(angle=self.rotation_angle, origin=self.center)
            
            self._color_instruction = Color(*self.spinner_color)
            # Arc de cercle (3/4 de cercle)
            self._line_instruction = Line(
                circle=(
                    self.center_x,
                    self.center_y,
                    self.spinner_size / 2 - self.spinner_width,
                    0,
                    270,
                ),
                width=self.spinner_width,
            )
            
            PopMatrix()

    def _start_animation(self):
        """Démarre l'animation de rotation"""
        self._animation = Animation(rotation_angle=360, duration=1)
        self._animation.bind(
            on_complete=lambda *args: setattr(self, "rotation_angle", 0)
            or self._start_animation()
        )
        self._animation.start(self)

    def stop_animation(self):
        """Arrête l'animation"""
        if self._animation:
            self._animation.cancel(self)


class ULoadingDot(BoxLayout):
    """Un point du loading dots"""

    dot_color = ListProperty([0.3, 0.6, 1, 1])
    dot_scale = NumericProperty(1)


class ULoadingDots(BoxLayout):
    """Loading avec points animés"""

    dots_color = ListProperty([0.3, 0.6, 1, 1])
    dots_count = NumericProperty(3)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._dots = []
        self._animations = []
        Clock.schedule_once(lambda dt: self._create_dots(), 0.1)

    def _create_dots(self):
        """Crée les points"""
        for i in range(int(self.dots_count)):
            dot = ULoadingDot(dot_color=self.dots_color)
            self._dots.append(dot)
            self.add_widget(dot)
            # Animation avec délai
            Clock.schedule_once(lambda dt, d=dot, idx=i: self._animate_dot(d, idx), i * 0.2)

    def _animate_dot(self, dot, index):
        """anime un point"""
        anim = Animation(opacity=0.3, duration=0.4) + Animation(opacity=1, duration=0.4)
        anim.repeat = True
        anim.start(dot)
        self._animations.append(anim)

    def stop_animation(self):
        """Arrête les animations"""
        for anim in self._animations:
            anim.cancel_all(self)


class ULoadingBar(BoxLayout):
    """Barre de progression indéterminée"""

    bar_color = ListProperty([0.3, 0.6, 1, 1])
    bar_bg_color = ListProperty([0.3, 0.6, 1, 0.2])
    bar_width = NumericProperty(0)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._animation = None
        self._animation_started = False
        # Attendre que le widget ait une taille
        self.bind(size=self._on_size)

    def _on_size(self, *args):
        """Appelé quand la taille change"""
        if self.width > 0 and not self._animation_started:
            self._animation_started = True
            Clock.schedule_once(lambda dt: self._start_animation(), 0.1)

    def _start_animation(self):
        """Démarre l'animation de la barre"""
        if self.width <= 0:
            return
            
        # Animation de gauche à droite
        self._animation = (
            Animation(bar_width=0, duration=0)
            + Animation(bar_width=self.width * 0.3, duration=0.8)
            + Animation(bar_width=self.width, duration=0.4)
        )
        self._animation.repeat = True
        self._animation.start(self)

    def stop_animation(self):
        """Arrête l'animation"""
        if self._animation:
            self._animation.cancel(self)


class ULoadingText(Label):
    """Texte du loading"""

    text_color = ListProperty([1, 1, 1, 1])


class ULoadingContent(BoxLayout):
    """Contenu du loading (spinner + texte)"""

    pass


class ULoading(BoxLayout):
    """Widget de chargement moderne"""

    # Type de loading
    variant = StringProperty("spinner")  # spinner, dots, bar, pulse
    size_variant = StringProperty("md")  # xs, sm, md, lg, xl

    # Couleur
    color = StringProperty("blue")

    # Texte
    text = StringProperty("")
    show_text = BooleanProperty(True)

    # Padding
    loading_padding = ListProperty([20, 20, 20, 20])

    # Widgets internes
    _loading_widget = None
    _text_widget = None

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(variant=self._update_loading)
        self.bind(color=self._update_loading)
        self.bind(size_variant=self._update_loading)
        self.bind(text=self._update_text)
        self.bind(show_text=self._update_text)
        Clock.schedule_once(lambda dt: self._create_loading(), 0.1)

    def _create_loading(self):
        """Crée le widget de loading"""
        content = ULoadingContent()

        # Widget de loading selon le variant
        if self.variant == "spinner":
            self._loading_widget = ULoadingSpinner(
                spinner_size=self._get_spinner_size(),
                spinner_color=self._get_loading_color(),
            )
        elif self.variant == "dots":
            self._loading_widget = ULoadingDots(
                dots_color=self._get_loading_color(), dots_count=3
            )
        elif self.variant == "bar":
            self._loading_widget = ULoadingBar(
                bar_color=self._get_loading_color(),
                bar_bg_color=self._get_bar_bg_color(),
                size_hint_x=1,
            )
        else:  # pulse
            self._loading_widget = ULoadingSpinner(
                spinner_size=self._get_spinner_size(),
                spinner_color=self._get_loading_color(),
            )

        content.add_widget(self._loading_widget)

        # Texte
        if self.text and self.show_text:
            self._text_widget = ULoadingText(
                text=self.text, text_color=self._get_text_color()
            )
            content.add_widget(self._text_widget)

        self.add_widget(content)

    def _update_loading(self, *args):
        """Met à jour le loading"""
        self.clear_widgets()
        if self._loading_widget and hasattr(self._loading_widget, "stop_animation"):
            self._loading_widget.stop_animation()
        self._create_loading()

    def _update_text(self, *args):
        """Met à jour le texte"""
        if self._text_widget:
            self._text_widget.text = self.text
            self._text_widget.opacity = 1 if self.show_text else 0

    def _get_spinner_size(self):
        """Retourne la taille du spinner selon size_variant"""
        sizes = {"xs": 20, "sm": 30, "md": 40, "lg": 50, "xl": 60}
        return sizes.get(self.size_variant, 40)

    def _get_loading_color(self):
        """Retourne la couleur du loading"""
        color_data = colors.get(self.color, colors["blue"])
        return color_data.get("fill", [0.3, 0.6, 1, 1])

    def _get_bar_bg_color(self):
        """Retourne la couleur de fond de la barre"""
        color_data = colors.get(self.color, colors["blue"])
        base_color = color_data.get("fill", [0.3, 0.6, 1, 1])
        return [base_color[0], base_color[1], base_color[2], 0.2]

    def _get_text_color(self):
        """Retourne la couleur du texte"""
        return [1, 1, 1, 1]

    def stop(self):
        """Arrête l'animation"""
        if self._loading_widget and hasattr(self._loading_widget, "stop_animation"):
            self._loading_widget.stop_animation()
