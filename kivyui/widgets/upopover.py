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
from kivy.clock import Clock
from kivyui.widgets.ucard import UCard
from kivyui.data.colors import colors, get_color_for_variant
import logging

logger = logging.getLogger(__name__)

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
            canvas:
                Clear:
                PushMatrix:
                Translate:
                    xy: self.center_x, self.center_y
                Rotate:
                    angle: root._arrow_rotation
                    origin: 0, 0
                Translate:
                    xy: -self.center_x, self.center_y
                Color:
                    rgba: root._arrow_color
                Triangle:
                    points: root._arrow_points
                PopMatrix:

        UCard:
            id: card
            size_hint: None, None
            size: root.card_size
            pos: -dp(1000), -dp(1000)
            variant: root.variant
            color: root.color
            opacity: 0  # Start invisible
            canvas.before:
                PushMatrix:
                Scale:
                    origin: self.center_x, self.center_y
                    x: self.scale if hasattr(self, 'scale') else 1
                    y: self.scale if hasattr(self, 'scale') else 1
            canvas.after:
                PopMatrix:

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
    disabled = BooleanProperty(False)
    auto_dismiss_timeout = NumericProperty(
        0
    )  # 0 = disabled, >0 = auto-dismiss after N seconds

    # Animation
    animation_duration = NumericProperty(0.2)
    enable_scale_animation = BooleanProperty(True)

    # Internal properties
    body = ObjectProperty(None, allownone=True)
    _arrow_color = ListProperty([1, 1, 1, 1])
    _arrow_points = ListProperty([0, 0, 0, 0, 0, 0])
    _arrow_rotation = NumericProperty(0)
    _actual_mode = StringProperty("bottom")  # Mode after fallback

    def __init__(self, **kwargs):
        # Register custom events
        self.register_event_type("on_open")
        self.register_event_type("on_close")

        super().__init__(**kwargs)
        self._update_arrow_color()
        self._dismiss_timer = None

        # Schedule body initialization check
        from kivy.clock import Clock

        Clock.schedule_once(self._ensure_body_ready, 0)

    def on_kv_post(self, base_widget):
        """Called after KV is applied - initialize body reference"""
        super().on_kv_post(base_widget)
        self.body = self.ids.body

        # Add scale property to card for animation
        if not hasattr(self.ids.card, "scale"):
            from kivy.properties import NumericProperty

            self.ids.card.scale = NumericProperty(1.0)
            self.ids.card.create_property("scale", 1.0)

    def _ensure_body_ready(self, dt):
        """Ensure body is initialized"""
        if self.body is None and hasattr(self, "ids") and hasattr(self.ids, "body"):
            self.body = self.ids.body

    def on_color(self, *args):
        """Update arrow color when color changes"""
        self._update_arrow_color()

    def on_variant(self, *args):
        """Update arrow color when variant changes"""
        self._update_arrow_color()

    def _update_arrow_color(self):
        """Update arrow color based on card variant and color"""
        # Use new color system for consistency
        color_dict = get_color_for_variant(
            self.color, "solid"
        )  # Arrow uses solid color
        self._arrow_color = color_dict["bg"]

    def open(self, *largs):
        """Opens the popover with smooth animation."""
        # Check if disabled
        if self.disabled:
            logger.debug("Popover is disabled, ignoring open request")
            return

        if not self.trigger:
            raise ValueError("UPopover: 'trigger' widget must be set before opening.")

        # Set initial opacity and scale for animation
        self.opacity = 0
        self.ids.card.opacity = 0
        if self.enable_scale_animation:
            self.ids.card.scale = 0.95

        # Open the ModalView first
        super().open(*largs)

        # Position and animate after opening (when widgets have their final positions)
        Clock.schedule_once(lambda dt: self._open_and_animate(), 0)

        # Bind window resize
        Window.bind(on_resize=self.reposition)

        # Setup auto-dismiss timer if configured
        if self.auto_dismiss_timeout > 0:
            self._dismiss_timer = Clock.schedule_once(
                lambda dt: self.dismiss(), self.auto_dismiss_timeout
            )

    def _open_and_animate(self):
        """Position the popover and start animation"""
        self.reposition()
        logger.debug(
            f"Popover positioned at: {self.ids.card.pos}, "
            f"size: {self.ids.card.size}, "
            f"mode: {self._actual_mode}"
        )
        self._animate_in()
        # Dispatch on_open event after positioning
        self.dispatch("on_open")

    def dismiss(self, *largs, **kwargs):
        """Closes the popover with smooth animation."""
        # Cancel auto-dismiss timer if active
        if self._dismiss_timer:
            self._dismiss_timer.cancel()
            self._dismiss_timer = None

        self._animate_out()
        Window.unbind(on_resize=self.reposition)

        # Dispatch on_close event
        self.dispatch("on_close")

    def _animate_in(self):
        """Fade and scale in animation"""
        card = self.ids.card

        # Animate modal opacity
        anim_modal = Animation(
            opacity=1, duration=self.animation_duration, t="out_cubic"
        )
        anim_modal.start(self)

        # Animate card with optional scale
        if self.enable_scale_animation:
            anim_card = Animation(
                opacity=1, scale=1.0, duration=self.animation_duration, t="out_cubic"
            )
        else:
            anim_card = Animation(
                opacity=1, duration=self.animation_duration, t="out_cubic"
            )

        anim_card.start(card)

    def _animate_out(self):
        """Fade out animation then dismiss"""
        card = self.ids.card
        duration = self.animation_duration * 0.7

        # Animate modal opacity
        anim_modal = Animation(opacity=0, duration=duration, t="in_cubic")
        anim_modal.bind(on_complete=lambda *args: super(UPopover, self).dismiss())
        anim_modal.start(self)

        # Animate card with optional scale
        if self.enable_scale_animation:
            anim_card = Animation(
                opacity=0, scale=0.95, duration=duration, t="in_cubic"
            )
        else:
            anim_card = Animation(opacity=0, duration=duration, t="in_cubic")

        anim_card.start(card)

        # Move off-screen after animation
        Clock.schedule_once(lambda dt: self._move_offscreen(), duration)

    def _move_offscreen(self):
        """Move widgets off-screen after animation"""
        self.ids.card.pos = (-dp(1000), -dp(1000))
        self.ids.arrow.pos = (-dp(1000), -dp(1000))
        # Clear arrow points to ensure it's not visible
        self._arrow_points = [0, 0, 0, 0, 0, 0]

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

        # Position arrow or hide it
        if self.arrow:
            self._position_arrow(
                arrow_widget, trigger_pos, trigger_size, x, y, pop_w, pop_h
            )
        else:
            # Hide arrow completely
            arrow_widget.pos = (-dp(1000), -dp(1000))
            self._arrow_points = [0, 0, 0, 0, 0, 0]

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
        # Arrow overlaps the card edge by half its size to create seamless connection
        overlap = arrow_size / 2
        base_mode = self._actual_mode.split("-")[0]  # Get base direction

        # Calculate arrow position and rotation based on mode
        # Arrow overlaps card edge to create visual connection with trigger
        if base_mode == "bottom":
            # Popover is below trigger, arrow points UP from top of card
            arrow_x = trigger_pos[0] + trigger_size[0] / 2 - arrow_size / 2
            arrow_y = card_y + card_h - overlap  # Half inside, half outside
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
            # Popover is above trigger, arrow points DOWN from bottom of card
            arrow_x = trigger_pos[0] + trigger_size[0] / 2 - arrow_size / 2
            arrow_y = card_y - overlap  # Half inside, half outside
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
            # Popover is left of trigger, arrow points RIGHT from right edge of card
            arrow_x = card_x + card_w - overlap  # Half inside, half outside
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
            # Popover is right of trigger, arrow points LEFT from left edge of card
            arrow_x = card_x - overlap  # Half inside, half outside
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

        # Clamp arrow position to stay within card bounds (with small margin)
        # Arrow should point to trigger, so we only clamp to keep it on the card edge
        margin = dp(4)
        if base_mode in ["bottom", "top"]:
            # Horizontal clamping: keep arrow on card edge (not too far from edges)
            # Allow arrow to be positioned anywhere along the card edge to point at trigger
            min_x = card_x + margin
            max_x = card_x + card_w - arrow_size - margin

            # Only clamp if arrow would be completely off the card
            if arrow_x < min_x or arrow_x > max_x:
                # Clamp to card bounds
                arrow_x = max(min_x, min(arrow_x, max_x))
        else:
            # Vertical clamping: keep arrow on card edge
            min_y = card_y + margin
            max_y = card_y + card_h - arrow_size - margin

            # Only clamp if arrow would be completely off the card
            if arrow_y < min_y or arrow_y > max_y:
                # Clamp to card bounds
                arrow_y = max(min_y, min(arrow_y, max_y))

        arrow_widget.pos = (arrow_x, arrow_y)

    def on_open(self):
        """Event handler called when popover opens"""
        pass

    def on_close(self):
        """Event handler called when popover closes"""
        pass
