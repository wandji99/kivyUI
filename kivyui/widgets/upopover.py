from kivy.uix.modalview import ModalView
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.widget import Widget
from kivy.properties import (
    ObjectProperty,
    StringProperty,
    ListProperty,
    NumericProperty,
    BooleanProperty,
)
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.animation import Animation
from kivy.graphics import Color, Triangle, RoundedRectangle
from kivyui.widgets.ucard import UCard
from kivyui.data.colors import colors

KV = """
<UPopover>:
    auto_dismiss: True
    background_color: 0, 0, 0, 0  # ModalView background is transparent
    opacity: 0  # Start invisible for fade-in animation

    FloatLayout:
        id: container

        # Arrow widget
        Widget:
            id: arrow
            size_hint: None, None
            size: dp(12), dp(12)
            pos: -dp(1000), -dp(1000)
            canvas.before:
                PushMatrix:
                Translate:
                    xy: self.center_x, self.center_y
                Rotate:
                    angle: root._arrow_rotation
                    origin: 0, 0
                Translate:
                    xy: -self.center_x, -self.center_y
            canvas:
                Color:
                    rgba: root._arrow_color
                Triangle:
                    points: root._arrow_points
            canvas.after:
                PopMatrix:

        UCard:
            id: card
            size_hint: None, None
            size: root.card_size
            pos: -dp(1000), -dp(1000)
            variant: root.variant
            color: root.color
            opacity: 0  # Start invisible

            BoxLayout:
                id: body
                orientation: 'vertical'
                padding: dp(12)
                spacing: dp(8)
"""

Builder.load_string(KV)


