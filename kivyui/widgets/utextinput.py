import re
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.label import Label
from kivy.properties import (
    AliasProperty,
    StringProperty,
    ListProperty,
    BooleanProperty,
    NumericProperty,
    OptionProperty,
    ObjectProperty,
)
from kivy.metrics import dp
from kivy.clock import Clock
from kivyui.data.colors import colors
from kivyui.behaviors import HoverBehavior
from kivyui.icons import Icon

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
            rgba: root.border_color if root.show_border else (0, 0, 0, 0)
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, root.radius_value, root.radius_value, root.radius_value, root.radius_value, 100) if root.show_border else (0, 0, 0, 0, 0)
            width: root.border_width

    BoxLayout:
        orientation: 'horizontal'
        padding: root.padding_value
        spacing: dp(8)

        # Leading icon container
        BoxLayout:
            id: leading_container
            size_hint_x: None
            width: self.minimum_width
            spacing: dp(4)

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
            on_text: root._on_text_change(self.text)
            on_focus: root._on_focus(self.focus)
            on_text_validate: root.dispatch('on_text_validate')

        # Trailing icons container (loading, clear, trailing)
        BoxLayout:
            id: trailing_container
            size_hint_x: None
            width: self.minimum_width
            spacing: dp(4)
"""


# AMÉLIORATION 4: Classe helper DRY pour les icônes cliquables
class _ClickableIcon(ButtonBehavior, BoxLayout):
    """Helper class for clickable icons."""

    pass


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
    """

    # Style map for different states and variants
    STYLE_MAP = {
        "outline": {
            "default": {"bg": [0.1, 0.1, 0.1, 1], "border": [0.3, 0.3, 0.3, 1]},
            "hovered": {"bg": [0.12, 0.12, 0.12, 1], "border": "theme"},
            "focused": {"bg": [0.12, 0.12, 0.12, 1], "border": "theme"},
        },
        "soft": {
            "default": {"bg": [0.15, 0.15, 0.15, 1], "border": [0, 0, 0, 0]},
            "hovered": {"bg": [0.18, 0.18, 0.18, 1], "border": [0, 0, 0, 0]},
            "focused": {"bg": [0.18, 0.18, 0.18, 1], "border": "theme"},
        },
        "ghost": {
            "default": {"bg": [0, 0, 0, 0], "border": [0, 0, 0, 0]},
            "hovered": {"bg": [0.1, 0.1, 0.1, 1], "border": [0, 0, 0, 0]},
            "focused": {"bg": [0.12, 0.12, 0.12, 1], "border": "theme"},
        },
        "none": {
            "default": {"bg": [0, 0, 0, 0], "border": [0, 0, 0, 0]},
            "hovered": {"bg": [0, 0, 0, 0], "border": [0, 0, 0, 0]},
            "focused": {"bg": [0, 0, 0, 0], "border": [0, 0, 0, 0]},
        },
        "disabled": {
            "outline": {"bg": [0.08, 0.08, 0.08, 1], "border": [0.2, 0.2, 0.2, 1]},
            "soft": {"bg": [0.08, 0.08, 0.08, 1], "border": [0, 0, 0, 0]},
            "default": {"bg": [0.08, 0.08, 0.08, 1], "border": [0.2, 0.2, 0.2, 1]},
        },
        "error": {
            "outline": {"bg": [0.1, 0.1, 0.1, 1], "border": [0.94, 0.27, 0.27, 1]},
            "soft": {"bg": [0.15, 0.1, 0.1, 1], "border": [0.94, 0.27, 0.27, 1]},
            "default": {"bg": [0.1, 0.1, 0.1, 1], "border": [0.94, 0.27, 0.27, 1]},
        },
    }

    # Propriétés principales
    text = StringProperty("")
    hint_text = StringProperty("")
    color = StringProperty("blue")
    variant = OptionProperty("outline", options=["outline", "soft", "ghost", "none"])
    size_variant = StringProperty("md")

    # États
    disabled = BooleanProperty(False)
    error = BooleanProperty(False)
    focused = BooleanProperty(False)
    loading = BooleanProperty(False)

    # Icônes
    leading_icon = StringProperty("")
    trailing_icon = StringProperty("")
    clearable = BooleanProperty(False)

    # Options
    multiline = BooleanProperty(False)
    password = BooleanProperty(False)

    # Validation
    required = BooleanProperty(False)
    max_length = NumericProperty(0)
    min_length = NumericProperty(0)
    pattern = StringProperty("")
    error_message = StringProperty("")

    # Compteur
    show_counter = BooleanProperty(False)

    # Dimensions
    input_height = NumericProperty(dp(40))
    radius_value = NumericProperty(dp(8))
    border_width = NumericProperty(1)
    font_size = NumericProperty(dp(14))
    show_border = BooleanProperty(True)

    # Couleurs
    background_color = ListProperty([0, 0, 0, 0])
    border_color = ListProperty([0.5, 0.5, 0.5, 1])
    text_color = ListProperty([1, 1, 1, 1])
    hint_text_color = ListProperty([0.6, 0.6, 0.6, 1])
    cursor_color = ListProperty([1, 1, 1, 1])
    icon_color = ListProperty([0.6, 0.6, 0.6, 1])

    # Callbacks
    on_leading_icon_press = ObjectProperty(None)
    on_trailing_icon_press = ObjectProperty(None)

    __events__ = ("on_text_validate",)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(
            size_variant=self._update_sizes,
            color=self._update_colors,
            variant=self._update_colors,
            error=self._update_colors,
            disabled=self._update_colors,
            focused=self._update_colors,
            hovered=self._update_colors,
            loading=self._update_all,
            text=self._on_text_update,
            leading_icon=self._schedule_setup_icons,
            trailing_icon=self._schedule_setup_icons,
        )
        self._update_sizes()
        self._update_colors()
        Clock.schedule_once(self._setup_icons, 0)

    def _schedule_setup_icons(self, *args):
        Clock.schedule_once(self._setup_icons, 0)

    def _update_all(self, *args):
        self._update_colors()
        self._schedule_setup_icons()

    def _setup_icons(self, dt):
        """Setup leading and trailing icons only once."""
        leading_container = self.ids.leading_container
        trailing_container = self.ids.trailing_container

        leading_container.clear_widgets()
        trailing_container.clear_widgets()

        if self.leading_icon:
            from kivy.uix.anchorlayout import AnchorLayout

            # Wrap icon in AnchorLayout for centering
            anchor = AnchorLayout(
                size_hint=(None, None),
                size=(
                    18,
                    self.input_height - dp(16),
                ),  # Match input height minus padding
                anchor_x="center",
                anchor_y="center",
            )

            leading_icon_widget = Icon(
                self.leading_icon, size=18, color=self.icon_color
            )

            if self.on_leading_icon_press:
                # Wrap in button behavior
                class IconButton(ButtonBehavior, BoxLayout):
                    pass

                btn_container = IconButton()
                btn_container.size_hint = (None, None)
                btn_container.size = (18, 18)
                btn_container.bind(on_release=lambda x: self.on_leading_icon_press())
                btn_container.add_widget(leading_icon_widget)
                anchor.add_widget(btn_container)
            else:
                anchor.add_widget(leading_icon_widget)

            leading_container.add_widget(anchor)

        # Trailing icons (loading, clear, trailing)
        from kivy.uix.anchorlayout import AnchorLayout

        if self.loading:
            trailing_container.add_widget(self._create_icon("loader-2", size=18))
        else:
            # Clear button
            if self.clearable and self.text:
                anchor = AnchorLayout(
                    size_hint=(None, None),
                    size=(18, self.input_height - dp(16)),
                    anchor_x="center",
                    anchor_y="center",
                )

                class ClearButton(ButtonBehavior, BoxLayout):
                    pass

                clear_btn_container = ClearButton()
                clear_btn_container.size_hint = (None, None)
                clear_btn_container.size = (16, 16)
                clear_icon = Icon("x", size=16, color=self.icon_color)
                clear_btn_container.add_widget(clear_icon)
                clear_btn_container.bind(on_release=lambda x: self.clear())
                anchor.add_widget(clear_btn_container)
                trailing_container.add_widget(anchor)

            # Trailing icon
            if self.trailing_icon:
                anchor = AnchorLayout(
                    size_hint=(None, None),
                    size=(18, self.input_height - dp(16)),
                    anchor_x="center",
                    anchor_y="center",
                )

                trailing_icon_widget = Icon(
                    self.trailing_icon, size=18, color=self.icon_color
                )

                if self.on_trailing_icon_press:

                    class TrailingButton(ButtonBehavior, BoxLayout):
                        pass

                    btn_container = TrailingButton()
                    btn_container.size_hint = (None, None)
                    btn_container.size = (18, 18)
                    btn_container.bind(
                        on_release=lambda x: self.on_trailing_icon_press()
                    )
                    btn_container.add_widget(trailing_icon_widget)
                    anchor.add_widget(btn_container)
                else:
                    anchor.add_widget(trailing_icon_widget)

                trailing_container.add_widget(anchor)

    def _get_padding_value(self):
        padding_map = {
            "xs": [dp(8), dp(4), dp(8), dp(4)],
            "sm": [dp(10), dp(6), dp(10), dp(6)],
            "md": [dp(12), dp(8), dp(12), dp(8)],
            "lg": [dp(14), dp(10), dp(14), dp(10)],
            "xl": [dp(16), dp(12), dp(16), dp(12)],
        }
        return padding_map.get(self.size_variant, padding_map["md"])

    padding_value = AliasProperty(_get_padding_value, None, bind=["size_variant"])

    def _update_sizes(self, *args):
        size_map = {
            "xs": {"height": dp(32), "font": dp(12), "radius": dp(6)},
            "sm": {"height": dp(36), "font": dp(13), "radius": dp(7)},
            "md": {"height": dp(40), "font": dp(14), "radius": dp(8)},
            "lg": {"height": dp(44), "font": dp(15), "radius": dp(9)},
            "xl": {"height": dp(48), "font": dp(16), "radius": dp(10)},
        }
        sizes = size_map.get(self.size_variant, size_map["md"])
        self.input_height = sizes["height"]
        self.font_size = sizes["font"]
        self.radius_value = sizes["radius"]

    def _update_colors(self, *args):
        """AMÉLIORATION 1: Met à jour les couleurs en utilisant STYLE_MAP."""
        color_data = colors.get(self.color, colors["blue"])
        base_color = color_data.get("fill", [0.3, 0.6, 1, 1])

        state = "normal"
        if self.disabled or self.loading:
            state = "disabled"
        elif self.error:
            state = "error"
        elif self.focused:
            state = "focused"
        elif self.hovered:
            state = "hovered"

        if state in ["disabled", "error"]:
            style_group = self.STYLE_MAP[state]
            style = style_group.get(self.variant, style_group.get("default", {}))
        else:
            style = self.STYLE_MAP.get(self.variant, {}).get(state, {})

        # Set Colors
        bg = style.get("bg")
        if bg:
            if isinstance(bg, str) and "theme" in bg:
                alpha = int(bg.split("_")[-1]) / 100.0
                self.background_color = [*base_color[:3], alpha]
            else:
                self.background_color = bg

        border = style.get("border")
        if border:
            self.border_color = base_color if border == "theme" else border

        # Set Dimensions/Visibility
        border_w = style.get("border_w")
        if border_w == "focused_2_1":
            self.border_width = 2 if self.focused else 1
        elif border_w is not None and border_w > 0:
            self.border_width = border_w
        else:
            self.border_width = 1

        show = style.get("show")
        if show is not None:
            self.show_border = show

        # Set Text/Icon colors based on state
        if state == "disabled":
            self.text_color = [0.5, 0.5, 0.5, 1]
            self.hint_text_color = [0.4, 0.4, 0.4, 1]
            self.icon_color = [0.4, 0.4, 0.4, 1]
        elif state == "error":
            self.text_color = [1, 1, 1, 1]
            self.hint_text_color = [0.6, 0.6, 0.6, 1]
            self.icon_color = [0.94, 0.27, 0.27, 1]
        elif state == "focused":
            self.text_color = [1, 1, 1, 1]
            self.hint_text_color = [0.6, 0.6, 0.6, 1]
            self.icon_color = base_color
            self.border_width = 2
        elif self.hovered:
            # État hover selon variant
            if self.variant == "outline":
                self.background_color = [0.05, 0.05, 0.05, 1]
                self.border_color = [0.6, 0.6, 0.6, 1]
                self.show_border = True
            elif self.variant == "soft":
                self.background_color = [
                    base_color[0],
                    base_color[1],
                    base_color[2],
                    0.12,
                ]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False
            elif self.variant == "ghost":
                self.background_color = [0.08, 0.08, 0.08, 1]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False
            else:  # none
                self.background_color = [0.05, 0.05, 0.05, 1]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False

            self.text_color = [1, 1, 1, 1]
            self.hint_text_color = [0.6, 0.6, 0.6, 1]
            self.icon_color = [0.7, 0.7, 0.7, 1]
            self.border_width = 1
        else:
            # État normal selon variant
            if self.variant == "outline":
                self.background_color = [0, 0, 0, 0]
                self.border_color = [0.3, 0.3, 0.3, 1]
                self.show_border = True
            elif self.variant == "soft":
                self.background_color = [
                    base_color[0],
                    base_color[1],
                    base_color[2],
                    0.1,
                ]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False
            elif self.variant == "ghost":
                self.background_color = [0, 0, 0, 0]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False
            else:  # none
                self.background_color = [0, 0, 0, 0]
                self.border_color = [0, 0, 0, 0]
                self.show_border = False

            self.text_color = [1, 1, 1, 1]
            self.hint_text_color = [0.6, 0.6, 0.6, 1]
            self.icon_color = [0.6, 0.6, 0.6, 1]
            self.border_width = 1

    def _on_text_change(self, text):
        """Handle text change from TextInput widget."""
        # AMÉLIORATION 3: Réinitialiser l'erreur en tapant
        if self.error:
            self.error = False
            self.error_message = ""

        self.text = text

        if self.max_length > 0 and len(text) > self.max_length:
            self.text = text[: self.max_length]
            if hasattr(self, "ids") and "ti" in self.ids:
                self.ids.ti.text = self.text

        # AMÉLIORATION 2: Mettre à jour la visibilité du bouton effacer
        if self.clearable:
            self._update_clear_button_visibility()

    def _update_clear_button_visibility(self):
        if self._clear_button_container:
            show = bool(self.text)
            self._clear_button_container.opacity = 1 if show else 0
            self._clear_button_container.size_hint_x = 1 if show else None
            self._clear_button_container.width = dp(18) if show else 0

    def _on_text_update(self, *args):
        """Called when text property changes."""
        if hasattr(self, "ids") and "ti" in self.ids:
            if self.ids.ti.text != self.text:
                self.ids.ti.text = self.text

    def _on_focus(self, focused):
        self.focused = focused

    def clear(self):
        self.text = ""
        if hasattr(self, "ids") and "ti" in self.ids:
            self.ids.ti.text = ""

    def validate(self):
        if self.required and not self.text:
            self.error_message = "Ce champ est requis"
            self.error = True
            return False

        if self.min_length > 0 and len(self.text) < self.min_length:
            self.error_message = f"Minimum {self.min_length} caractères requis"
            self.error = True
            return False

        if self.max_length > 0 and len(self.text) > self.max_length:
            self.error_message = f"Maximum {self.max_length} caractères autorisés"
            self.error = True
            return False

        if self.pattern and self.text:
            if not re.match(self.pattern, self.text):
                self.error_message = "Format invalide"
                self.error = True
                return False

        self.error_message = ""
        self.error = False
        return True

    def get_character_count(self):
        if self.max_length > 0:
            return f"{len(self.text)}/{self.max_length}"
        return str(len(self.text))

    def on_text_validate(self):
        pass


