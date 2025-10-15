"""
Simple test for UDrawer v2
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets.udrawer import UDrawer
from kivyui.widgets.ubutton import UButton


class SimpleDrawerApp(App):
    def build(self):
        root = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(16))
        
        title = Label(
            text='UDrawer v2 - Simple Test',
            size_hint_y=None,
            height=dp(40),
            font_size='20sp',
            bold=True
        )
        root.add_widget(title)
        
        btn = UButton(
            text="Open Drawer",
            icon="menu",
            color="blue",
            on_release=lambda x: self.show_drawer()
        )
        root.add_widget(btn)
        
        return root
    
    def show_drawer(self):
        """Show a simple drawer"""
        drawer = UDrawer(
            side="right",
            title="Test Drawer",
            description="This is a test",
            icon="settings",
            width=320
        )
        
        # Add simple content
        content = Label(
            text="Hello from drawer!",
            size_hint_y=None,
            height=dp(100)
        )
        drawer.add_content(content)
        drawer.open()


if __name__ == '__main__':
    SimpleDrawerApp().run()
