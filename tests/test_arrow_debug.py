"""
Test de débogage pour la position de la flèche du UPopover
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from kivy.graphics import Color, Line

from kivyui.widgets import UButton, UPopover


class ArrowDebugApp(App):
    def build(self):
        root = BoxLayout(orientation="vertical", padding=dp(30), spacing=dp(20))

        # Title
        root.add_widget(
            Label(
                text="🔍 Debug Arrow Position",
                size_hint_y=None,
                height=dp(50),
                font_size="24sp",
                bold=True,
            )
        )

        # Test button centered
        btn = UButton(
            text="Open Popover (Top)",
            color="blue",
            size_variant="md",
            size_hint=(None, None),
            size=(dp(200), dp(50)),
            pos_hint={"center_x": 0.5},
        )

        popover = UPopover(
            trigger=btn,
            mode="top",
            arrow=True,
            color="blue",
            card_size=[dp(250), dp(100)],
        )

        content = Label(
            text="La flèche doit pointer\nvers le bouton",
            color=(1, 1, 1, 1),
            halign="center",
        )
        popover.body.add_widget(content)

        # Add debug info callback
        def on_popover_open(instance):
            card = popover.ids.card
            arrow = popover.ids.arrow
            trigger_pos = btn.to_window(*btn.pos)
            trigger_size = btn.size
            
            print("\n=== DEBUG INFO ===")
            print(f"Trigger pos: {trigger_pos}")
            print(f"Trigger size: {trigger_size}")
            print(f"Trigger center X: {trigger_pos[0] + trigger_size[0]/2}")
            print(f"\nCard pos: {card.pos}")
            print(f"Card size: {card.size}")
            print(f"Card center X: {card.pos[0] + card.size[0]/2}")
            print(f"\nArrow pos: {arrow.pos}")
            print(f"Arrow size: {arrow.size}")
            print(f"Arrow center X: {arrow.pos[0] + arrow.size[0]/2}")
            print(f"Arrow points: {popover._arrow_points}")
            print(f"Arrow rotation: {popover._arrow_rotation}")
            print(f"Mode: {popover._actual_mode}")
            
            # Calculate distances
            trigger_center_x = trigger_pos[0] + trigger_size[0]/2
            arrow_center_x = arrow.pos[0] + arrow.size[0]/2
            distance = abs(trigger_center_x - arrow_center_x)
            
            print(f"\n⚠️ Distance between trigger center and arrow center: {distance:.1f}dp")
            print(f"Arrow should be at trigger center X: {trigger_center_x:.1f}")
            print(f"Arrow is actually at: {arrow_center_x:.1f}")
            print("==================\n")

        popover.bind(on_open=on_popover_open)
        btn.bind(on_release=popover.open)

        root.add_widget(btn)

        # Instructions
        root.add_widget(
            Label(
                text="Cliquez sur le bouton et vérifiez:\n"
                "1. La flèche est-elle visible?\n"
                "2. Est-elle sur le bord de la carte?\n"
                "3. Pointe-t-elle vers le bouton?\n"
                "Consultez la console pour les détails.",
                size_hint_y=None,
                height=dp(120),
                font_size="14sp",
                color=(0.7, 0.7, 0.7, 1),
            )
        )

        return root


if __name__ == "__main__":
    ArrowDebugApp().run()
