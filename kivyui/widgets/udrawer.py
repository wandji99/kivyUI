from kivy.uix.modalview import ModalView
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import (
    StringProperty,
    NumericProperty,
    ObjectProperty,
    BooleanProperty,
    ListProperty,
)
from kivy.lang import Builder
from kivy.animation import Animation
from kivy.metrics import dp
from kivy.uix.label import Label
from kivy.core.window import Window

from kivyui.widgets.ubutton import UButton
from kivyui.data.colors import colors

KV = """
<UDrawerContent>:
    orientation: 'vertical'
    padding: 0
    spacing: 0
    background_color: 0.1, 0.1, 0.1, 1
    canvas.before:
        Color:
            rgba: self.background_color
        Rectangle:
            pos: self.pos
            size: self.size

<UDrawerHeader>:
    orientation: 'horizontal'
    size_hint_y: None
    height: dp(60)
    padding: dp(16)
    spacing: dp(12)
    canvas.after:
        Color:
            rgba: root.divider_color
        Rectangle:
            pos: self.x, self.y
            size: self.width, dp(1)

<UDrawerHeaderIcon>:
    size_hint_x: None
    width: dp(24)
    text: root.icon_text
    font_name: root.icon_font_name
    font_size: dp(20)
    color: root.icon_color
    halign: 'center'
    valign: 'middle'

<UDrawerHeaderContent>:
    orientation: 'vertical'
    spacing: dp(4)

<UDrawerTitle>:
    size_hint_y: None
    height: self.texture_size[1]
    text_size: self.width, None
    font_size: dp(18)
    bold: True
    color: root.title_color
    halign: 'left'
    valign: 'middle'

<UDrawerDescription>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    font_size: dp(14)
    color: root.description_color
    halign: 'left'
    valign: 'middle'

<UDrawerBody>:
    orientation: 'vertical'
    padding: dp(16)
    spacing: dp(16)
    size_hint_y: None
    height: self.minimum_height

<UDrawerFooter>:
    orientation: 'horizontal'
    size_hint_y: None
    height: self.minimum_height if self.children else 0
    padding: dp(16)
    spacing: dp(8)
    canvas.before:
        Color:
            rgba: root.divider_color
        Rectangle:
            pos: self.x, self.y + self.height - dp(1)
            size: self.width, dp(1)

<UDrawer>:
    background_color: root.backdrop_color

    UDrawerContent:
        id: content
        size_hint: None, 1
        pos_hint: {'x': -1, 'y': 0}
        background_color: root.drawer_background_color
"""

Builder.load_string(KV)


class UDrawerContent(BoxLayout):
    """Contenu principal du drawer"""
    pass


class UDrawerHeaderIcon(Label):
    """Icône dans le header"""
    icon_text = StringProperty("")
    icon_color = ListProperty([1, 1, 1, 1])
    icon_font_name = StringProperty("Roboto")


class UDrawerHeaderContent(BoxLayout):
    """Contenu du header (titre + description)"""
    pass


class UDrawerTitle(Label):
    """Titre du drawer"""
    title_color = ListProperty([1, 1, 1, 1])


class UDrawerDescription(Label):
    """Description du drawer"""
    description_color = ListProperty([0.7, 0.7, 0.7, 1])


class UDrawerHeader(BoxLayout):
    """Header du drawer"""
    divider_color = ListProperty([0.3, 0.3, 0.3, 0.3])


class UDrawerBody(BoxLayout):
    """Body du drawer (scrollable)"""
    pass


class UDrawerFooter(BoxLayout):
    """Footer du drawer"""
    divider_color = ListProperty([0.3, 0.3, 0.3, 0.3])


