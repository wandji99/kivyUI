from kivy.uix.modalview import ModalView
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import (
    StringProperty,
    NumericProperty,
    ObjectProperty,
    BooleanProperty,
)
from kivy.lang import Builder
from kivy.animation import Animation
from kivy.metrics import dp
from kivy.uix.label import Label
from kivyui.widgets.ubutton import UButton

KV = """
<USlideoverContent>:
    orientation: 'vertical'
    padding: dp(16)
    spacing: dp(16)
    background_color: 0.1, 0.1, 0.1, 1
    canvas.before:
        Color:
            rgba: self.background_color
        Rectangle:
            pos: self.pos
            size: self.size

<USlideover>:
    background_color: 0, 0, 0, 0.5

    USlideoverContent:
        id: content
        size_hint: None, 1
        pos_hint: {'x': -1, 'y': 0} # Start off-screen

        # Header (optionnel)
        BoxLayout:
            id: header
            size_hint_y: None
            height: self.minimum_height
            spacing: dp(8)

        # Body (scrollable)
        ScrollView:
            id: body_scroll
            bar_width: dp(4)
            scroll_type: ['bars']
            BoxLayout:
                id: body
                orientation: 'vertical'
                size_hint_y: None
                height: self.minimum_height

        # Footer (optionnel)
        BoxLayout:
            id: footer
            size_hint_y: None
            height: self.minimum_height
"""

Builder.load_string(KV)


class USlideoverContent(BoxLayout):
    pass


class USlideover(ModalView):
    side = StringProperty("right")
    width_ratio = NumericProperty(0.3)
    height_ratio = NumericProperty(1)
    duration = NumericProperty(0.2)

    header = ObjectProperty(None)
    body = ObjectProperty(None)
    footer = ObjectProperty(None)

    title = StringProperty("")
    show_close_button = BooleanProperty(True)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.header = self.ids.header
        self.body = self.ids.body
        self.footer = self.ids.footer

        self.bind(title=self._update_header, show_close_button=self._update_header)
        self.bind(side=self._update_anchors)
        self._update_header()
        self._update_anchors()

    def _update_anchors(self, *args):
        if self.side in ["left", "right"]:
            self.anchor_x = self.side
            self.anchor_y = "center"
        else:
            self.anchor_x = "center"
            self.anchor_y = self.side

    def _update_header(self, *args):
        self.header.clear_widgets()
        if not self.title:
            return

        title_label = Label(
            text=self.title,
            font_size=dp(20),
            bold=True,
            size_hint_x=0.9,
            halign="left",
            valign="middle",
        )
        title_label.bind(texture_size=title_label.setter("size"))
        self.header.add_widget(title_label)

        if self.show_close_button:
            close_btn = UButton(
                variant="ghost",
                left_icon="material-symbols--close-rounded.png",
                on_release=self.dismiss,
                size_hint=(None, None),
                size=(dp(40), dp(40)),
            )
            self.header.add_widget(close_btn)

    def on_open(self):
        self._setup_animation("in")

    def dismiss(self, *args, **kwargs):
        self._setup_animation("out")

    def _finish_dismiss(self, *args):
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
