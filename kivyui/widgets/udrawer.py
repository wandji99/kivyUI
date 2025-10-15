from kivy.uix.modalview import ModalView
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.properties import (
    StringProperty,
    NumericProperty,
    ObjectProperty,
    BooleanProperty,
    ListProperty,
    OptionProperty,
    AliasProperty,
)
from kivy.lang import Builder
from kivy.animation import Animation
from kivy.metrics import dp, sp
from kivy.uix.label import Label
from kivy.core.window import Window

from kivyui.widgets.ubutton import UButton
from kivyui.data.colors import get_color_for_variant, get_color
from kivyui.icons.icon_widget import Icon

KV = """
#:import dp kivy.metrics.dp
#:import sp kivy.metrics.sp

<UDrawerContent>:
    orientation: 'vertical'
    padding: 0
    spacing: 0
    canvas.before:
        Color:
            rgba: root.bg_color
        Rectangle:
            pos: self.pos
            size: self.size

<UDrawerHeader>:
    orientation: 'horizontal'
    size_hint_y: None
    height: dp(64)
    padding: dp(20), dp(16), dp(20), dp(16)
    spacing: dp(12)
    canvas.after:
        Color:
            rgba: root.divider_color
        Rectangle:
            pos: self.x, self.y
            size: self.width, dp(1)

<UDrawerHeaderContent>:
    orientation: 'vertical'
    spacing: dp(4)

<UDrawerTitle>:
    size_hint_y: None
    height: self.texture_size[1]
    text_size: self.width, None
    font_size: sp(18)
    bold: True
    color: root.title_color
    halign: 'left'
    valign: 'middle'

<UDrawerDescription>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    font_size: sp(14)
    color: root.description_color
    halign: 'left'
    valign: 'middle'

<UDrawerBody>:
    orientation: 'vertical'
    padding: dp(20)
    spacing: dp(16)
    size_hint_y: None
    height: self.minimum_height

<UDrawerFooter>:
    orientation: 'horizontal'
    size_hint_y: None
    height: self.minimum_height if self.children else 0
    padding: dp(20), dp(16), dp(20), dp(16)
    spacing: dp(8)
    canvas.before:
        Color:
            rgba: root.divider_color
        Rectangle:
            pos: self.x, self.y + self.height - dp(1)
            size: self.width, dp(1)

<UDrawer>:
    background_color: root._backdrop_color
    auto_dismiss: False

    BoxLayout:
        id: content
        orientation: 'vertical'
        size_hint: None, None
        pos_hint: root._initial_pos_hint
        size: root._drawer_size
        canvas.before:
            Color:
                rgba: root._drawer_bg_color
            Rectangle:
                pos: self.pos
                size: self.size
"""

Builder.load_string(KV)


class UDrawerContent(BoxLayout):
    """Contenu principal du drawer"""
    bg_color = ListProperty([1, 1, 1, 1])


class UDrawerHeaderContent(BoxLayout):
    """Contenu du header (titre + description)"""
    pass


class UDrawerTitle(Label):
    """Titre du drawer"""
    title_color = ListProperty([0.1, 0.1, 0.1, 1])


class UDrawerDescription(Label):
    """Description du drawer"""
    description_color = ListProperty([0.5, 0.5, 0.5, 1])


class UDrawerHeader(BoxLayout):
    """Header du drawer"""
    divider_color = ListProperty([0.9, 0.9, 0.9, 1])


class UDrawerBody(BoxLayout):
    """Body du drawer (scrollable)"""
    pass


class UDrawerFooter(BoxLayout):
    """Footer du drawer"""
    divider_color = ListProperty([0.9, 0.9, 0.9, 1])


