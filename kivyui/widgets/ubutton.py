from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivyui.behaviors import HoverBehavior
from kivy.uix.behaviors import ButtonBehavior
from kivy.properties import AliasProperty, StringProperty, ListProperty, BooleanProperty
from kivyui.data.colors import colors
from kivy.core.window import Window

KV = """
#:import sp kivy.metrics.sp

<UButton>:
    padding: [0,0,0,0] if '' in [self.icon, self.text] else [10,0,0,0]
    spacing: 8 if self.icon and self.text else 0
    canvas.before:
        Color:
            rgba: self.fill_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [10] if not self.rounded else [self.height/2]
        Color:
            rgba: self.outline_color
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, 10 if not self.rounded else self.height/2, 100)
    
    # Left icon (Lucide or PNG)
    Label:
        text: root._icon_char if root._is_lucide_icon else ''
        font_name: 'LucideIcons' if root._is_lucide_icon else 'Roboto'
        color: root.font_color
        font_size: root.font_size
        size_hint_x: None
        width: self.texture_size[0] if root.icon else 0
        opacity: 1 if root.icon and root._is_lucide_icon else 0
    
    Widget:
        size_hint_x: None
        width: 0 if not root.icon or root._is_lucide_icon else self.height
        canvas:
            Color:
                rgb: root.font_color[:3]
                a: 1 if root.icon and not root._is_lucide_icon else 0
            Rectangle:
                pos: self.x, self.center_y-sp(root.font_size[:-2])/2
                size: sp(root.font_size[:-2]), sp(root.font_size[:-2])
                source: root._icon_path if not root._is_lucide_icon else ''
    
    # Text
    Label:
        text: root.text
        color: root.font_color
        font_size: root.font_size
"""


class UButton(HoverBehavior,ButtonBehavior,BoxLayout):
    rounded = BooleanProperty(False)
    font_size = StringProperty("20sp")
    text = StringProperty('')
    color = StringProperty('green')
    variant = StringProperty('solid')
    icon = StringProperty('')  # Unified icon property (Lucide name or PNG path)
    
    # Legacy properties (deprecated but kept for compatibility)
    left_icon = StringProperty('')
    right_icon = StringProperty('')
    
    def __init__(self, **kwargs):
        # Handle legacy left_icon/right_icon
        if 'left_icon' in kwargs and not kwargs.get('icon'):
            kwargs['icon'] = kwargs.pop('left_icon')
        if 'right_icon' in kwargs:
            kwargs.pop('right_icon')  # Remove right_icon, not supported in new version
        
        super().__init__(**kwargs)
    
    def _is_lucide(self):
        """Check if icon is a Lucide icon name (not a file path)"""
        if not self.icon:
            return False
        # If it contains a path separator or extension, it's a file
        if '/' in self.icon or '\\' in self.icon or '.' in self.icon:
            return False
        # Otherwise, assume it's a Lucide icon name
        return True
    
    _is_lucide_icon = AliasProperty(_is_lucide, None, bind=['icon'])
    
    def _get_icon_char(self):
        """Get the unicode character for Lucide icon"""
        if self._is_lucide_icon:
            try:
                from kivyui.icons import icon
                return icon(self.icon)
            except:
                return '?'
        return ''
    
    _icon_char = AliasProperty(_get_icon_char, None, bind=['icon', '_is_lucide_icon'])
    
    def _get_icon_path(self):
        """Get the file path for PNG icon"""
        if not self._is_lucide_icon and self.icon:
            # If it's already a full path, use it
            if '/' in self.icon or '\\' in self.icon:
                return self.icon
            # Otherwise, assume it's in the icons folder
            return f'kivyui/data/icons/{self.icon}'
        return ''
    
    _icon_path = AliasProperty(_get_icon_path, None, bind=['icon', '_is_lucide_icon'])

    def _get_font_color(self):
        if self.variant == 'solid':
            return colors.get(self.color).get('font')
        else:
            return colors.get(self.color).get('fill')

    font_color = AliasProperty(_get_font_color, None, bind=['color','hovered','variant'])

    def _get_fill_color(self):
        if self.hovered:
            if self.variant in ['outline', 'ghost']:
                fill = 'outline_hover'
            else:
                fill = 'fill_hover'
        if not self.hovered:
            if self.variant in ['outline', 'ghost']:
                return [0,0,0,0]
            else:
                fill = 'fill'
        return colors.get(self.color).get(fill)

    fill_color = AliasProperty(_get_fill_color, None, bind=['color','hovered','variant'])

    def _get_outline_color(self):
        if self.variant == 'outline':
            return colors.get(self.color).get('fill')
        else:
            return [0,0,0,0]

    outline_color = AliasProperty(_get_outline_color, None, bind=['color'])

    def on_enter(self, *args):
        Window.set_system_cursor('hand')

    def on_leave(self, *args):
        Window.set_system_cursor('arrow')

Builder.load_string(KV)
