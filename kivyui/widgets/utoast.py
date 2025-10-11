from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.uix.behaviors import ButtonBehavior
from kivy.properties import (
    StringProperty,
    NumericProperty,
    AliasProperty,
    BooleanProperty,
    ListProperty,
    OptionProperty,
    ObjectProperty,
)
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.animation import Animation
from kivyui.data.colors import colors
from kivyui.icons import Icon

KV = """
<UToast>:
    size_hint: None, None
    size: root.toast_width, root.toast_height
    opacity: 0
    canvas.before:
        Color:
            rgba: root.background_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [root.radius]
        Color:
            rgba: root.border_color if root.show_border else (0, 0, 0, 0)
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, root.radius, root.radius, root.radius, root.radius, 100) if root.show_border else (0, 0, 0, 0, 0)
            width: 1
    
    BoxLayout:
        orientation: 'vertical'
        padding: dp(12)
        spacing: dp(8)
        
        # Top row: icon + content + close
        BoxLayout:
            size_hint_y: None
            height: self.minimum_height
            spacing: dp(10)
            
            # Icon container
            BoxLayout:
                id: icon_container
                size_hint: None, None
                size: self.minimum_size
            
            # Content (title + description)
            BoxLayout:
                orientation: 'vertical'
                spacing: dp(4)
                size_hint_y: None
                height: self.minimum_height
                
                # Title
                Label:
                    id: title_label
                    text: root.title
                    color: root.text_color
                    font_size: dp(14)
                    bold: True
                    size_hint_y: None
                    height: self.texture_size[1]
                    text_size: self.width, None
                    halign: 'left'
                    valign: 'top'
                
                # Description
                Label:
                    id: description_label
                    text: root.description
                    color: root.description_color
                    font_size: dp(12)
                    size_hint_y: None
                    height: self.texture_size[1] if self.text else 0
                    text_size: self.width, None
                    halign: 'left'
                    valign: 'top'
            
            # Close button container
            BoxLayout:
                id: close_container
                size_hint: None, None
                size: self.minimum_size
        
        # Actions container
        BoxLayout:
            id: actions_container
            size_hint_y: None
            height: self.minimum_height
            spacing: dp(8)
        
        # Progress bar
        Widget:
            id: progress_bar
            size_hint_y: None
            height: dp(3) if root.show_progress else 0
            canvas:
                Color:
                    rgba: root.progress_color
                Rectangle:
                    pos: self.x, self.y
                    size: self.width * root.progress_value, self.height
"""

Builder.load_string(KV)

# Global toast management
_active_toasts = {
    'top-left': [],
    'top-center': [],
    'top-right': [],
    'bottom-left': [],
    'bottom-center': [],
    'bottom-right': []
}


