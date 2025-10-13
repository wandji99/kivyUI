"""
Test visuel pour vérifier l'alignement de la flèche
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from kivy.graphics import Color, Line, Ellipse

from kivyui.widgets import UButton, UPopover


class ArrowVisualApp(App):
    def build(self):
        root = FloatLayout()

        # Title
        title = Label(
            text="Test d'alignement de la flèche\nLa flèche doit pointer vers le centre du bouton",
            size_hint=(1, None),
            height=dp(80),
            pos_hint={"top": 1},
            font_size="18sp",
            halign="center",
        )
        root.add_widget(title)

        # Button at specific position
        btn = UButton(
            text="Cliquez ici",
            color="blue",
            size_variant="lg",
            size_hint=(None, None),
            size=(dp(200), dp(60)),
            pos_hint={"center_x": 0.5, "center_y": 0.3},
        )

        # Popover
        popover = UPopover(
            trigger=btn,
            mode="top",
            arrow=True,
            color="blue",
            card_size=[dp(300), dp(150)],
        )

        content = Label(
            text="Si la flèche pointe vers\nle centre du bouton bleu,\nc'est correct ! ✓",
            color=(1, 1, 1, 1),
            halign="center",
            font_size="16sp",
        )
        popover.body.add_widget(content)

        # Draw visual guides when popover opens
        def on_popover_open(instance):
            # Clear previous guides
            root.canvas.after.clear()
            
            with root.canvas.after:
                # Get positions
                trigger_pos = btn.to_window(*btn.pos)
                trigger_center_x = trigger_pos[0] + btn.width / 2
                trigger_center_y = trigger_pos[1] + btn.height / 2
                
                arrow = popover.ids.arrow
                arrow_center_x = arrow.pos[0] + arrow.width / 2
                arrow_center_y = arrow.pos[1] + arrow.height / 2
                
                # Draw red circle at trigger center
                Color(1, 0, 0, 0.8)
                Ellipse(
                    pos=(trigger_center_x - dp(5), trigger_center_y - dp(5)),
                    size=(dp(10), dp(10))
                )
                
                # Draw green circle at arrow center
                Color(0, 1, 0, 0.8)
                Ellipse(
                    pos=(arrow_center_x - dp(5), arrow_center_y - dp(5)),
                    size=(dp(10), dp(10))
                )
                
                # Draw line connecting them
                Color(1, 1, 0, 0.5)
                Line(
                    points=[trigger_center_x, trigger_center_y, arrow_center_x, arrow_center_y],
                    width=dp(2)
                )
                
                # Draw vertical line through trigger center
                Color(1, 0, 0, 0.3)
                Line(
                    points=[trigger_center_x, 0, trigger_center_x, 800],
                    width=dp(1),
                    dash_length=dp(5),
                    dash_offset=dp(2)
                )
            
            # Print info
            distance_x = abs(trigger_center_x - arrow_center_x)
            print(f"\n✓ Trigger center: ({trigger_center_x:.1f}, {trigger_center_y:.1f})")
            print(f"✓ Arrow center: ({arrow_center_x:.1f}, {arrow_center_y:.1f})")
            print(f"✓ Horizontal distance: {distance_x:.1f}dp")
            print(f"✓ Aligned: {'YES ✓' if distance_x < 1 else 'NO ✗'}\n")

        popover.bind(on_open=on_popover_open)
        btn.bind(on_release=popover.open)

        root.add_widget(btn)

        # Legend
        legend = Label(
            text="🔴 = Centre du bouton\n🟢 = Centre de la flèche\n🟡 = Ligne de connexion",
            size_hint=(None, None),
            size=(dp(250), dp(100)),
            pos_hint={"x": 0.02, "y": 0.02},
            font_size="14sp",
            halign="left",
            color=(0.7, 0.7, 0.7, 1),
        )
        root.add_widget(legend)

        return root


if __name__ == "__main__":
    ArrowVisualApp().run()
