from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivyui.behaviors import HoverBehavior
from kivy.uix.behaviors import ButtonBehavior
from kivy.properties import (
    AliasProperty, StringProperty, OptionProperty, 
    BooleanProperty, NumericProperty
)
from kivyui.data.colors import colors, get_color_for_variant, disabled_colors
from kivy.core.window import Window
from kivy.animation import Animation
import warnings

KV = """
#:import sp kivy.metrics.sp
#:import dp kivy.metrics.dp

<UButton>:
    size_hint_x: 1 if self.block else None
    size_hint_y: None
    width: self.minimum_width if not self.block else 100
    height: self._computed_height
    padding: self._computed_padding
    spacing: self._computed_spacing
    opacity: 0.5 if self.disabled else 1
    
    canvas.before:
        Color:
            rgba: self.fill_color
        RoundedRectangle:
            size: self.width, self.height
            pos: self.pos
            radius: [self._computed_radius]
        Color:
            rgba: self.outline_color
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, self._computed_radius, 100)
            width: 1.5
    
    # Leading icon (left)
    Label:
        text: root._leading_icon_char if root._show_leading_icon else ''
        font_name: 'LucideIcons' if root._is_leading_lucide else 'Roboto'
        color: root.font_color
        font_size: root._icon_size
        size_hint_x: None
        width: self.texture_size[0] if root._show_leading_icon else 0
        opacity: 1 if root._show_leading_icon and root._is_leading_lucide else 0
    
    Widget:
        size_hint_x: None
        width: 0 if not root._show_leading_icon or root._is_leading_lucide else root._icon_size_dp
        canvas:
            Color:
                rgb: root.font_color[:3]
                a: 1 if root._show_leading_icon and not root._is_leading_lucide else 0
            Rectangle:
                pos: self.x, self.center_y-root._icon_size_dp/2
                size: root._icon_size_tuple
                source: root._leading_icon_path if not root._is_leading_lucide else ''
    
    # Loading spinner (replaces leading icon when loading)
    Widget:
        id: spinner
        size_hint_x: None
        width: root._icon_size_dp if root.loading else 0
        opacity: 1 if root.loading else 0
        canvas:
            PushMatrix:
            Rotate:
                angle: root._spinner_angle
                origin: self.center_x, self.center_y
            Color:
                rgba: root.font_color
            Line:
                circle: (self.center_x, self.center_y, root._icon_size_dp/2, 0, 270)
                width: 2
            PopMatrix:
    
    # Text
    Label:
        text: root.text if not root.loading or not root.loading_text else root.loading_text
        color: root.font_color
        font_size: root._computed_font_size
        size_hint_x: None
        width: self.texture_size[0] if root.text else 0
    
    # Trailing icon (right)
    Label:
        text: root._trailing_icon_char if root._show_trailing_icon else ''
        font_name: 'LucideIcons' if root._is_trailing_lucide else 'Roboto'
        color: root.font_color
        font_size: root._icon_size
        size_hint_x: None
        width: self.texture_size[0] if root._show_trailing_icon else 0
        opacity: 1 if root._show_trailing_icon and root._is_trailing_lucide else 0
    
    Widget:
        size_hint_x: None
        width: 0 if not root._show_trailing_icon or root._is_trailing_lucide else root._icon_size_dp
        canvas:
            Color:
                rgb: root.font_color[:3]
                a: 1 if root._show_trailing_icon and not root._is_trailing_lucide else 0
            Rectangle:
                pos: self.x, self.center_y-root._icon_size_dp/2
                size: root._icon_size_tuple
                source: root._trailing_icon_path if not root._is_trailing_lucide else ''
"""