class UToast(BoxLayout):
    """
    Toast/Notification moderne inspiré de NuxtUI
    
    Features:
    - 6 positions (top/bottom + left/center/right)
    - Icônes Lucide
    - Actions personnalisées
    - Progress bar
    - Animations fluides
    - Titre + description
    """
    
    # Contenu
    title = StringProperty("")
    description = StringProperty("")
    icon = StringProperty("")
    
    # Style
    color = StringProperty("blue")
    position = OptionProperty("top-right", options=[
        'top-left', 'top-center', 'top-right',
        'bottom-left', 'bottom-center', 'bottom-right'
    ])
    
    # Comportement
    duration = NumericProperty(3)  # 0 = persistent
    closable = BooleanProperty(True)
    show_progress = BooleanProperty(True)
    
    # Dimensions
    toast_width = NumericProperty(dp(350))
    toast_height = NumericProperty(dp(80))
    radius = NumericProperty(dp(8))
    show_border = BooleanProperty(False)
    
    # Couleurs
    background_color = ListProperty([0.1, 0.1, 0.1, 1])
    border_color = ListProperty([0.3, 0.3, 0.3, 1])
    text_color = ListProperty([1, 1, 1, 1])
    description_color = ListProperty([0.7, 0.7, 0.7, 1])
    progress_color = ListProperty([1, 1, 1, 0.3])
    
    # Progress
    progress_value = NumericProperty(1.0)
    
    # Actions
    actions = ListProperty([])
    
    # Callbacks
    on_action = ObjectProperty(None)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._progress_event = None
        Clock.schedule_once(self._setup_ui, 0)
        self._update_colors()
    
    def _setup_ui(self, dt):
        """Setup icon, close button, and actions"""
        # Icon
        if self.icon:
            icon_container = self.ids.icon_container
            icon_widget = Icon(
                self.icon,
                size=20,
                color=self.text_color
            )
            icon_container.add_widget(icon_widget)
        
        # Close button
        if self.closable:
            close_container = self.ids.close_container
            
            class CloseButton(ButtonBehavior, BoxLayout):
                pass
            
            close_btn = CloseButton()
            close_btn.size_hint = (None, None)
            close_btn.size = (20, 20)
            close_icon = Icon('x', size=16, color=self.text_color)
            close_btn.add_widget(close_icon)
            close_btn.bind(on_release=lambda x: self.dismiss())
            close_container.add_widget(close_btn)
        
        # Actions
        if self.actions:
            from kivyui.widgets.ubutton import UButton
            actions_container = self.ids.actions_container
            
            for action in self.actions:
                if isinstance(action, dict):
                    label = action.get('label', 'Action')
                    callback = action.get('callback', None)
                    
                    btn = UButton(
                        text=label,
                        size_hint=(None, None),
                        size=(dp(80), dp(30)),
                        color=self.color,
                        variant='ghost'
                    )
                    
                    def on_action_click(instance, cb=callback):
                        if cb:
                            cb()
                        if self.on_action:
                            self.on_action(cb)
                        self.dismiss()
                    
                    btn.bind(on_release=on_action_click)
                    actions_container.add_widget(btn)
    
    def _update_colors(self):
        """Update colors based on color theme"""
        color_data = colors.get(self.color, colors['blue'])
        base_color = color_data.get('fill', [0.3, 0.6, 1, 1])
        
        # Background with color tint
        self.background_color = [
            base_color[0] * 0.2,
            base_color[1] * 0.2,
            base_color[2] * 0.2,
            0.95
        ]
        self.border_color = base_color
        self.progress_color = base_color
    
    def show(self):
        """Show the toast with animation"""
        Window.add_widget(self)
        _active_toasts[self.position].append(self)
        
        # Set initial position (off-screen)
        self._set_initial_position()
        
        # Animate in
        Clock.schedule_once(lambda dt: self._animate_in(), 0.1)
        
        # Start progress bar
        if self.duration > 0 and self.show_progress:
            self._start_progress()
        
        # Auto dismiss
        if self.duration > 0:
            Clock.schedule_once(lambda dt: self.dismiss(), self.duration)
    
    def _set_initial_position(self):
        """Set initial off-screen position based on position"""
        margin = dp(20)
        
        if 'top' in self.position:
            self.y = Window.height + self.height
        else:  # bottom
            self.y = -self.height
        
        if 'left' in self.position:
            self.x = margin
        elif 'right' in self.position:
            self.x = Window.width - self.width - margin
        else:  # center
            self.x = (Window.width - self.width) / 2
    
    def _animate_in(self):
        """Animate toast sliding in"""
        target_pos = self._calculate_target_position()
        
        anim = Animation(
            x=target_pos['x'],
            y=target_pos['y'],
            opacity=1,
            duration=0.3,
            t='out_cubic'
        )
        anim.start(self)
    
    def _calculate_target_position(self):
        """Calculate target position for this toast"""
        margin = dp(20)
        spacing = dp(10)
        
        # Get toasts in same position
        toasts_in_position = _active_toasts[self.position]
        index = toasts_in_position.index(self)
        
        # Calculate offset from other toasts
        offset = 0
        for i in range(index):
            if i < len(toasts_in_position):
                offset += toasts_in_position[i].height + spacing
        
        # Calculate position
        if 'top' in self.position:
            y = Window.height - margin - self.height - offset
        else:  # bottom
            y = margin + offset
        
        if 'left' in self.position:
            x = margin
        elif 'right' in self.position:
            x = Window.width - self.width - margin
        else:  # center
            x = (Window.width - self.width) / 2
        
        return {'x': x, 'y': y}
    
    def _start_progress(self):
        """Start progress bar animation"""
        self.progress_value = 1.0
        
        def update_progress(dt):
            self.progress_value -= dt / self.duration
            if self.progress_value <= 0:
                self.progress_value = 0
                return False
            return True
        
        self._progress_event = Clock.schedule_interval(update_progress, 0.016)  # ~60fps
    
    def dismiss(self, *args):
        """Dismiss the toast with animation"""
        # Stop progress
        if self._progress_event:
            Clock.unschedule(self._progress_event)
        
        # Remove from active toasts
        if self in _active_toasts[self.position]:
            _active_toasts[self.position].remove(self)
        
        # Animate out
        if 'top' in self.position:
            target_y = Window.height + self.height
        else:
            target_y = -self.height
        
        anim = Animation(
            y=target_y,
            opacity=0,
            duration=0.2,
            t='in_cubic'
        )
        anim.bind(on_complete=self._remove_widget)
        anim.start(self)
        
        # Reposition other toasts
        self._reposition_toasts()
    
    def _remove_widget(self, *args):
        """Remove widget from window"""
        if self.parent:
            self.parent.remove_widget(self)
    
    def _reposition_toasts(self):
        """Reposition all toasts in the same position"""
        for toast in _active_toasts[self.position]:
            target_pos = toast._calculate_target_position()
            anim = Animation(
                x=target_pos['x'],
                y=target_pos['y'],
                duration=0.2,
                t='out_quad'
            )
            anim.start(toast)