def create_input_with_label(label_text="", hint_message="", **input_kwargs):
    """Fonction utilitaire pour créer un input avec label et messages"""
    container = UTextInputContainer()

    if label_text:
        label = Label(
            text=label_text,
            size_hint_y=None,
            height=dp(20),
            font_size=dp(14),
            bold=True,
            color=(1, 1, 1, 1),
        )
        container.add_widget(label)

    text_input = UTextInput(**input_kwargs)
    container.add_widget(text_input)

    bottom_row = BoxLayout(size_hint_y=None, height=dp(16), spacing=dp(8))
    message_label = Label(
        text=hint_message,
        size_hint_y=None,
        height=dp(16),
        font_size=dp(12),
        color=(0.58, 0.64, 0.72, 1),
        halign="left",
        valign="middle",
    )
    message_label.bind(size=message_label.setter("text_size"))

    def update_message(instance, value):
        if value:
            message_label.text = value
            message_label.color = (0.94, 0.27, 0.27, 1)
        else:
            message_label.text = hint_message
            message_label.color = (0.58, 0.64, 0.72, 1)

    text_input.bind(error_message=update_message)
    bottom_row.add_widget(message_label)

    if input_kwargs.get("show_counter", False) or input_kwargs.get("max_length", 0) > 0:
        counter_label = Label(
            text=text_input.get_character_count(),
            size_hint=(None, None),
            size=(dp(60), dp(16)),
            font_size=dp(12),
            color=(0.58, 0.64, 0.72, 1),
            halign="right",
            valign="middle",
        )
        counter_label.bind(size=counter_label.setter("text_size"))

        def update_counter(*args):
            counter_label.text = text_input.get_character_count()

        text_input.bind(text=update_counter)
        bottom_row.add_widget(counter_label)

    container.add_widget(bottom_row)
    return container, text_input


Builder.load_string(KV)