class UDrawer(ModalView):
    # Position et taille
    side = StringProperty("right")  # left, right, top, bottom
    width_ratio = NumericProperty(0.3)  # Pour left/right
    height_ratio = NumericProperty(1)  # Pour top/bottom
    duration = NumericProperty(0.2)

    # Header
    title = StringProperty("")
    description = StringProperty("")
    icon = StringProperty("")  # Icône Lucide
    show_close_button = BooleanProperty(True)

    # Couleurs et style
    color = StringProperty("stone")
    backdrop_opacity = NumericProperty(0.5)
    drawer_background_color = ListProperty([0.1, 0.1, 0.1, 1])

    # Comportement
    close_on_backdrop = BooleanProperty(True)
    close_on_escape = BooleanProperty(True)

    # Callbacks
    on_open_callback = ObjectProperty(None, allownone=True)
    on_close_callback = ObjectProperty(None, allownone=True)
    on_dismiss_callback = ObjectProperty(None, allownone=True)

    # Widgets internes
    _header_widget = ObjectProperty(None, allownone=True)
    _body_widget = ObjectProperty(None, allownone=True)
    _footer_widget = ObjectProperty(None, allownone=True)
    _keyboard = ObjectProperty(None, allownone=True)

    def __init__(self, **kwargs):
        # Extraire les callbacks avant super().__init__
        self.on_open_callback = kwargs.pop("on_open", None)
        self.on_close_callback = kwargs.pop("on_close", None)
        self.on_dismiss_callback = kwargs.pop("on_dismiss", None)

        super().__init__(**kwargs)

        self.bind(side=self._update_anchors)
        self.bind(color=self._update_colors)
        self.bind(backdrop_opacity=self._update_backdrop)

        self._update_anchors()
        self._update_colors()
        self._update_backdrop()
        self._create_structure()

    def _create_structure(self):
        """Crée la structure du drawer"""
        content = self.ids.content

        # Header
        if self.title or self.description or self.icon or self.show_close_button:
            self._header_widget = self._create_header()
            content.add_widget(self._header_widget)

        # Body (scrollable)
        from kivy.uix.scrollview import ScrollView

        scroll = ScrollView(bar_width=dp(4), scroll_type=["bars"])
        self._body_widget = UDrawerBody()
        scroll.add_widget(self._body_widget)
        content.add_widget(scroll)

        # Footer (sera ajouté si nécessaire)

    def _create_header(self):
        """Crée le header du drawer"""
        header = UDrawerHeader()

        # Icône
        if self.icon:
            icon_widget = UDrawerHeaderIcon()
            icon_widget.icon_text = self._get_icon_text()
            icon_widget.icon_color = self._get_icon_color()
            try:
                from kivyui.icons import IconFont

                IconFont.load()
                icon_widget.icon_font_name = "LucideIcons"
            except:
                icon_widget.icon_font_name = "Roboto"
            header.add_widget(icon_widget)

        # Contenu (titre + description)
        if self.title or self.description:
            content = UDrawerHeaderContent()

            if self.title:
                title_label = UDrawerTitle(text=self.title)
                title_label.title_color = self._get_title_color()
                content.add_widget(title_label)

            if self.description:
                desc_label = UDrawerDescription(text=self.description)
                desc_label.description_color = self._get_description_color()
                content.add_widget(desc_label)

            header.add_widget(content)

        # Bouton de fermeture
        if self.show_close_button:
            close_btn = UButton(
                variant="ghost",
                text="×",
                on_release=lambda btn: self.dismiss(),
                size_hint=(None, None),
                size=(dp(40), dp(40)),
            )
            header.add_widget(close_btn)

        return header

    def add_content(self, widget):
        """Ajoute un widget au body du drawer"""
        if self._body_widget:
            self._body_widget.add_widget(widget)

    def add_footer(self, widget):
        """Ajoute un widget au footer du drawer"""
        if not self._footer_widget:
            self._footer_widget = UDrawerFooter()
            self.ids.content.add_widget(self._footer_widget)
        self._footer_widget.add_widget(widget)

    def _get_icon_text(self):
        """Retourne le texte de l'icône"""
        if not self.icon:
            return ""

        try:
            from kivyui.icons import icon

            return icon(self.icon)
        except:
            return self.icon

    def _get_icon_color(self):
        """Retourne la couleur de l'icône"""
        color_data = colors.get(self.color, colors["stone"])
        return color_data.get("fill", [0.3, 0.6, 1, 1])

    def _get_title_color(self):
        """Retourne la couleur du titre"""
        return [1, 1, 1, 1]

    def _get_description_color(self):
        """Retourne la couleur de la description"""
        return [0.7, 0.7, 0.7, 1]

    def _update_colors(self, *args):
        """Met à jour les couleurs"""
        # Les couleurs sont gérées par les AliasProperty
        pass

    def _update_backdrop(self, *args):
        """Met à jour l'opacité du backdrop"""
        color_data = colors.get(self.color, colors["stone"])
        base_color = color_data.get("fill", [0, 0, 0, 1])
        self.backdrop_color = [
            base_color[0],
            base_color[1],
            base_color[2],
            self.backdrop_opacity,
        ]

    backdrop_color = ListProperty([0, 0, 0, 0.5])

    def _update_anchors(self, *args):
        if self.side in ["left", "right"]:
            self.anchor_x = self.side
            self.anchor_y = "center"
        else:
            self.anchor_x = "center"
            self.anchor_y = self.side

    def on_open(self):
        """Appelé quand le drawer s'ouvre"""
        self._setup_animation("in")

        # Keyboard shortcuts
        if self.close_on_escape:
            self._keyboard = Window.request_keyboard(self._keyboard_closed, self)
            self._keyboard.bind(on_key_down=self._on_keyboard_down)

        # Callback
        if self.on_open_callback and callable(self.on_open_callback):
            self.on_open_callback(self)

    def on_touch_down(self, touch):
        """Gère le clic sur le backdrop"""
        # Si clic sur le backdrop (pas sur le content)
        if self.close_on_backdrop and not self.ids.content.collide_point(
            *touch.pos
        ):
            self.dismiss()
            return True
        return super().on_touch_down(touch)

    def _keyboard_closed(self):
        """Appelé quand le keyboard est fermé"""
        if self._keyboard:
            self._keyboard.unbind(on_key_down=self._on_keyboard_down)
            self._keyboard = None

    def _on_keyboard_down(self, keyboard, keycode, text, modifiers):
        """Gère les touches du clavier"""
        if keycode[1] == "escape":
            self.dismiss()
            return True
        return False

    def dismiss(self, *args, **kwargs):
        """Ferme le drawer"""
        # Callback on_close
        if self.on_close_callback and callable(self.on_close_callback):
            self.on_close_callback(self)

        # Nettoyer le keyboard
        self._keyboard_closed()

        # Animation de fermeture
        self._setup_animation("out")

    def _finish_dismiss(self, *args):
        """Termine la fermeture du drawer"""
        # Callback on_dismiss
        if self.on_dismiss_callback and callable(self.on_dismiss_callback):
            self.on_dismiss_callback(self)

        super().dismiss(*args)

    def _setup_animation(self, anim_type):
        content = self.ids.content

        if self.side in ["left", "right"]:
            content.size_hint_x = self.width_ratio
            content.width = self.width * self.width_ratio
        else:
            content.size_hint_y = self.height_ratio
            content.height = self.height * self.height_ratio

        start_pos, end_pos = self._get_animation_positions(anim_type)

        content.pos_hint = start_pos
        anim = Animation(pos_hint=end_pos, duration=self.duration, t="out_quad")

        if anim_type == "out":
            anim.bind(on_complete=self._finish_dismiss)

        anim.start(content)

    def _get_animation_positions(self, anim_type):
        positions = {
            "left": ({"x": -self.width_ratio}, {"x": 0}),
            "right": ({"x": 1}, {"right": 1}),
            "top": ({"y": 1}, {"top": 1}),
            "bottom": ({"y": -self.height_ratio}, {"y": 0}),
        }
        start, end = positions[self.side]

        if anim_type == "in":
            return start, end
        else:
            return end, start