def toast(
    title,
    description="",
    color="blue",
    icon=None,
    duration=3,
    position="top-right",
    closable=True,
    show_progress=True,
    actions=None
):
    """
    Displays a toast notification.

    :param title: The main message to display.
    :param description: Optional description text.
    :param color: The color theme of the toast.
    :param icon: Custom Lucide icon name.
    :param duration: How long the toast stays on screen (in seconds). 0 for persistent.
    :param position: Position of the toast (top-left, top-center, top-right, bottom-left, bottom-center, bottom-right).
    :param closable: Show close button.
    :param show_progress: Show progress bar.
    :param actions: List of action buttons [{'label': 'Action', 'callback': func}].
    """
    # Default icons based on color
    icon_map = {
        "green": "check-circle",
        "red": "x-circle",
        "orange": "alert-triangle",
        "blue": "info",
        "yellow": "alert-circle",
        "purple": "bell",
        "cyan": "message-circle",
    }

    toast_icon = icon if icon is not None else icon_map.get(color, "info")

    toast_widget = UToast(
        title=title,
        description=description,
        color=color,
        icon=toast_icon,
        duration=duration,
        position=position,
        closable=closable,
        show_progress=show_progress,
        actions=actions or []
    )
    toast_widget.show()
    return toast_widget


# Convenience functions
def toast_success(title, description="", **kwargs):
    """Show success toast"""
    return toast(title, description, color="green", icon="check-circle", **kwargs)


def toast_error(title, description="", **kwargs):
    """Show error toast"""
    return toast(title, description, color="red", icon="x-circle", **kwargs)


def toast_warning(title, description="", **kwargs):
    """Show warning toast"""
    return toast(title, description, color="orange", icon="alert-triangle", **kwargs)


def toast_info(title, description="", **kwargs):
    """Show info toast"""
    return toast(title, description, color="blue", icon="info", **kwargs)
