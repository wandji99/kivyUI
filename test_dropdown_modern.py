"""
Test moderne pour UDropdown
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets.udropdown import UDropdown


class TestDropdownModernApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        
        # Header
        layout.add_widget(Label(
            text='🎨 UDropdown - Test moderne',
            size_hint_y=None,
            height=dp(50),
            font_size='24sp',
            bold=True
        ))
        
        # Section 1: Simple dropdown
        layout.add_widget(self.create_simple_section())
        
        # Section 2: With icons
        layout.add_widget(self.create_icons_section())
        
        # Section 3: With descriptions
        layout.add_widget(self.create_descriptions_section())
        
        # Section 4: With shortcuts
        layout.add_widget(self.create_shortcuts_section())
        
        # Section 5: With dividers
        layout.add_widget(self.create_dividers_section())
        
        return layout
    
    def create_simple_section(self):
        """Simple dropdown"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(100), spacing=dp(10))
        
        section.add_widget(Label(
            text='Simple Dropdown',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        dropdown = UDropdown(
            text='Options',
            items=[
                {'label': 'Option 1', 'callback': lambda: print("Option 1")},
                {'label': 'Option 2', 'callback': lambda: print("Option 2")},
                {'label': 'Option 3', 'callback': lambda: print("Option 3")},
            ],
            color='blue',
            size_hint=(None, None),
            size=(dp(150), dp(40))
        )
        section.add_widget(dropdown)
        
        return section
    
    def create_icons_section(self):
        """Dropdown with icons"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(100), spacing=dp(10))
        
        section.add_widget(Label(
            text='With Icons',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        dropdown = UDropdown(
            text='Actions',
            icon='zap',
            items=[
                {'label': 'Edit', 'icon': 'edit', 'callback': lambda: print("Edit")},
                {'label': 'Copy', 'icon': 'copy', 'callback': lambda: print("Copy")},
                {'label': 'Delete', 'icon': 'trash-2', 'callback': lambda: print("Delete")},
            ],
            color='purple',
            size_hint=(None, None),
            size=(dp(150), dp(40))
        )
        section.add_widget(dropdown)
        
        return section
    
    def create_descriptions_section(self):
        """Dropdown with descriptions"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(100), spacing=dp(10))
        
        section.add_widget(Label(
            text='With Descriptions',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        dropdown = UDropdown(
            text='Settings',
            icon='settings',
            items=[
                {'label': 'Profile', 'icon': 'user', 'description': 'Manage your profile', 'callback': lambda: print("Profile")},
                {'label': 'Preferences', 'icon': 'sliders', 'description': 'App preferences', 'callback': lambda: print("Preferences")},
                {'label': 'Security', 'icon': 'shield', 'description': 'Security settings', 'callback': lambda: print("Security")},
            ],
            color='cyan',
            menu_width=dp(250),
            size_hint=(None, None),
            size=(dp(150), dp(40))
        )
        section.add_widget(dropdown)
        
        return section
    
    def create_shortcuts_section(self):
        """Dropdown with keyboard shortcuts"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(100), spacing=dp(10))
        
        section.add_widget(Label(
            text='With Shortcuts',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        dropdown = UDropdown(
            text='File',
            items=[
                {'label': 'New', 'icon': 'file-plus', 'shortcut': 'Ctrl+N', 'callback': lambda: print("New")},
                {'label': 'Open', 'icon': 'folder-open', 'shortcut': 'Ctrl+O', 'callback': lambda: print("Open")},
                {'label': 'Save', 'icon': 'save', 'shortcut': 'Ctrl+S', 'callback': lambda: print("Save")},
            ],
            color='green',
            menu_width=dp(220),
            size_hint=(None, None),
            size=(dp(120), dp(40))
        )
        section.add_widget(dropdown)
        
        return section
    
    def create_dividers_section(self):
        """Dropdown with dividers and disabled items"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(100), spacing=dp(10))
        
        section.add_widget(Label(
            text='With Dividers & Disabled',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        dropdown = UDropdown(
            text='Menu',
            items=[
                {'label': 'Dashboard', 'icon': 'home', 'callback': lambda: print("Dashboard")},
                {'label': 'Analytics', 'icon': 'bar-chart', 'callback': lambda: print("Analytics")},
                {'type': 'divider'},
                {'label': 'Settings', 'icon': 'settings', 'callback': lambda: print("Settings")},
                {'label': 'Help', 'icon': 'help-circle', 'callback': lambda: print("Help")},
                {'type': 'divider'},
                {'label': 'Logout', 'icon': 'log-out', 'disabled': True, 'callback': lambda: print("Logout")},
            ],
            color='red',
            size_hint=(None, None),
            size=(dp(150), dp(40))
        )
        section.add_widget(dropdown)
        
        return section


if __name__ == '__main__':
    TestDropdownModernApp().run()
