"""
Test moderne pour UToast avec toutes les nouvelles fonctionnalités
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets import UButton
from kivyui.widgets.utoast import (
    toast,
    toast_success,
    toast_error,
    toast_warning,
    toast_info
)


class TestToastModernApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        
        # Header
        layout.add_widget(Label(
            text='🎨 UToast - Test moderne',
            size_hint_y=None,
            height=dp(50),
            font_size='24sp',
            bold=True
        ))
        
        # Section 1: Basic toasts
        layout.add_widget(self.create_basic_section())
        
        # Section 2: Positions
        layout.add_widget(self.create_positions_section())
        
        # Section 3: With descriptions
        layout.add_widget(self.create_descriptions_section())
        
        # Section 4: With actions
        layout.add_widget(self.create_actions_section())
        
        # Section 5: Advanced
        layout.add_widget(self.create_advanced_section())
        
        return layout
    
    def create_basic_section(self):
        """Section pour tester les toasts basiques"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150), spacing=dp(10))
        
        section.add_widget(Label(
            text='Basic Toasts',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        buttons = GridLayout(cols=2, spacing=dp(10), size_hint_y=None, height=dp(100))
        
        # Success
        btn1 = UButton(
            text='Success',
            icon='check-circle',
            color='green',
            size_hint_y=None,
            height=dp(40)
        )
        btn1.bind(on_release=lambda x: toast_success("Operation successful!"))
        buttons.add_widget(btn1)
        
        # Error
        btn2 = UButton(
            text='Error',
            icon='x-circle',
            color='red',
            size_hint_y=None,
            height=dp(40)
        )
        btn2.bind(on_release=lambda x: toast_error("Something went wrong!"))
        buttons.add_widget(btn2)
        
        # Warning
        btn3 = UButton(
            text='Warning',
            icon='alert-triangle',
            color='orange',
            size_hint_y=None,
            height=dp(40)
        )
        btn3.bind(on_release=lambda x: toast_warning("Please be careful!"))
        buttons.add_widget(btn3)
        
        # Info
        btn4 = UButton(
            text='Info',
            icon='info',
            color='blue',
            size_hint_y=None,
            height=dp(40)
        )
        btn4.bind(on_release=lambda x: toast_info("Here's some information"))
        buttons.add_widget(btn4)
        
        section.add_widget(buttons)
        return section
    
    def create_positions_section(self):
        """Section pour tester les positions"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(200), spacing=dp(10))
        
        section.add_widget(Label(
            text='Positions',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        buttons = GridLayout(cols=3, spacing=dp(10), size_hint_y=None, height=dp(150))
        
        positions = [
            ('top-left', 'Top Left'),
            ('top-center', 'Top Center'),
            ('top-right', 'Top Right'),
            ('bottom-left', 'Bottom Left'),
            ('bottom-center', 'Bottom Center'),
            ('bottom-right', 'Bottom Right'),
        ]
        
        for pos, label in positions:
            btn = UButton(
                text=label,
                color='purple',
                variant='outline',
                size_hint_y=None,
                height=dp(40)
            )
            btn.bind(on_release=lambda x, p=pos, l=label: toast(
                f"{l} Toast",
                position=p,
                color='purple'
            ))
            buttons.add_widget(btn)
        
        section.add_widget(buttons)
        return section
    
    def create_descriptions_section(self):
        """Section pour tester avec descriptions"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150), spacing=dp(10))
        
        section.add_widget(Label(
            text='With Descriptions',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(100))
        
        # Success with description
        btn1 = UButton(
            text='Success + Desc',
            icon='check-circle',
            color='green',
            size_hint_y=None,
            height=dp(40)
        )
        btn1.bind(on_release=lambda x: toast_success(
            "File uploaded",
            "Your file has been uploaded successfully"
        ))
        buttons.add_widget(btn1)
        
        # Error with description
        btn2 = UButton(
            text='Error + Desc',
            icon='x-circle',
            color='red',
            size_hint_y=None,
            height=dp(40)
        )
        btn2.bind(on_release=lambda x: toast_error(
            "Upload failed",
            "The file size exceeds the maximum limit"
        ))
        buttons.add_widget(btn2)
        
        # Info with description
        btn3 = UButton(
            text='Info + Desc',
            icon='info',
            color='cyan',
            size_hint_y=None,
            height=dp(40)
        )
        btn3.bind(on_release=lambda x: toast_info(
            "New update available",
            "Version 2.0 is now available for download"
        ))
        buttons.add_widget(btn3)
        
        section.add_widget(buttons)
        return section
    
    def create_actions_section(self):
        """Section pour tester avec actions"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150), spacing=dp(10))
        
        section.add_widget(Label(
            text='With Actions',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(100))
        
        # Single action
        btn1 = UButton(
            text='Single Action',
            icon='zap',
            color='violet',
            size_hint_y=None,
            height=dp(40)
        )
        btn1.bind(on_release=lambda x: toast(
            "New message",
            "You have a new message from John",
            color='violet',
            icon='mail',
            actions=[
                {'label': 'View', 'callback': lambda: print("✓ View clicked")}
            ]
        ))
        buttons.add_widget(btn1)
        
        # Multiple actions
        btn2 = UButton(
            text='Multiple Actions',
            icon='bell',
            color='indigo',
            size_hint_y=None,
            height=dp(40)
        )
        btn2.bind(on_release=lambda x: toast(
            "Friend request",
            "Alice wants to connect with you",
            color='indigo',
            icon='user-plus',
            actions=[
                {'label': 'Accept', 'callback': lambda: print("✓ Accepted")},
                {'label': 'Decline', 'callback': lambda: print("✗ Declined")}
            ]
        ))
        buttons.add_widget(btn2)
        
        section.add_widget(buttons)
        return section
    
    def create_advanced_section(self):
        """Section pour tester les fonctionnalités avancées"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150), spacing=dp(10))
        
        section.add_widget(Label(
            text='Advanced Features',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        buttons = GridLayout(cols=2, spacing=dp(10), size_hint_y=None, height=dp(100))
        
        # Persistent (no auto-dismiss)
        btn1 = UButton(
            text='Persistent',
            icon='pin',
            color='stone',
            size_hint_y=None,
            height=dp(40)
        )
        btn1.bind(on_release=lambda x: toast(
            "Persistent toast",
            "This won't auto-dismiss",
            duration=0,
            color='stone'
        ))
        buttons.add_widget(btn1)
        
        # No close button
        btn2 = UButton(
            text='No Close Button',
            icon='lock',
            color='red',
            variant='outline',
            size_hint_y=None,
            height=dp(40)
        )
        btn2.bind(on_release=lambda x: toast(
            "Auto-dismiss only",
            "No close button",
            closable=False,
            color='red',
            duration=2
        ))
        buttons.add_widget(btn2)
        
        # No progress bar
        btn3 = UButton(
            text='No Progress',
            icon='minus-circle',
            color='orange',
            variant='outline',
            size_hint_y=None,
            height=dp(40)
        )
        btn3.bind(on_release=lambda x: toast(
            "No progress bar",
            "Clean look",
            show_progress=False,
            color='orange'
        ))
        buttons.add_widget(btn3)
        
        # Long duration
        btn4 = UButton(
            text='Long Duration (10s)',
            icon='clock',
            color='blue',
            size_hint_y=None,
            height=dp(40)
        )
        btn4.bind(on_release=lambda x: toast(
            "Long toast",
            "This will stay for 10 seconds",
            duration=10,
            color='blue'
        ))
        buttons.add_widget(btn4)
        
        section.add_widget(buttons)
        return section


if __name__ == '__main__':
    TestToastModernApp().run()
