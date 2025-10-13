"""
Test pour reproduire le problème de main.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets import UButton, UPopover


class MainPopoverTestApp(App):
    def build(self):
        root = BoxLayout(orientation="vertical", padding=dp(30), spacing=dp(20))
        root1 = FloatLayout()
        # root.add_widget(root1)

        title = Label(
            text="Test Main.py Popover Issue",
            size_hint_y=None,
            height=dp(50),
            font_size="20sp",
        )
        root.add_widget(title)

        modes_box = BoxLayout(size_hint_y=None, height=50, spacing=10)

        for mode in ["top", "bottom", "left", "right"]:
            btn = UButton(
                text=mode.capitalize(),
                color="blue",
                variant="outline",
                size_hint_x=None,
                width=110,
            )

            popover = UPopover(
                trigger=btn,
                mode=mode,
                arrow=True,
                color="blue",
                variant="elevated",
                card_size=(dp(220), dp(120)),
            )

            print(f"Creating popover for {mode}")
            print(f"  popover.body = {popover.body}")
            print(f"  popover.open = {popover.open}")
            print(f"  callable(popover.open) = {callable(popover.open)}")

            content = BoxLayout(orientation="vertical", spacing=dp(8))
            content.add_widget(
                Label(
                    text=f"Popover en mode {mode}",
                    color=(1, 1, 1, 1),
                    size_hint_y=None,
                    height=dp(30),
                )
            )
            content.add_widget(
                Label(
                    text="Avec fallback automatique",
                    color=(0.8, 0.8, 0.8, 1),
                    font_size="12sp",
                    size_hint_y=None,
                    height=dp(25),
                )
            )

            close_btn = UButton(
                text="Fermer",
                color="blue",
                variant="ghost",
                size_hint_y=None,
                height=dp(35),
            )
            close_btn.bind(on_release=popover.dismiss)
            content.add_widget(close_btn)

            try:
                popover.body.add_widget(content)
                print(f"  ✓ Content added to body")
            except Exception as e:
                print(f"  ✗ Error adding content: {e}")

            def make_callback(p, m):
                def callback(instance):
                    print(f"🔵 Button {m} clicked, opening popover...")
                    try:
                        p.open()
                        print(f"  ✓ Popover.open() called successfully")
                    except Exception as e:
                        print(f"  ✗ Error calling open(): {e}")
                        import traceback

                        traceback.print_exc()

                return callback

            btn.bind(on_release=make_callback(popover, mode))

            modes_box.add_widget(btn)

        root.add_widget(modes_box)

        return root


if __name__ == "__main__":
    MainPopoverTestApp().run()