class UPopover(ModalView):
    """
    A modern popover widget inspired by NuxtUI.

    Features:
    - Multiple placement modes with auto-fallback
    - Smooth animations (fade + scale)
    - Optional arrow pointer
    - Configurable offset and styling
    - Responsive repositioning

    Usage:
        popover = UPopover(
            trigger=button,
            mode='bottom',
            arrow=True,
            color='blue',
            variant='elevated'
        )
        popover.body.add_widget(Label(text='Content'))
        button.bind(on_release=popover.open)
    """

    # Widget properties
    trigger = ObjectProperty(None)
    mode = StringProperty("bottom")  # top, bottom, left, right, top-start, etc.
    card_size = ListProperty([dp(200), dp(150)])

    # Styling
    color = StringProperty("stone")
    variant = StringProperty("elevated")

    # Behavior
    arrow = BooleanProperty(True)
    offset = NumericProperty(8)
    open_on_hover = BooleanProperty(False)

    # Animation
    animation_duration = NumericProperty(0.2)

    # Internal properties
    body = ObjectProperty(None)
    _arrow_color = ListProperty([1, 1, 1, 1])
    _arrow_points = ListProperty([0, 0, 0, 0, 0, 0])
    _arrow_rotation = NumericProperty(0)
    _actual_mode = StringProperty("bottom")  # Mode after fallback

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._update_arrow_color()

    def on_kv_post(self, base_widget):
        """Called after KV is applied - initialize body reference"""
        super().on_kv_post(base_widget)
        self.body = self.ids.body

    def on_color(self, *args):
        """Update arrow color when color changes"""
        self._update_arrow_color()

    def on_variant(self, *args):
        """Update arrow color when variant changes"""
        self._update_arrow_color()

    def _update_arrow_color(self):
        """Update arrow color based on card variant and color"""
        if self.variant == "elevated" or self.variant == "filled":
            color_data = colors.get(self.color, colors["stone"])
            self._arrow_color = color_data["fill"]
        elif self.variant == "outlined":
            self._arrow_color = [0.15, 0.15, 0.15, 1]
        else:
            self._arrow_color = [0.15, 0.15, 0.15, 1]

    def open(self, *largs):
        """Opens the popover with smooth animation."""
        if not self.trigger:
            raise ValueError("UPopover: 'trigger' widget must be set before opening.")

        # Set initial opacity for animation
        self.opacity = 0
        self.ids.card.opacity = 0

        # Open the ModalView first
        super().open(*largs)

        # Position and animate after opening (when widgets have their final positions)
        from kivy.clock import Clock

        Clock.schedule_once(lambda dt: self._open_and_animate(), 0)

        # Bind window resize
        Window.bind(on_resize=self.reposition)

    def _open_and_animate(self):
        """Position the popover and start animation"""
        self.reposition()
        # Debug
        print(f"Popover positioned at: {self.ids.card.pos}, size: {self.ids.card.size}")
        print(f"Window size: {Window.width}x{Window.height}")
        print(f"Actual mode used: {self._actual_mode}")
        self._animate_in()

    def dismiss(self, *largs, **kwargs):
        """Closes the popover with smooth animation."""
        self._animate_out()
        Window.unbind(on_resize=self.reposition)

    def _animate_in(self):
        """Fade and scale in animation"""
        card = self.ids.card

        # Animate from current opacity (should be 0) to 1
        anim_modal = Animation(
            opacity=1, duration=self.animation_duration, t="out_cubic"
        )
        anim_card = Animation(
            opacity=1, duration=self.animation_duration, t="out_cubic"
        )

        anim_modal.start(self)
        anim_card.start(card)

    def _animate_out(self):
        """Fade out animation then dismiss"""
        card = self.ids.card

        anim_modal = Animation(
            opacity=0, duration=self.animation_duration * 0.7, t="in_cubic"
        )
        anim_card = Animation(
            opacity=0, duration=self.animation_duration * 0.7, t="in_cubic"
        )

        anim_modal.bind(on_complete=lambda *args: super(UPopover, self).dismiss())
        anim_modal.start(self)
        anim_card.start(card)

        # Move off-screen after animation
        self.ids.card.pos = (-dp(1000), -dp(1000))
        self.ids.arrow.pos = (-dp(1000), -dp(1000))

    def reposition(self, *args):
        """Recalculates and sets the popover's position with smart fallback."""
        if not self.trigger or not self.trigger.get_root_window():
            return

        card = self.ids.card
        arrow_widget = self.ids.arrow
        trigger_pos = self.trigger.to_window(*self.trigger.pos)
        trigger_size = self.trigger.size
        pop_w, pop_h = self.card_size

        # Try requested mode first, then fallback if doesn't fit
        modes_to_try = self._get_fallback_modes(self.mode)

        for mode in modes_to_try:
            x, y = self._calculate_position(
                mode, trigger_pos, trigger_size, pop_w, pop_h
            )

            # Check if position fits in window
            if self._fits_in_window(x, y, pop_w, pop_h):
                self._actual_mode = mode
                break
        else:
            # If no mode fits perfectly, use the original and clamp
            x, y = self._calculate_position(
                self.mode, trigger_pos, trigger_size, pop_w, pop_h
            )
            self._actual_mode = self.mode

        # Clamp to window boundaries
        x = max(dp(8), min(x, Window.width - pop_w - dp(8)))
        y = max(dp(8), min(y, Window.height - pop_h - dp(8)))

        card.pos = (x, y)

        # Position arrow
        if self.arrow:
            self._position_arrow(
                arrow_widget, trigger_pos, trigger_size, x, y, pop_w, pop_h
            )
        else:
            arrow_widget.pos = (-dp(1000), -dp(1000))

    def _calculate_position(self, mode, trigger_pos, trigger_size, pop_w, pop_h):
        """Calculate position for a given mode"""
        offset = self.offset

        if mode == "bottom":
            x = trigger_pos[0] + (trigger_size[0] / 2) - (pop_w / 2)
            y = trigger_pos[1] - pop_h - offset
        elif mode == "top":
            x = trigger_pos[0] + (trigger_size[0] / 2) - (pop_w / 2)
            y = trigger_pos[1] + trigger_size[1] + offset
        elif mode == "left":
            x = trigger_pos[0] - pop_w - offset
            y = trigger_pos[1] + (trigger_size[1] / 2) - (pop_h / 2)
        elif mode == "right":
            x = trigger_pos[0] + trigger_size[0] + offset
            y = trigger_pos[1] + (trigger_size[1] / 2) - (pop_h / 2)
        elif mode == "bottom-start":
            x = trigger_pos[0]
            y = trigger_pos[1] - pop_h - offset
        elif mode == "bottom-end":
            x = trigger_pos[0] + trigger_size[0] - pop_w
            y = trigger_pos[1] - pop_h - offset
        elif mode == "top-start":
            x = trigger_pos[0]
            y = trigger_pos[1] + trigger_size[1] + offset
        elif mode == "top-end":
            x = trigger_pos[0] + trigger_size[0] - pop_w
            y = trigger_pos[1] + trigger_size[1] + offset
        elif mode == "left-start":
            x = trigger_pos[0] - pop_w - offset
            y = trigger_pos[1] + trigger_size[1] - pop_h
        elif mode == "left-end":
            x = trigger_pos[0] - pop_w - offset
            y = trigger_pos[1]
        elif mode == "right-start":
            x = trigger_pos[0] + trigger_size[0] + offset
            y = trigger_pos[1] + trigger_size[1] - pop_h
        elif mode == "right-end":
            x = trigger_pos[0] + trigger_size[0] + offset
            y = trigger_pos[1]
        else:
            # Default to bottom
            x = trigger_pos[0] + (trigger_size[0] / 2) - (pop_w / 2)
            y = trigger_pos[1] - pop_h - offset

        return x, y

    def _fits_in_window(self, x, y, w, h):
        """Check if position fits within window boundaries"""
        margin = dp(8)
        return (
            x >= margin
            and y >= margin
            and x + w <= Window.width - margin
            and y + h <= Window.height - margin
        )

    def _get_fallback_modes(self, mode):
        """Get list of modes to try in order (with fallbacks)"""
        fallbacks = {
            "bottom": ["bottom", "top", "right", "left"],
            "top": ["top", "bottom", "right", "left"],
            "left": ["left", "right", "bottom", "top"],
            "right": ["right", "left", "bottom", "top"],
            "bottom-start": ["bottom-start", "bottom", "top-start", "top"],
            "bottom-end": ["bottom-end", "bottom", "top-end", "top"],
            "top-start": ["top-start", "top", "bottom-start", "bottom"],
            "top-end": ["top-end", "top", "bottom-end", "bottom"],
            "left-start": ["left-start", "left", "right-start", "right"],
            "left-end": ["left-end", "left", "right-end", "right"],
            "right-start": ["right-start", "right", "left-start", "left"],
            "right-end": ["right-end", "right", "left-end", "left"],
        }
        return fallbacks.get(mode, [mode, "bottom", "top", "left", "right"])

    def _position_arrow(
        self, arrow_widget, trigger_pos, trigger_size, card_x, card_y, card_w, card_h
    ):
        """Position and rotate the arrow pointer"""
        arrow_size = dp(12)
        base_mode = self._actual_mode.split("-")[0]  # Get base direction

        # Calculate arrow position and rotation based on mode
        if base_mode == "bottom":
            # Arrow points up from top of card
            arrow_x = trigger_pos[0] + trigger_size[0] / 2 - arrow_size / 2
            arrow_y = card_y + card_h - dp(1)
            self._arrow_rotation = 0
            # Triangle points up
            self._arrow_points = [
                arrow_size / 2,
                arrow_size,  # Top point
                0,
                0,  # Bottom left
                arrow_size,
                0,  # Bottom right
            ]
        elif base_mode == "top":
            # Arrow points down from bottom of card
            arrow_x = trigger_pos[0] + trigger_size[0] / 2 - arrow_size / 2
            arrow_y = card_y - arrow_size + dp(1)
            self._arrow_rotation = 180
            # Triangle points down
            self._arrow_points = [
                arrow_size / 2,
                0,  # Bottom point
                0,
                arrow_size,  # Top left
                arrow_size,
                arrow_size,  # Top right
            ]
        elif base_mode == "left":
            # Arrow points right from right edge of card
            arrow_x = card_x + card_w - dp(1)
            arrow_y = trigger_pos[1] + trigger_size[1] / 2 - arrow_size / 2
            self._arrow_rotation = -90
            # Triangle points right
            self._arrow_points = [
                arrow_size,
                arrow_size / 2,  # Right point
                0,
                0,  # Left bottom
                0,
                arrow_size,  # Left top
            ]
        elif base_mode == "right":
            # Arrow points left from left edge of card
            arrow_x = card_x - arrow_size + dp(1)
            arrow_y = trigger_pos[1] + trigger_size[1] / 2 - arrow_size / 2
            self._arrow_rotation = 90
            # Triangle points left
            self._arrow_points = [
                0,
                arrow_size / 2,  # Left point
                arrow_size,
                0,  # Right bottom
                arrow_size,
                arrow_size,  # Right top
            ]
        else:
            arrow_x = -dp(1000)
            arrow_y = -dp(1000)
            self._arrow_points = [0, 0, 0, 0, 0, 0]

        # Clamp arrow position to stay on card edge
        if base_mode in ["bottom", "top"]:
            arrow_x = max(
                card_x + dp(8), min(arrow_x, card_x + card_w - arrow_size - dp(8))
            )
        else:
            arrow_y = max(
                card_y + dp(8), min(arrow_y, card_y + card_h - arrow_size - dp(8))
            )

        arrow_widget.pos = (arrow_x, arrow_y)
