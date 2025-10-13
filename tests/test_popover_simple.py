"""
Test simple pour vérifier que le popover s'ouvre
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets import UButton, UPopover


class SimplePopoverApp(App):
    def build(self):
        root = BoxLayout(orientation="vertical", padding=dp(50), spacing=dp(20))

        title = Label(
            text="Test Simple Popover",
            size_hint_y=None,
            height=dp(50),
            font_size="24sp",
        )
        root.add_widget(title)

        # Test button
        btn = UButton(
            text="Top",
            color="blue",
            variant="outline",
            size_hint=(None, None),
            size=(dp(150), dp(50)),
        )

        # Popover
        popover = UPopover(
            trigger=btn,
            mode="top",
            arrow=True,
            color="blue",
            variant="elevated",
            card_size=(dp(220), dp(120)),
        )

        content = Label(
            text="Contenu du popover",
            color=(1, 1, 1, 1),
        )
        popover.body.add_widget(content)

        # Debug
        def on_btn_click(instance):
            print("🔵 Button clicked")
            popover.open()

        def on_popover_open(instance):
            print("✅ Popover opened")
            print(f"   Card pos: {popover.ids.card.pos}")
            print(f"   Card opacity: {popover.ids.card.opacity}")
            print(f"   Modal opacity: {popover.opacity}")

        btn.bind(on_release=on_btn_click)
        popover.bind(on_open=on_popover_open)

        root.add_widget(btn)

        return root


if __name__ == "__main__":
    SimplePopoverApp().run()