class UDrawer(ModalView):
    """
    Modern drawer/sidebar widget inspired by NuxtUI
    
    Properties:
        side: Position of drawer ('left', 'right', 'top', 'bottom')
        width: Width in dp for left/right drawers (default: 320)
        height: Height in dp for top/bottom drawers (default: 400)
        color: Theme color (primary, gray, red, etc.)
        title: Header title text
        description: Header description text
        icon: Header icon (Lucide icon name)
        show_close_button: Show close button in header
        overlay: Show backdrop overlay
        close_on_overlay: Close when clicking overlay
        close_on_escape: Close on Escape key
        transition: Animation transition type
    """
    
    # Position and size
    side = OptionProperty("right", options=["left", "right", "top", "bottom"])
    width = NumericProperty(320)  # Width for left/right
    height = NumericProperty(400)  # Height for top/bottom
    
    # Header
    title = StringProperty("")
    description = StringProperty("")
    icon = StringProperty("")
    show_close_button = BooleanProperty(True)
    
    # Colors and style
    color = StringProperty("primary")
    ui = OptionProperty("light", options=["light", "dark"])  # Theme mode
    
    # Behavior
    overlay = BooleanProperty(True)  # Show backdrop
    close_on_overlay = BooleanProperty(True)
    close_on_escape = BooleanProperty(True)
    
    # Animation
    transition = OptionProperty("ease-out", options=["ease-in", "ease-out", "ease-in-out", "linear"])
    duration = NumericProperty(0.25)
    
    # Callbacks
    on_open_callback = ObjectProperty(None, allownone=True)
    on_close_callback = ObjectProperty(None, allownone=True)
    on_dismiss_callback = ObjectProperty(None, allownone=True)
    
    # Internal widgets
    _header_widget = ObjectProperty(None, allownone=True)
    _body_widget = ObjectProperty(None, allownone=True)
    _footer_widget = ObjectProperty(None, allownone=True)
    _scroll_view = ObjectProperty(None, allownone=True)
    _keyboard = ObjectProperty(None, allownone=True)

    def __init__(self, **kwargs):
        # Extract callbacks before super().__init__
        self.on_open_callback = kwargs.pop("on_open", None)
        self.on_close_callback = kwargs.pop("on_close", None)
        self.on_dismiss_callback = kwargs.pop("on_dismiss", None)
        
        super().__init__(**kwargs)
        
        # Bindings
        self.bind(side=self._update_layout)
        self.bind(width=self._update_layout)
        self.bind(height=self._update_layout)
        
        # Create structure
        self._create_structure()

    def _create_structure(self):
        """Create drawer structure"""
        content = self.ids.content
        
        # Header
        if self.title or self.description or self.icon or self.show_close_button:
            self._header_widget = self._create_header()
            content.add_widget(self._header_widget)
        
        # Body (scrollable)
        self._scroll_view = ScrollView(
            bar_width=dp(6),
            bar_color=[0.7, 0.7, 0.7, 0.8],
            bar_inactive_color=[0.7, 0.7, 0.7, 0.4],
            scroll_type=["bars", "content"],
            effect_cls="ScrollEffect"
        )
        self._body_widget = UDrawerBody()
        self._scroll_view.add_widget(self._body_widget)
        content.add_widget(self._scroll_view)
        
        # Footer will be added if needed

    def _create_header(self):
        """Create drawer header"""
        header = UDrawerHeader()
        header.divider_color = self._get_divider_color()
        
        # Icon
        if self.icon:
            icon_widget = Icon(
                icon_name=self.icon,
                size_hint=(None, None),
                size=(dp(24), dp(24))
            )
            icon_widget.icon_color = self._get_icon_color()
            header.add_widget(icon_widget)
        
        # Content (title + description)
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
        
        # Close button
        if self.show_close_button:
            close_btn = UButton(
                icon="x",
                variant="ghost",
                color="gray",
                size_variant="sm",
                square=True,
                on_release=lambda btn: self.dismiss()
            )
            header.add_widget(close_btn)
        
        return header

    def add_content(self, widget):
        """Add widget to drawer body"""
        if self._body_widget:
            self._body_widget.add_widget(widget)
    
    def add_footer(self, *widgets):
        """Add widgets to drawer footer"""
        if not self._footer_widget:
            self._footer_widget = UDrawerFooter()
            self._footer_widget.divider_color = self._get_divider_color()
            self.ids.content.add_widget(self._footer_widget)
        
        for widget in widgets:
            self._footer_widget.add_widget(widget)

    # Color helpers
    def _get_icon_color(self):
        """Get icon color based on theme"""
        if self.ui == "dark":
            return [0.9, 0.9, 0.9, 1]
        return [0.4, 0.4, 0.4, 1]
    
    def _get_title_color(self):
        """Get title color based on theme"""
        if self.ui == "dark":
            return [1, 1, 1, 1]
        return [0.1, 0.1, 0.1, 1]
    
    def _get_description_color(self):
        """Get description color based on theme"""
        if self.ui == "dark":
            return [0.7, 0.7, 0.7, 1]
        return [0.5, 0.5, 0.5, 1]
    
    def _get_divider_color(self):
        """Get divider color based on theme"""
        if self.ui == "dark":
            return [0.3, 0.3, 0.3, 1]
        return [0.9, 0.9, 0.9, 1]
    
    # Computed properties
    def _get_drawer_bg_color(self):
        """Get drawer background color"""
        if self.ui == "dark":
            return [0.1, 0.1, 0.1, 1]
        return [1, 1, 1, 1]
    
    _drawer_bg_color = AliasProperty(_get_drawer_bg_color, None, bind=["ui"])
    
    def _get_backdrop_color(self):
        """Get backdrop overlay color"""
        if not self.overlay:
            return [0, 0, 0, 0]
        if self.ui == "dark":
            return [0, 0, 0, 0.7]
        return [0, 0, 0, 0.5]
    
    _backdrop_color = AliasProperty(_get_backdrop_color, None, bind=["overlay", "ui"])
    
    def _get_drawer_size(self):
        """Get drawer size based on side"""
        if self.side in ["left", "right"]:
            return (self.width, Window.height)
        else:
            return (Window.width, self.height)
    
    _drawer_size = AliasProperty(_get_drawer_size, None, bind=["side", "width", "height"])
    
    def _get_initial_pos_hint(self):
        """Get initial position for animation"""
        positions = {
            "left": {"x": -1, "y": 0},
            "right": {"x": 1, "y": 0},
            "top": {"x": 0, "y": 1},
            "bottom": {"x": 0, "y": -1}
        }
        return positions.get(self.side, {"x": 1, "y": 0})
    
    _initial_pos_hint = AliasProperty(_get_initial_pos_hint, None, bind=["side"])
    
    def _update_layout(self, *args):
        """Update layout when side/size changes"""
        pass

    def on_open(self):
        """Called when drawer opens"""
        self._animate_in()
        
        # Keyboard shortcuts
        if self.close_on_escape:
            self._keyboard = Window.request_keyboard(self._keyboard_closed, self)
            self._keyboard.bind(on_key_down=self._on_keyboard_down)
        
        # Callback
        if self.on_open_callback and callable(self.on_open_callback):
            self.on_open_callback(self)

    def on_touch_down(self, touch):
        """Handle backdrop click"""
        # If click on backdrop (not on content)
        if self.close_on_overlay and self.overlay:
            if not self.ids.content.collide_point(*touch.pos):
                self.dismiss()
                return True
        return super().on_touch_down(touch)

    def _keyboard_closed(self):
        """Called when keyboard is closed"""
        if self._keyboard:
            self._keyboard.unbind(on_key_down=self._on_keyboard_down)
            self._keyboard = None
    
    def _on_keyboard_down(self, keyboard, keycode, text, modifiers):
        """Handle keyboard input"""
        if keycode[1] == "escape":
            self.dismiss()
            return True
        return False

    def dismiss(self, *args, **kwargs):
        """Close the drawer"""
        # Callback on_close
        if self.on_close_callback and callable(self.on_close_callback):
            self.on_close_callback(self)
        
        # Clean up keyboard
        self._keyboard_closed()
        
        # Animate out
        self._animate_out()
    
    def _finish_dismiss(self, *args):
        """Finish dismissing the drawer"""
        # Callback on_dismiss
        if self.on_dismiss_callback and callable(self.on_dismiss_callback):
            self.on_dismiss_callback(self)
        
        super().dismiss(*args)
    
    def _get_transition_type(self):
        """Get animation transition type"""
        transitions = {
            "linear": "linear",
            "ease-in": "in_quad",
            "ease-out": "out_quad",
            "ease-in-out": "in_out_quad"
        }
        return transitions.get(self.transition, "out_quad")
    
    def _animate_in(self):
        """Animate drawer opening"""
        content = self.ids.content
        
        # Set final position
        final_pos = self._get_final_position()
        
        # Animate
        anim = Animation(
            pos_hint=final_pos,
            duration=self.duration,
            t=self._get_transition_type()
        )
        anim.start(content)
    
    def _animate_out(self):
        """Animate drawer closing"""
        content = self.ids.content
        
        # Set initial position (off-screen)
        initial_pos = self._initial_pos_hint
        
        # Animate
        anim = Animation(
            pos_hint=initial_pos,
            duration=self.duration,
            t=self._get_transition_type()
        )
        anim.bind(on_complete=self._finish_dismiss)
        anim.start(content)
    
    def _get_final_position(self):
        """Get final position for drawer"""
        positions = {
            "left": {"x": 0, "y": 0},
            "right": {"right": 1, "y": 0},
            "top": {"x": 0, "top": 1},
            "bottom": {"x": 0, "y": 0}
        }
        return positions.get(self.side, {"right": 1, "y": 0})
