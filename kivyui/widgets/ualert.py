from kivy.lang import Builder
from kivy.properties import (
    AliasProperty,
    BooleanProperty,
    ListProperty,
    NumericProperty,
    ObjectProperty,
    StringProperty,
)
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.animation import Animation

from kivyui.behaviors import HoverBehavior
from kivyui.data.colors import colors

KV = """
<UAlert>:
    orientation: 'horizontal'
    spacing: 12
    padding: root.padding_value
    size_hint_y: None
    height: self.minimum_height
    opacity: root.alert_opacity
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

<UAlertIcon>:
    size_hint_x: None
    width: 24
    text: root.icon_text
    font_name: root.icon_font_name
    font_size: 18
    color: root.icon_color
    halign: 'center'
    valign: 'middle'

<UAlertAvatar>:
    size_hint_x: None
    width: 32
    height: 32
    canvas.before:
        Color:
            rgba: root.avatar_bg_color
        Ellipse:
            size: self.size
            pos: self.pos
            source: root.avatar_source if root.avatar_source else ''

<UAlertContent>:
    orientation: 'vertical'
    spacing: 4
    size_hint_y: None
    height: self.minimum_height

<UAlertTitle>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    font_size: 14
    bold: True
    color: root.title_color

<UAlertDescription>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    font_size: 12
    color: root.description_color

<UAlertActions>:
    orientation: 'horizontal'
    spacing: 8
    size_hint_y: None
    height: 32
    padding: [0, 4, 0, 0]

<UAlertActionButton>:
    size_hint: None, None
    size: self.texture_size[0] + 16, 28
    font_size: 12
    bold: True
    color: root.action_color if not root.hovered else root.action_hover_color
    halign: 'center'
    valign: 'middle'
    canvas.before:
        Color:
            rgba: root.action_bg_color if not root.hovered else root.action_hover_bg_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [4]

<UAlertCloseButton>:
    size_hint_x: None
    width: 24
    text: '×'
    font_size: 18
    color: root.close_color if not root.hovered else root.close_hover_color
    halign: 'center'
    valign: 'middle'
"""


class UAlertIcon(Label):
    icon_text = StringProperty("ℹ")
    icon_color = ListProperty([1, 1, 1, 1])
    icon_font_name = StringProperty('Roboto')


class UAlertAvatar(BoxLayout):
    avatar_source = StringProperty("")
    avatar_bg_color = ListProperty([0.5, 0.5, 0.5, 1])


class UAlertTitle(Label):
    title_color = ListProperty([1, 1, 1, 1])


class UAlertDescription(Label):
    description_color = ListProperty([0.8, 0.8, 0.8, 1])


class UAlertContent(BoxLayout):
    pass


class UAlertActions(BoxLayout):
    pass


class UAlertActionButton(HoverBehavior, ButtonBehavior, Label):
    alert = None
    action_data = ObjectProperty(None)
    action_color = ListProperty([1, 1, 1, 1])
    action_hover_color = ListProperty([1, 1, 1, 1])
    action_bg_color = ListProperty([0, 0, 0, 0])
    action_hover_bg_color = ListProperty([1, 1, 1, 0.1])

    def __init__(self, alert=None, action_data=None, **kwargs):
        super().__init__(**kwargs)
        self.alert = alert
        self.action_data = action_data

    def on_release(self):
        if self.alert and self.action_data:
            self.alert.on_action(self.action_data)


class UAlertCloseButton(HoverBehavior, ButtonBehavior, Label):
    alert = None
    close_color = ListProperty([0.6, 0.6, 0.6, 1])
    close_hover_color = ListProperty([1, 1, 1, 1])

    def __init__(self, alert=None, **kwargs):
        super().__init__(**kwargs)
        self.alert = alert

    def on_release(self):
        if self.alert and hasattr(self.alert, "dismiss"):
            self.alert.dismiss()


