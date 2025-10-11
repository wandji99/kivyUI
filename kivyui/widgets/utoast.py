from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty, NumericProperty, AliasProperty
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.animation import Animation
from kivyui.widgets.ucard import UCard
from kivyui.widgets.ubutton import UButton
from kivyui.data.colors import colors

KV = """
<UToast>:
    size_hint: None, None
    height: dp(50)
    width: dp(300)
    pos_hint: {'center_x': 0.5}
    y: Window.height + dp(20)
    padding: dp(10)
    spacing: dp(10)


    UButton:
        size_hint_x: None
        width: self.height
        variant: 'ghost'
        left_icon: root.icon
        on_release: root.dismiss()

    Label:
        text: root.text
        color: root.font_color
        size_hint_x: 1
        halign: 'left'
        valign: 'middle'
        text_size: self.width, None

    UButton:
        size_hint_x: None
        width: self.height
        variant: 'ghost'
        left_icon: 'material-symbols--close-rounded.png'
        on_release: root.dismiss()
"""

Builder.load_string(KV)

_active_toasts = []


class UToast(UCard):
    text = StringProperty("")
    duration = NumericProperty(3)
    icon = StringProperty("material-symbols--info-outline-rounded.png")

    def _get_font_color(self):
        return colors.get(self.color, colors["stone"]).get("font", [1, 1, 1, 1])

    font_color = AliasProperty(_get_font_color, None, bind=["color", "variant"])

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.variant = "filled"

    def show(self):
        Window.add_widget(self)
        _active_toasts.append(self)
        self._reposition_toasts()
        if self.duration > 0:
            Clock.schedule_once(self.dismiss, self.duration)

    def dismiss(self, *args):
        Clock.unschedule(self.dismiss)
        if self in _active_toasts:
            _active_toasts.remove(self)

        anim = Animation(opacity=0, duration=0.2)
        anim.bind(on_complete=self._remove_widget)
        anim.start(self)
        self._reposition_toasts()

    def _remove_widget(self, *args):
        if self.parent:
            self.parent.remove_widget(self)

    def _reposition_toasts(self):
        y = Window.height - dp(20)
        for toast_widget in reversed(_active_toasts):
            y -= toast_widget.height + dp(10)
            anim = Animation(y=y, duration=0.2, t="out_quad")
            anim.start(toast_widget)


def toast(text, color="green", duration=3, icon=None):
    """
    Displays a toast notification.

    :param text: The message to display.
    :param color: The color theme of the toast.
    :param duration: How long the toast stays on screen (in seconds). 0 for persistent.
    :param icon: Custom icon for the toast.
    """
    icon_map = {
        "green": "material-symbols--check-circle-outline-rounded.png",
        "red": "material-symbols--error-outline-rounded.png",
        "orange": "material-symbols--warning-outline-rounded.png",
        "blue": "material-symbols--info-outline-rounded.png",
    }

    toast_icon = icon if icon is not None else icon_map.get(color, icon_map["blue"])

    toast_widget = UToast(text=text, color=color, duration=duration, icon=toast_icon)
    toast_widget.show()
