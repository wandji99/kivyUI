from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.behaviors import ButtonBehavior
from kivy.properties import (
    StringProperty,
    ListProperty,
    BooleanProperty,
    AliasProperty,
    NumericProperty,
    ObjectProperty,
)
from kivy.graphics import Color, RoundedRectangle, Line
from kivy.animation import Animation
from kivy.metrics import dp
from kivy.clock import Clock

from kivyui.behaviors import HoverBehavior
from kivyui.data.colors import colors, get_color_for_variant

KV = """
<UCard>:
    orientation: 'vertical'
    spacing: 0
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
            width: root.border_width if root.border_width > 0 else 0.01

<UCardImage>:
    size_hint_y: None
    height: 200
    allow_stretch: True
    keep_ratio: False

<UCardHeader>:
    size_hint_y: None
    height: self.minimum_height if self.children else 0
    orientation: 'horizontal'
    spacing: 12
    padding: root.header_padding

<UCardHeaderIcon>:
    size_hint_x: None
    width: 24
    text: root.icon_text
    font_name: root.icon_font_name
    font_size: 20
    color: root.icon_color
    halign: 'center'
    valign: 'middle'

<UCardHeaderAvatar>:
    size_hint_x: None
    width: 40
    height: 40
    canvas.before:
        Color:
            rgba: root.avatar_bg_color
        Ellipse:
            size: self.size
            pos: self.pos
            source: root.avatar_source if root.avatar_source else ''

<UCardHeaderContent>:
    orientation: 'vertical'
    spacing: 4
    size_hint_y: None
    height: self.minimum_height

<UCardTitle>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    font_size: '18sp'
    bold: True
    color: root.title_color

<UCardDescription>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    font_size: '14sp'
    color: root.description_color

<UCardBadge>:
    size_hint: None, None
    size: self.texture_size[0] + 12, 20
    font_size: 11
    bold: True
    color: root.badge_color
    halign: 'center'
    valign: 'middle'
    canvas.before:
        Color:
            rgba: root.badge_bg_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [10]

<UCardDivider>:
    size_hint_y: None
    height: 1
    canvas.before:
        Color:
            rgba: root.divider_color
        Rectangle:
            size: self.size
            pos: self.pos

<UCardContent>:
    orientation: 'vertical'
    padding: root.content_padding
    spacing: root.content_spacing

<UCardFooter>:
    size_hint_y: None
    height: self.minimum_height if self.children else 0
    orientation: 'horizontal'
    spacing: 10
    padding: root.footer_padding

<UCardLoadingOverlay>:
    canvas.before:
        Color:
            rgba: 0, 0, 0, 0.5
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [root.card_radius]
    
    # Spinner au centre
    FloatLayout:
        ULoading:
            size_hint: None, None
            size: dp(40), dp(40)
            pos_hint: {'center_x': 0.5, 'center_y': 0.5}
            color: 'white'
"""


class UCardImage(Image):
    """Image de couverture pour la card"""

    pass


class UCardHeaderIcon(Label):
    """Icône dans le header"""

    icon_text = StringProperty("")
    icon_color = ListProperty([1, 1, 1, 1])
    icon_font_name = StringProperty("Roboto")


class UCardHeaderAvatar(BoxLayout):
    """Avatar dans le header"""

    avatar_source = StringProperty("")
    avatar_bg_color = ListProperty([0.5, 0.5, 0.5, 1])


class UCardHeaderContent(BoxLayout):
    """Contenu du header (titre + description)"""

    pass


class UCardTitle(Label):
    """Titre de la card"""

    title_color = ListProperty([1, 1, 1, 1])


class UCardDescription(Label):
    """Description de la card"""

    description_color = ListProperty([0.7, 0.7, 0.7, 1])


class UCardBadge(Label):
    """Badge dans le header"""

    badge_color = ListProperty([1, 1, 1, 1])
    badge_bg_color = ListProperty([0.3, 0.6, 1, 1])


