from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.dropdown import DropDown
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.uix.behaviors import ButtonBehavior
from kivy.properties import (
    StringProperty,
    NumericProperty,
    ListProperty,
    BooleanProperty,
    ObjectProperty,
)
from kivy.metrics import dp
from kivy.animation import Animation
from kivy.clock import Clock
from kivyui.data.colors import colors
from kivyui.behaviors import HoverBehavior
from kivyui.icons import Icon
from kivyui.widgets.ubutton import UButton

KV = """
<UDropdownMenu>:
    size_hint: None, None
    width: dp(200)
    auto_width: False
    canvas.before:
        Color:
            rgba: root.background_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [dp(8)]
        Color:
            rgba: root.border_color
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, dp(8), dp(8), dp(8), dp(8), 100)
            width: 1

<UDropdownItem>:
    size_hint_y: None
    height: dp(40)
    padding: [dp(12), dp(8), dp(12), dp(8)]
    spacing: dp(10)
    canvas.before:
        Color:
            rgba: root.item_bg_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [dp(4)]
    
    # Icon container
    BoxLayout:
        id: icon_container
        size_hint: None, None
        size: self.minimum_size
    
    # Text container (label + description)
    BoxLayout:
        orientation: 'vertical'
        spacing: dp(2)
        
        Label:
            text: root.label
            color: root.text_color
            font_size: dp(14)
            size_hint_y: None
            height: self.texture_size[1]
            text_size: self.width, None
            halign: 'left'
            valign: 'middle'
        
        Label:
            text: root.description
            color: root.description_color
            font_size: dp(12)
            size_hint_y: None
            height: self.texture_size[1] if self.text else 0
            text_size: self.width, None
            halign: 'left'
            valign: 'middle'
    
    # Shortcut/trailing container
    BoxLayout:
        id: trailing_container
        size_hint: None, None
        size: self.minimum_size

<UDropdownDivider>:
    size_hint_y: None
    height: dp(9)
    canvas:
        Color:
            rgba: root.divider_color
        Rectangle:
            pos: self.x + dp(12), self.center_y
            size: self.width - dp(24), dp(1)
"""

Builder.load_string(KV)


class UDropdownDivider(Widget):
    """Divider between dropdown items"""
    divider_color = ListProperty([0.3, 0.3, 0.3, 1])


class UDropdownItem(HoverBehavior, ButtonBehavior, BoxLayout):
    """
    Dropdown menu item
    
    Properties:
    - label: Main text
    - description: Optional description
    - icon: Lucide icon name
    - shortcut: Keyboard shortcut text
    - disabled: Disable the item
    - callback: Function to call on click
    - dropdown_menu: Reference to parent dropdown
    """
    
    label = StringProperty('')
    description = StringProperty('')
    icon = StringProperty('')
    shortcut = StringProperty('')
    disabled = BooleanProperty(False)
    callback = ObjectProperty(None)
    dropdown_menu = ObjectProperty(None)
    
    # Colors
    item_bg_color = ListProperty([0, 0, 0, 0])
    text_color = ListProperty([1, 1, 1, 1])
    description_color = ListProperty([0.6, 0.6, 0.6, 1])
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(hovered=self._update_colors)
        self.bind(disabled=self._update_colors)
        Clock.schedule_once(self._setup_ui, 0)
        self._update_colors()
    
    def _setup_ui(self, dt):
        """Setup icon and shortcut"""
        # Icon
        if self.icon:
            icon_container = self.ids.icon_container
            icon_widget = Icon(
                self.icon,
                size=18,
                color=self.text_color
            )
            icon_container.add_widget(icon_widget)
        
        # Shortcut
        if self.shortcut:
            trailing_container = self.ids.trailing_container
            shortcut_label = Label(
                text=self.shortcut,
                color=self.description_color,
                font_size=dp(12),
                size_hint=(None, None),
                size=(dp(60), dp(20))
            )
            trailing_container.add_widget(shortcut_label)
    
    def _update_colors(self, *args):
        """Update colors based on state"""
        if self.disabled:
            self.item_bg_color = [0, 0, 0, 0]
            self.text_color = [0.4, 0.4, 0.4, 1]
            self.description_color = [0.3, 0.3, 0.3, 1]
        elif self.hovered:
            self.item_bg_color = [0.15, 0.15, 0.15, 1]
            self.text_color = [1, 1, 1, 1]
            self.description_color = [0.7, 0.7, 0.7, 1]
        else:
            self.item_bg_color = [0, 0, 0, 0]
            self.text_color = [0.9, 0.9, 0.9, 1]
            self.description_color = [0.6, 0.6, 0.6, 1]
    
    def on_release(self):
        """Handle click"""
        if not self.disabled:
            # Call callback if provided
            if self.callback:
                self.callback()
            
            # Close the dropdown
            if self.dropdown_menu:
                self.dropdown_menu.dismiss()


class UDropdownMenu(DropDown):
    """
    Dropdown menu container
    """
    background_color = ListProperty([0.1, 0.1, 0.1, 1])
    border_color = ListProperty([0.3, 0.3, 0.3, 1])
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Create our own container for items
        self.items_container = BoxLayout(
            orientation='vertical',
            spacing=dp(2),
            padding=dp(4),
            size_hint_y=None
        )
        self.items_container.bind(minimum_height=self.items_container.setter('height'))
        # Add to DropDown's container
        super().add_widget(self.items_container)
    
    def add_item(self, label, **kwargs):
        """Add a menu item"""
        item = UDropdownItem(label=label, dropdown_menu=self, **kwargs)
        self.items_container.add_widget(item)
        return item
    
    def add_divider(self):
        """Add a divider"""
        divider = UDropdownDivider()
        self.items_container.add_widget(divider)
        return divider


class UDropdown(UButton):
    """
    Dropdown button with menu
    
    Modern dropdown menu inspired by NuxtUI
    """
    
    items = ListProperty([])
    menu_width = NumericProperty(dp(200))
    
    def __init__(self, **kwargs):
        # Set default icon if not provided
        if 'icon' not in kwargs and 'right_icon' not in kwargs:
            kwargs['right_icon'] = 'chevron-down'
        
        super().__init__(**kwargs)
        
        self.dropdown = UDropdownMenu()
        self.dropdown.width = self.menu_width
        self.bind(items=self._build_menu)
        self.bind(menu_width=lambda i, v: setattr(self.dropdown, 'width', v))
        
        # Build menu if items provided
        if self.items:
            self._build_menu()
    
    def _build_menu(self, *args):
        """Build menu from items list"""
        self.dropdown.items_container.clear_widgets()
        
        for item in self.items:
            if isinstance(item, str):
                # Simple string item
                self.dropdown.add_item(item)
            elif isinstance(item, dict):
                item_type = item.get('type', 'item')
                
                if item_type == 'divider':
                    self.dropdown.add_divider()
                else:
                    # Full item with properties
                    self.dropdown.add_item(
                        label=item.get('label', ''),
                        description=item.get('description', ''),
                        icon=item.get('icon', ''),
                        shortcut=item.get('shortcut', ''),
                        disabled=item.get('disabled', False),
                        callback=item.get('callback', None)
                    )
    
    def add_item(self, label, **kwargs):
        """Add item programmatically"""
        return self.dropdown.add_item(label, **kwargs)
    
    def add_divider(self):
        """Add divider programmatically"""
        return self.dropdown.add_divider()
    
    def on_release(self):
        """Open dropdown menu"""
        self.dropdown.open(self)


# Alias for backward compatibility
UDropDown = UDropdown