class UButton(HoverBehavior, ButtonBehavior, BoxLayout):
    """
    Modern button widget inspired by NuxtUI
    
    Properties:
        text: Button text
        color: Theme color (green, blue, red, etc.)
        variant: Style variant (solid, outline, ghost, soft, link)
        size: Size variant (xs, sm, md, lg, xl)
        icon: Leading icon (Lucide name or path)
        trailing_icon: Trailing icon (Lucide name or path)
        loading: Show loading spinner
        loading_text: Text to show when loading
        disabled: Disable button
        block: Full width button
        square: Square button (icon only)
        rounded: Fully rounded corners
    """
    
    # Core properties
    text = StringProperty('')
    color = StringProperty('green')
    variant = OptionProperty('solid', options=['solid', 'outline', 'ghost', 'soft', 'link'])
    size_variant = OptionProperty('md', options=['xs', 'sm', 'md', 'lg', 'xl'])
    
    # Icon properties
    icon = StringProperty('')  # Leading icon
    trailing_icon = StringProperty('')  # Trailing icon
    
    # State properties
    loading = BooleanProperty(False)
    loading_text = StringProperty('')
    disabled = BooleanProperty(False)
    
    # Layout properties
    block = BooleanProperty(False)  # Full width
    square = BooleanProperty(False)  # Square shape (for icon-only buttons)
    rounded = BooleanProperty(False)  # Fully rounded
    
    # Internal properties
    _spinner_angle = NumericProperty(0)
    _spinner_anim = None
    
    # Legacy properties (deprecated)
    left_icon = StringProperty('')
    right_icon = StringProperty('')
    font_size = StringProperty('')  # Deprecated, use size instead
    
    def __init__(self, **kwargs):
        # Handle legacy properties with warnings
        if 'left_icon' in kwargs:
            warnings.warn(
                "'left_icon' is deprecated, use 'icon' instead",
                DeprecationWarning,
                stacklevel=2
            )
            if not kwargs.get('icon'):
                kwargs['icon'] = kwargs.pop('left_icon')
            else:
                kwargs.pop('left_icon')
        
        if 'right_icon' in kwargs:
            warnings.warn(
                "'right_icon' is deprecated, use 'trailing_icon' instead",
                DeprecationWarning,
                stacklevel=2
            )
            if not kwargs.get('trailing_icon'):
                kwargs['trailing_icon'] = kwargs.pop('right_icon')
            else:
                kwargs.pop('right_icon')
        
        if 'font_size' in kwargs and kwargs['font_size']:
            warnings.warn(
                "'font_size' is deprecated, use 'size' property instead",
                DeprecationWarning,
                stacklevel=2
            )
        
        super().__init__(**kwargs)
        
        # Start spinner animation if loading
        if self.loading:
            self._start_spinner()
    
    def on_loading(self, instance, value):
        """Handle loading state changes"""
        if value:
            self._start_spinner()
        else:
            self._stop_spinner()
    
    def _start_spinner(self):
        """Start the loading spinner animation"""
        if self._spinner_anim:
            self._spinner_anim.cancel(self)
        self._spinner_anim = Animation(_spinner_angle=360, duration=1)
        self._spinner_anim.bind(on_complete=lambda *args: self._loop_spinner())
        self._spinner_anim.start(self)
    
    def _loop_spinner(self):
        """Loop the spinner animation"""
        if self.loading:
            self._spinner_angle = 0
            self._start_spinner()
    
    def _stop_spinner(self):
        """Stop the loading spinner animation"""
        if self._spinner_anim:
            self._spinner_anim.cancel(self)
            self._spinner_anim = None
        self._spinner_angle = 0
    
    # Size calculations
    def _get_computed_font_size(self):
        """Get font size based on size variant"""
        if self.font_size:  # Legacy support
            return self.font_size
        
        sizes = {
            'xs': '12sp',
            'sm': '14sp',
            'md': '16sp',
            'lg': '18sp',
            'xl': '20sp'
        }
        return sizes.get(self.size_variant, '16sp')
    
    _computed_font_size = AliasProperty(_get_computed_font_size, None, bind=['size_variant', 'font_size'])
    
    def _get_icon_size(self):
        """Get icon size based on size variant"""
        sizes = {
            'xs': '14sp',
            'sm': '16sp',
            'md': '18sp',
            'lg': '20sp',
            'xl': '22sp'
        }
        return sizes.get(self.size_variant, '18sp')
    
    _icon_size = AliasProperty(_get_icon_size, None, bind=['size_variant'])
    
    def _get_icon_size_dp(self):
        """Get icon size in dp for calculations"""
        sizes = {
            'xs': 14,
            'sm': 16,
            'md': 18,
            'lg': 20,
            'xl': 22
        }
        return sizes.get(self.size_variant, 18)
    
    _icon_size_dp = AliasProperty(_get_icon_size_dp, None, bind=['size_variant'])
    
    def _get_icon_size_tuple(self):
        """Get icon size as tuple for Rectangle size"""
        s = self._icon_size_dp
        return (s, s)
    
    _icon_size_tuple = AliasProperty(_get_icon_size_tuple, None, bind=['_icon_size_dp'])
    
    def _get_computed_padding(self):
        """Get padding based on size variant"""
        if self.square:
            # Square buttons have equal padding
            paddings = {
                'xs': [6, 6, 6, 6],
                'sm': [8, 8, 8, 8],
                'md': [10, 10, 10, 10],
                'lg': [12, 12, 12, 12],
                'xl': [14, 14, 14, 14]
            }
        else:
            # Normal buttons have horizontal padding
            paddings = {
                'xs': [8, 4, 8, 4],
                'sm': [12, 6, 12, 6],
                'md': [16, 8, 16, 8],
                'lg': [20, 10, 20, 10],
                'xl': [24, 12, 24, 12]
            }
        return paddings.get(self.size_variant, [16, 8, 16, 8])
    
    _computed_padding = AliasProperty(_get_computed_padding, None, bind=['size_variant', 'square'])
    
    def _get_computed_spacing(self):
        """Get spacing between icon and text"""
        if not self.text or (not self.icon and not self.trailing_icon and not self.loading):
            return 0
        
        spacings = {
            'xs': 4,
            'sm': 6,
            'md': 8,
            'lg': 10,
            'xl': 12
        }
        return spacings.get(self.size_variant, 8)
    
    _computed_spacing = AliasProperty(_get_computed_spacing, None, bind=['size_variant', 'text', 'icon', 'trailing_icon', 'loading'])
    
    def _get_computed_radius(self):
        """Get border radius"""
        if self.rounded:
            return 999  # Fully rounded
        
        radii = {
            'xs': 6,
            'sm': 8,
            'md': 10,
            'lg': 12,
            'xl': 14
        }
        return radii.get(self.size_variant, 10)
    
    _computed_radius = AliasProperty(_get_computed_radius, None, bind=['size_variant', 'rounded'])
    
    def _get_computed_height(self):
        """Get button height based on size variant"""
        heights = {
            'xs': 28,
            'sm': 32,
            'md': 40,
            'lg': 48,
            'xl': 56
        }
        return heights.get(self.size_variant, 40)
    
    _computed_height = AliasProperty(_get_computed_height, None, bind=['size_variant'])
    
    # Icon detection and handling
    def _is_lucide_icon(self, icon_value):
        """Check if icon is a Lucide icon name (not a file path)"""
        if not icon_value:
            return False
        # If it contains a path separator or extension, it's a file
        if '/' in icon_value or '\\' in icon_value or '.' in icon_value:
            return False
        # Otherwise, assume it's a Lucide icon name
        return True
    
    def _get_icon_char(self, icon_value):
        """Get the unicode character for Lucide icon"""
        if self._is_lucide_icon(icon_value):
            try:
                from kivyui.icons import icon
                return icon(icon_value)
            except (ImportError, KeyError) as e:
                print(f"Warning: Icon '{icon_value}' not found: {e}")
                return '❓'
        return ''
    
    def _get_icon_path(self, icon_value):
        """Get the file path for PNG icon"""
        if not self._is_lucide_icon(icon_value) and icon_value:
            # If it's already a full path, use it
            if '/' in icon_value or '\\' in icon_value:
                return icon_value
            # Otherwise, assume it's in the icons folder
            return f'kivyui/data/icons/{icon_value}'
        return ''
    
    # Leading icon properties
    def _get_is_leading_lucide(self):
        return self._is_lucide_icon(self.icon)
    
    _is_leading_lucide = AliasProperty(_get_is_leading_lucide, None, bind=['icon'])
    
    def _get_leading_icon_char(self):
        return self._get_icon_char(self.icon)
    
    _leading_icon_char = AliasProperty(_get_leading_icon_char, None, bind=['icon'])
    
    def _get_leading_icon_path(self):
        return self._get_icon_path(self.icon)
    
    _leading_icon_path = AliasProperty(_get_leading_icon_path, None, bind=['icon'])
    
    def _get_show_leading_icon(self):
        return bool(self.icon and not self.loading)
    
    _show_leading_icon = AliasProperty(_get_show_leading_icon, None, bind=['icon', 'loading'])
    
    # Trailing icon properties
    def _get_is_trailing_lucide(self):
        return self._is_lucide_icon(self.trailing_icon)
    
    _is_trailing_lucide = AliasProperty(_get_is_trailing_lucide, None, bind=['trailing_icon'])
    
    def _get_trailing_icon_char(self):
        return self._get_icon_char(self.trailing_icon)
    
    _trailing_icon_char = AliasProperty(_get_trailing_icon_char, None, bind=['trailing_icon'])
    
    def _get_trailing_icon_path(self):
        return self._get_icon_path(self.trailing_icon)
    
    _trailing_icon_path = AliasProperty(_get_trailing_icon_path, None, bind=['trailing_icon'])
    
    def _get_show_trailing_icon(self):
        return bool(self.trailing_icon)
    
    _show_trailing_icon = AliasProperty(_get_show_trailing_icon, None, bind=['trailing_icon'])
    
    # Color properties (using new helper)
    def _get_font_color(self):
        """Get text/icon color based on variant"""
        state = 'disabled' if self.disabled else 'normal'
        color_dict = get_color_for_variant(self.color, self.variant, state, self.hovered)
        return color_dict['text']
    
    font_color = AliasProperty(_get_font_color, None, bind=['color', 'hovered', 'variant', 'disabled'])
    
    def _get_fill_color(self):
        """Get background color based on variant and state"""
        state = 'disabled' if self.disabled else 'normal'
        color_dict = get_color_for_variant(self.color, self.variant, state, self.hovered)
        return color_dict['bg']
    
    fill_color = AliasProperty(_get_fill_color, None, bind=['color', 'hovered', 'variant', 'disabled'])
    
    def _get_outline_color(self):
        """Get border color based on variant"""
        state = 'disabled' if self.disabled else 'normal'
        color_dict = get_color_for_variant(self.color, self.variant, state, self.hovered)
        return color_dict['border']
    
    outline_color = AliasProperty(_get_outline_color, None, bind=['color', 'variant', 'disabled'])
    
    # Hover behavior
    def on_enter(self, *args):
        """Handle mouse enter"""
        if not self.disabled:
            Window.set_system_cursor('hand')
    
    def on_leave(self, *args):
        """Handle mouse leave"""
        Window.set_system_cursor('arrow')
    
    def on_touch_down(self, touch):
        """Override to prevent interaction when disabled"""
        if self.disabled or self.loading:
            return False
        return super().on_touch_down(touch)


Builder.load_string(KV)