class UCardDivider(BoxLayout):
    """Séparateur entre sections"""

    divider_color = ListProperty([0.3, 0.3, 0.3, 0.3])


class UCardHeader(BoxLayout):
    """Header de la card"""

    header_padding = ListProperty([16, 16, 16, 16])


class UCardContent(BoxLayout):
    """Contenu principal de la card"""

    content_padding = ListProperty([16, 0, 16, 16])
    content_spacing = NumericProperty(10)


class UCardFooter(BoxLayout):
    """Footer de la card"""

    footer_padding = ListProperty([16, 0, 16, 16])


class UCardLoadingOverlay(BoxLayout):
    """Overlay de chargement"""

    card_radius = NumericProperty(10)


class UCard(HoverBehavior, ButtonBehavior, BoxLayout):
    # Propriétés de base
    color = StringProperty("stone")
    variant = StringProperty("elevated")  # 'elevated', 'outlined', 'filled', 'soft'
    radius = NumericProperty(10)
    card_padding = StringProperty("medium")  # 'small', 'medium', 'large', 'none'
    border_width = NumericProperty(1)

    # Image de couverture
    image = StringProperty("")
    image_height = NumericProperty(200)

    # Header
    title = StringProperty("")
    description = StringProperty("")
    icon = StringProperty("")  # Icône Lucide
    avatar = StringProperty("")  # Avatar source
    badge = StringProperty("")  # Texte du badge
    badge_color = StringProperty("")  # Couleur du badge

    # Interactivité
    clickable = BooleanProperty(False)
    selectable = BooleanProperty(False)
    selected = BooleanProperty(False)
    disabled = BooleanProperty(False)

    # Loading
    loading = BooleanProperty(False)

    # Dividers
    header_divider = BooleanProperty(False)
    footer_divider = BooleanProperty(False)

    # Callbacks
    on_click = ObjectProperty(None, allownone=True)
    on_select = ObjectProperty(None, allownone=True)

    # Propriétés internes
    _header_widget = ObjectProperty(None, allownone=True)
    _content_widget = ObjectProperty(None, allownone=True)
    _footer_widget = ObjectProperty(None, allownone=True)
    _loading_overlay = ObjectProperty(None, allownone=True)

    def __init__(self, **kwargs):
        # Extraire les callbacks avant super().__init__
        self.on_click = kwargs.pop("on_click", None)
        self.on_select = kwargs.pop("on_select", None)

        super().__init__(**kwargs)

        self.bind(card_padding=self._update_padding)
        self.bind(pos=self._update_graphics, size=self._update_graphics)
        self.bind(variant=self._update_graphics, color=self._update_graphics)
        self.bind(selected=self._update_graphics)
        self.bind(hovered=self._on_hover)
        self.bind(loading=self._update_loading)

        self._create_structure()
        self._update_padding()
        self._update_graphics()

    def _create_structure(self):
        """Crée la structure de la card"""
        # Image de couverture
        if self.image:
            img = UCardImage(source=self.image, height=self.image_height)
            self.add_widget(img)

        # Header
        if self.title or self.description or self.icon or self.avatar or self.badge:
            self._header_widget = self._create_header()
            self.add_widget(self._header_widget)

            if self.header_divider:
                self.add_widget(UCardDivider())

        # Content (sera rempli par l'utilisateur)
        self._content_widget = UCardContent()
        self.add_widget(self._content_widget)

        # Footer divider (si nécessaire)
        if self.footer_divider:
            self.add_widget(UCardDivider())

    def _create_header(self):
        """Crée le header de la card"""
        header = UCardHeader()

        # Avatar ou Icône
        if self.avatar:
            avatar_widget = UCardHeaderAvatar()
            avatar_widget.avatar_source = self.avatar
            avatar_widget.avatar_bg_color = self._get_icon_color()
            header.add_widget(avatar_widget)
        elif self.icon:
            icon_widget = UCardHeaderIcon()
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
            content = UCardHeaderContent()

            if self.title:
                title_label = UCardTitle(text=self.title)
                title_label.title_color = self._get_title_color()
                content.add_widget(title_label)

            if self.description:
                desc_label = UCardDescription(text=self.description)
                desc_label.description_color = self._get_description_color()
                content.add_widget(desc_label)

            header.add_widget(content)

        # Badge
        if self.badge:
            badge_widget = UCardBadge(text=self.badge)
            badge_widget.badge_color, badge_widget.badge_bg_color = (
                self._get_badge_colors()
            )
            header.add_widget(badge_widget)

        return header

    def add_content(self, widget):
        """Ajoute un widget au contenu de la card"""
        if self._content_widget:
            self._content_widget.add_widget(widget)

    def add_footer(self, widget):
        """Ajoute un widget au footer de la card"""
        if not self._footer_widget:
            self._footer_widget = UCardFooter()
            self.add_widget(self._footer_widget)
        self._footer_widget.add_widget(widget)

    def _update_padding(self, *args):
        """Met à jour le padding avec des tokens"""
        padding_map = {
            "none": [0, 0, 0, 0],
            "small": [dp(8), dp(8), dp(8), dp(8)],
            "medium": [dp(16), dp(16), dp(16), dp(16)],
            "large": [dp(24), dp(24), dp(24), dp(24)],
        }
        padding = padding_map.get(self.card_padding, padding_map["medium"])
        
        # Appliquer le padding aux composants
        if self._header_widget:
            self._header_widget.header_padding = padding
        if self._content_widget:
            self._content_widget.content_padding = [padding[0], 0, padding[2], padding[3]]
        if self._footer_widget:
            self._footer_widget.footer_padding = [padding[0], 0, padding[2], padding[3]]

    def _update_graphics(self, *args):
        """Met à jour les graphiques de la card"""
        # Dessiner le highlight si selected
        if self.selected:
            # Supprimer l'ancien highlight s'il existe
            if hasattr(self, "_highlight_instruction"):
                self.canvas.before.remove(self._highlight_instruction)
                self.canvas.before.remove(self._highlight_color)

            # Dessiner le nouveau highlight
            with self.canvas.before:
                self._highlight_color = Color(*self.highlight_color)
                self._highlight_instruction = Line(
                    rounded_rectangle=(
                        self.x,
                        self.y,
                        self.width,
                        self.height,
                        self.radius_value,
                        self.radius_value,
                        self.radius_value,
                        self.radius_value,
                        100,
                    ),
                    width=2,
                )
        else:
            # Supprimer le highlight si pas selected
            if hasattr(self, "_highlight_instruction"):
                self.canvas.before.remove(self._highlight_instruction)
                self.canvas.before.remove(self._highlight_color)
                delattr(self, "_highlight_instruction")
                delattr(self, "_highlight_color")

    def _on_hover(self, instance, hovered):
        """Gère l'effet hover avec animation moderne"""
        if not self.clickable and not self.selectable:
            return

        if self.disabled:
            return

        # Animation de scale et opacity
        if hovered:
            # Légère élévation et réduction d'opacité
            anim = Animation(
                opacity=0.95,
                duration=0.15,
                t='out_cubic'
            )
            # Effet de "lift" pour elevated
            if self.variant == "elevated":
                # On pourrait ajouter une shadow plus prononcée ici
                pass
        else:
            anim = Animation(
                opacity=1.0,
                duration=0.15,
                t='out_cubic'
            )
        anim.start(self)

    def _update_loading(self, *args):
        """Met à jour l'état de chargement avec spinner"""
        if self.loading:
            if not self._loading_overlay:
                self._loading_overlay = UCardLoadingOverlay()
                self._loading_overlay.card_radius = self.radius
            if self._loading_overlay not in self.children:
                self.add_widget(self._loading_overlay)
                # Animation d'apparition
                self._loading_overlay.opacity = 0
                anim = Animation(opacity=1, duration=0.2, t='out_cubic')
                anim.start(self._loading_overlay)
        else:
            if self._loading_overlay and self._loading_overlay in self.children:
                # Animation de disparition
                anim = Animation(opacity=0, duration=0.2, t='in_cubic')
                anim.bind(on_complete=lambda *args: self.remove_widget(self._loading_overlay))
                anim.start(self._loading_overlay)

    def on_release(self):
        """Appelé quand la card est cliquée"""
        if self.disabled or self.loading:
            return

        # Sélection
        if self.selectable:
            self.selected = not self.selected
            if self.on_select and callable(self.on_select):
                self.on_select(self, self.selected)

        # Click
        if self.clickable:
            if self.on_click and callable(self.on_click):
                self.on_click(self)

    def _get_icon_text(self):
        """Retourne le texte de l'icône Lucide"""
        if not self.icon:
            return ""

        try:
            from kivyui.icons import icon
            return icon(self.icon)
        except Exception as e:
            print(f"Warning: Could not load icon '{self.icon}': {e}")
            return ""

    def _get_icon_color(self):
        """Retourne la couleur de l'icône avec le système V2"""
        color_dict = get_color_for_variant(self.color, 'solid')
        return color_dict.get('bg', [0.3, 0.6, 1, 1])

    def _get_title_color(self):
        """Retourne la couleur du titre"""
        return [0.95, 0.95, 0.95, 1]

    def _get_description_color(self):
        """Retourne la couleur de la description"""
        return [0.65, 0.65, 0.65, 1]

    def _get_badge_colors(self):
        """Retourne les couleurs du badge avec le système V2"""
        badge_color = self.badge_color if self.badge_color else self.color
        color_dict = get_color_for_variant(badge_color, 'solid')
        bg_color = color_dict.get('bg', [0.3, 0.6, 1, 1])
        text_color = color_dict.get('text', [1, 1, 1, 1])
        return text_color, bg_color

    def _get_radius_value(self):
        return self.radius

    radius_value = AliasProperty(_get_radius_value, None, bind=["radius"])

    def _get_background_color(self):
        """Retourne la couleur de fond avec le système V2"""
        color_dict = get_color_for_variant(self.color, self.variant)
        
        if self.variant == "outlined":
            # Outlined a un fond transparent
            return [0.08, 0.08, 0.08, 1]
        elif self.variant == "elevated":
            # Elevated a un fond sombre avec élévation
            return [0.12, 0.12, 0.12, 1]
        else:
            # Soft et filled utilisent le bg du système
            return color_dict.get('bg', [0.1, 0.1, 0.1, 1])

    background_color = AliasProperty(
        _get_background_color, None, bind=["color", "variant"]
    )

    def _get_border_color(self):
        """Retourne la couleur de bordure avec le système V2"""
        color_dict = get_color_for_variant(self.color, self.variant)
        
        if self.variant == "outlined":
            # Outlined utilise la couleur du thème pour la bordure
            return color_dict.get('border', [0.3, 0.3, 0.3, 1])
        elif self.variant == "elevated":
            # Elevated a une bordure subtile
            return [0.2, 0.2, 0.2, 0.3]
        else:
            # Soft et filled ont des bordures transparentes ou subtiles
            border = color_dict.get('border', [0, 0, 0, 0])
            return border if border != [0, 0, 0, 0] else [0.15, 0.15, 0.15, 0.2]

    border_color = AliasProperty(_get_border_color, None, bind=["color", "variant"])

    @property
    def highlight_color(self):
        """Couleur du highlight pour selected avec le système V2"""
        color_dict = get_color_for_variant(self.color, 'solid')
        return color_dict.get('bg', [0.3, 0.6, 1, 1])


Builder.load_string(KV)