class UAlert(BoxLayout):
    # Propriétés principales
    alert_type = StringProperty("info")  # 'success', 'error', 'warning', 'info'
    variant = StringProperty("soft")  # 'solid', 'outline', 'soft', 'subtle'
    color = StringProperty("")  # Couleur custom (override alert_type)
    title = StringProperty("")
    description = StringProperty("")
    
    # Icône et avatar
    icon = StringProperty("")  # Nom d'icône Lucide custom
    avatar = StringProperty("")  # Source de l'avatar
    
    # Actions et fermeture
    actions = ListProperty([])  # Liste de dicts: [{"label": "Action", "callback": func}]
    closable = BooleanProperty(True)
    close_button = ObjectProperty(None, allownone=True)
    
    # Timeout
    timeout = NumericProperty(0)  # Secondes (0 = pas de timeout)
    _timeout_event = ObjectProperty(None, allownone=True)
    
    # Animation
    alert_opacity = NumericProperty(1)
    
    # Callbacks
    on_close = ObjectProperty(None, allownone=True)
    on_action_callback = ObjectProperty(None, allownone=True)

    # Propriétés de style
    radius_value = NumericProperty(8)
    border_width = NumericProperty(1)

    def __init__(self, **kwargs):
        # Extraire les callbacks avant super().__init__
        self.on_close = kwargs.pop('on_close', None)
        self.on_action_callback = kwargs.pop('on_action', None)
        
        # Références aux composants pour mise à jour dynamique
        self.title_label = None
        self.description_label = None
        self.icon_widget = None
        
        super().__init__(**kwargs)
        self.bind(alert_type=self._update_colors)
        self.bind(variant=self._update_colors)
        self.bind(color=self._update_colors)
        self.bind(title=self._on_title_change)
        self.bind(description=self._on_description_change)

        # Créer les composants
        self._create_components()
        self._update_colors()
        
        # Démarrer le timeout si défini
        if self.timeout > 0:
            self._start_timeout()
        
        # Animation d'apparition
        self.alert_opacity = 0
        anim = Animation(alert_opacity=1, duration=0.2)
        anim.start(self)

    def _create_components(self):
        """Crée les composants de l'alert"""
        # Avatar ou Icône
        if self.avatar:
            avatar_widget = UAlertAvatar()
            avatar_widget.avatar_source = self.avatar
            avatar_widget.avatar_bg_color = self._get_icon_color()
            self.add_widget(avatar_widget)
        elif self.icon or self.alert_type:
            self.icon_widget = UAlertIcon()
            self.icon_widget.icon_text = self._get_icon_text()
            self.icon_widget.icon_color = self._get_icon_color()
            # Utiliser LucideIcons si disponible
            try:
                from kivyui.icons import IconFont
                IconFont.load()
                self.icon_widget.icon_font_name = 'LucideIcons'
            except (ImportError, AttributeError):
                self.icon_widget.icon_font_name = 'Roboto'
            self.add_widget(self.icon_widget)

        # Contenu
        self.content = UAlertContent()

        if self.title:
            self.title_label = UAlertTitle(text=self.title)
            self.title_label.title_color = self._get_text_color()
            self.content.add_widget(self.title_label)

        if self.description:
            self.description_label = UAlertDescription(text=self.description)
            self.description_label.description_color = self._get_description_color()
            self.content.add_widget(self.description_label)
        
        # Actions
        if self.actions:
            actions_widget = UAlertActions()
            for action in self.actions:
                btn = UAlertActionButton(alert=self, action_data=action)
                btn.text = action.get('label', 'Action')
                btn.action_color = self._get_action_color()
                btn.action_hover_color = self._get_action_hover_color()
                actions_widget.add_widget(btn)
            self.content.add_widget(actions_widget)

        self.add_widget(self.content)

        # Bouton de fermeture
        if self.closable:
            self.close_button = UAlertCloseButton(alert=self)
            self.close_button.close_color = self._get_close_color()
            self.close_button.close_hover_color = self._get_close_hover_color()
            self.add_widget(self.close_button)

    def _get_icon_text(self):
        """Retourne le texte de l'icône selon le type (Lucide ou fallback)
        
        Returns:
            str: Caractère d'icône Lucide ou emoji de fallback
        """
        # Si icône custom définie
        if self.icon:
            try:
                from kivyui.icons import icon
                return icon(self.icon)
            except (ImportError, AttributeError, KeyError) as e:
                print(f"Warning: Could not load icon '{self.icon}': {e}")
                return self.icon
        
        # Mapping vers icônes Lucide
        lucide_map = {
            "success": "circle-check",
            "error": "circle-x",
            "warning": "triangle-alert",
            "info": "info"
        }
        
        # Fallback emoji si Lucide n'est pas disponible
        emoji_map = {
            "success": "✓",
            "error": "✕",
            "warning": "⚠",
            "info": "ℹ"
        }
        
        lucide_name = lucide_map.get(self.alert_type, "info")
        
        try:
            from kivyui.icons import icon
            return icon(lucide_name)
        except (ImportError, AttributeError, KeyError):
            # Fallback sur emoji
            return emoji_map.get(self.alert_type, "ℹ")

    def _get_icon_color(self):
        """Retourne la couleur de l'icône selon le type et variant
        
        Returns:
            list: Couleur RGBA [r, g, b, a]
        """
        color_data = colors.get(self._get_color_name(), colors["blue"])
        
        if self.variant == "solid":
            return [1, 1, 1, 1]  # Blanc pour solid
        else:
            return color_data.get("fill", [0.3, 0.6, 1, 1])
    
    def _get_text_color(self):
        """Retourne la couleur du texte"""
        color_data = colors.get(self._get_color_name(), colors["blue"])
        
        if self.variant == "solid":
            return [1, 1, 1, 1]  # Blanc pour solid
        else:
            return color_data.get("text", [0.9, 0.9, 0.9, 1])
    
    def _get_description_color(self):
        """Retourne la couleur de la description"""
        color_data = colors.get(self._get_color_name(), colors["blue"])
        
        if self.variant == "solid":
            return [1, 1, 1, 0.8]  # Blanc semi-transparent pour solid
        else:
            text_color = color_data.get("text", [0.9, 0.9, 0.9, 1])
            return [text_color[0], text_color[1], text_color[2], 0.7]
    
    def _get_action_color(self):
        """Retourne la couleur des boutons d'action"""
        color_data = colors.get(self._get_color_name(), colors["blue"])
        
        if self.variant == "solid":
            return [1, 1, 1, 1]
        else:
            return color_data.get("fill", [0.3, 0.6, 1, 1])
    
    def _get_action_hover_color(self):
        """Retourne la couleur hover des boutons d'action"""
        return [1, 1, 1, 1]
    
    def _get_close_color(self):
        """Retourne la couleur du bouton close"""
        if self.variant == "solid":
            return [1, 1, 1, 0.6]
        else:
            return [0.6, 0.6, 0.6, 1]
    
    def _get_close_hover_color(self):
        """Retourne la couleur hover du bouton close"""
        return [1, 1, 1, 1]

    def _update_colors(self, *args):
        """Met à jour les couleurs selon le type et variant"""
        # Pas besoin de faire quoi que ce soit ici, les AliasProperty s'en chargent
        pass

    def _get_padding_value(self):
        """Padding de l'alert"""
        return [16, 12, 16, 12]

    padding_value = AliasProperty(_get_padding_value, None, bind=[])

    def _get_background_color(self):
        """Couleur de fond selon le type et variant"""
        color_data = colors.get(self._get_color_name(), colors["blue"])
        base_color = color_data.get("fill", [0.3, 0.6, 1, 1])

        if self.variant == "solid":
            return base_color
        elif self.variant == "outline":
            return [0, 0, 0, 0]  # Transparent
        elif self.variant == "soft":
            return [base_color[0], base_color[1], base_color[2], 0.15]
        else:  # subtle
            return [base_color[0], base_color[1], base_color[2], 0.05]

    background_color = AliasProperty(
        _get_background_color, None, bind=["alert_type", "variant", "color"]
    )

    def _get_border_color(self):
        """Couleur de bordure selon le type et variant"""
        color_data = colors.get(self._get_color_name(), colors["blue"])
        
        if self.variant == "outline":
            return color_data.get("fill", [0.3, 0.6, 1, 1])
        elif self.variant == "solid":
            return [0, 0, 0, 0]  # Pas de bordure
        else:  # soft, subtle
            base_color = color_data.get("fill", [0.3, 0.6, 1, 1])
            return [base_color[0], base_color[1], base_color[2], 0.2]

    border_color = AliasProperty(
        _get_border_color, None, bind=["alert_type", "variant", "color"]
    )

    def _get_color_name(self):
        """Retourne le nom de couleur selon le type d'alert"""
        # Si couleur custom définie
        if self.color:
            return self.color
        
        color_map = {
            "success": "green",
            "error": "red",
            "warning": "orange",
            "info": "blue",
        }
        return color_map.get(self.alert_type, "blue")

    def _start_timeout(self):
        """Démarre le timeout pour fermeture automatique
        
        Annule tout timeout existant avant d'en créer un nouveau.
        """
        if self._timeout_event:
            self._timeout_event.cancel()
        self._timeout_event = Clock.schedule_once(lambda dt: self.dismiss(), self.timeout)
    
    def on_action(self, action_data):
        """Appelé quand une action est cliquée
        
        Args:
            action_data: Dictionnaire contenant les données de l'action
                        {'label': str, 'callback': callable}
        """
        # Appeler le callback de l'action
        callback = action_data.get('callback')
        if callback and callable(callback):
            callback(self)
        
        # Appeler le callback global on_action
        if self.on_action_callback and callable(self.on_action_callback):
            self.on_action_callback(self, action_data)
    
    def dismiss(self, animated=True):
        """Ferme l'alert en la retirant de son parent
        
        Args:
            animated: Si True, anime la disparition (défaut: True)
        
        Example:
            alert.dismiss()  # Avec animation
            alert.dismiss(animated=False)  # Sans animation
        """
        # Annuler le timeout si actif
        if self._timeout_event:
            self._timeout_event.cancel()
            self._timeout_event = None
        
        # Appeler le callback on_close
        if self.on_close and callable(self.on_close):
            self.on_close(self)
        
        if animated:
            # Animation de disparition
            anim = Animation(alert_opacity=0, duration=0.2)
            anim.bind(on_complete=lambda *args: self._remove_from_parent())
            anim.start(self)
        else:
            self._remove_from_parent()
    
    def _remove_from_parent(self):
        """Retire le widget de son parent"""
        if self.parent:
            self.parent.remove_widget(self)
    
    def _on_title_change(self, instance, value):
        """Appelé quand le titre change
        
        Args:
            instance: Instance de UAlert
            value: Nouvelle valeur du titre
        """
        if self.title_label:
            self.title_label.text = value
    
    def _on_description_change(self, instance, value):
        """Appelé quand la description change
        
        Args:
            instance: Instance de UAlert
            value: Nouvelle valeur de la description
        """
        if self.description_label:
            self.description_label.text = value
    
    def update_content(self, title=None, description=None):
        """Met à jour le contenu de l'alert dynamiquement
        
        Args:
            title: Nouveau titre (optionnel)
            description: Nouvelle description (optionnel)
        
        Example:
            alert.update_content(
                title="Nouveau titre",
                description="Nouvelle description"
            )
        """
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
    
    def update_type(self, alert_type):
        """Change le type d'alert dynamiquement
        
        Args:
            alert_type: Nouveau type ('success', 'error', 'warning', 'info')
        
        Example:
            alert.update_type('success')
        """
        self.alert_type = alert_type
        # Mettre à jour l'icône si présente
        if self.icon_widget:
            self.icon_widget.icon_text = self._get_icon_text()
            self.icon_widget.icon_color = self._get_icon_color()


def create_success_alert(title="Succès", description="", closable=True, **kwargs):
    """Crée un alert de succès"""
    return UAlert(
        alert_type="success",
        title=title,
        description=description,
        closable=closable,
        variant="soft",
        **kwargs
    )


def create_error_alert(title="Erreur", description="", closable=True, **kwargs):
    """Crée un alert d'erreur"""
    return UAlert(
        alert_type="error",
        title=title,
        description=description,
        closable=closable,
        variant="soft",
        **kwargs
    )


def create_warning_alert(title="Attention", description="", closable=True, **kwargs):
    """Crée un alert d'avertissement"""
    return UAlert(
        alert_type="warning",
        title=title,
        description=description,
        closable=closable,
        variant="soft",
        **kwargs
    )


def create_info_alert(title="Information", description="", closable=True, **kwargs):
    """Crée un alert d'information"""
    return UAlert(
        alert_type="info",
        title=title,
        description=description,
        closable=closable,
        variant="soft",
        **kwargs
    )


Builder.load_string(KV)
