"""
Test de débogage pour ULoadingBar
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets.uloading import ULoadingBar


class TestBarApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Titre
        layout.add_widget(Label(
            text="Test ULoadingBar",
            size_hint_y=None,
            height=40,
            font_size=20
        ))
        
        # Test 1: Bar directe
        layout.add_widget(Label(
            text="Test 1: ULoadingBar directe",
            size_hint_y=None,
            height=30
        ))
        
        bar1 = ULoadingBar(
            bar_color=[0, 1, 0, 1],
            bar_bg_color=[0, 1, 0, 0.2],
            size_hint_y=None,
            height=dp(4)
        )
        layout.add_widget(bar1)
        
        # Debug info
        def print_size(*args):
            print(f"Bar1 size: {bar1.size}, pos: {bar1.pos}, bar_width: {bar1.bar_width}")
        
        bar1.bind(size=print_size, bar_width=print_size)
        
        # Test 2: Bar dans un container
        layout.add_widget(Label(
            text="Test 2: Bar dans BoxLayout",
            size_hint_y=None,
            height=30
        ))
        
        container = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(50),
            padding=[10, 10]
        )
        
        bar2 = ULoadingBar(
            bar_color=[1, 0, 0, 1],
            bar_bg_color=[1, 0, 0, 0.2],
            size_hint_y=None,
            height=dp(4)
        )
        container.add_widget(bar2)
        layout.add_widget(container)
        
        def print_size2(*args):
            print(f"Bar2 size: {bar2.size}, pos: {bar2.pos}, bar_width: {bar2.bar_width}")
        
        bar2.bind(size=print_size2, bar_width=print_size2)
        
        return layout


if __name__ == '__main__':
    TestBarApp().run()
