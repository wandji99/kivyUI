"""
Test UPopover V2 - Nouvelles fonctionnalités
Démontre disabled, auto-dismiss, événements, et animation scale
"""

import sys
from pathlib import Path

# Ajouter le dossier parent au PYTHONPATH
sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from kivy.clock import Clock

from kivyui.widgets import UButton, UPopover, UCheckbox


class UPopoverV2TestApp(App):
    def build(self):
        root = BoxLayout(orientation="vertical", padding=dp(30), spacing=dp(20))

        # Title
        root.add_widget(
            Label(
                text="🎯 UPopover V2 - Nouvelles Fonctionnalités",
                size_hint_y=None,
                height=dp(50),
                font_size="24sp",
                bold=True,
            )
        )

        # Section 1: Auto-dismiss
        root.add_widget(
            Label(
                text="1. Auto-dismiss (ferme après 3 secondes)",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
            )
        )

        btn_auto = UButton(
            text="Auto-dismiss Popover",
            color="blue",
            size_variant="md",
            size_hint_y=None,
            height=dp(50),
        )

        popover_auto = UPopover(
            trigger=btn_auto,
            mode="bottom",
            arrow=True,
            color="blue",
            auto_dismiss_timeout=3.0,  # Nouveau
        )

        content_auto = Label(
            text="Ce popover se fermera\nautomatiquement dans 3 secondes",
            color=(1, 1, 1, 1),
            halign="center",
        )
        popover_auto.body.add_widget(content_auto)
        btn_auto.bind(on_release=popover_auto.open)

        root.add_widget(btn_auto)

        # Section 2: Disabled
        root.add_widget(
            Label(
                text="2. Disabled (activez avec la checkbox)",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
            )
        )

        disabled_box = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))

        btn_disabled = UButton(
            text="Popover désactivable", color="green", size_variant="md"
        )

        self.popover_disabled = UPopover(
            trigger=btn_disabled,
            mode="top",
            arrow=True,
            color="green",
            disabled=True,  # Nouveau : commence désactivé
        )

        content_disabled = Label(text="Ce popover était désactivé", color=(1, 1, 1, 1))
        self.popover_disabled.body.add_widget(content_disabled)
        btn_disabled.bind(on_release=self.popover_disabled.open)

        checkbox = UCheckbox(checked=False, color="green")
        checkbox_label = Label(text="Activer popover", size_hint_x=None, width=dp(150))

        # Lier checkbox au disabled
        checkbox.bind(
            checked=lambda x, v: setattr(self.popover_disabled, "disabled", not v)
        )

        disabled_box.add_widget(btn_disabled)
        disabled_box.add_widget(checkbox)
        disabled_box.add_widget(checkbox_label)

        root.add_widget(disabled_box)

        # Section 3: Événements
        root.add_widget(
            Label(
                text="3. Événements (regardez la console)",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
            )
        )

        btn_events = UButton(
            text="Popover avec événements",
            color="purple",
            size_variant="md",
            size_hint_y=None,
            height=dp(50),
        )

        popover_events = UPopover(
            trigger=btn_events, mode="right", arrow=True, color="purple"
        )

        # Bind événements
        popover_events.bind(on_open=self.on_popover_open)
        popover_events.bind(on_close=self.on_popover_close)

        content_events = BoxLayout(orientation="vertical", spacing=dp(8))
        content_events.add_widget(
            Label(
                text="Événements on_open et on_close",
                color=(1, 1, 1, 1),
                size_hint_y=None,
                height=dp(30),
            )
        )

        close_btn = UButton(
            text="Fermer",
            color="purple",
            variant="ghost",
            size_variant="sm",
            size_hint_y=None,
            height=dp(35),
        )
        close_btn.bind(on_release=popover_events.dismiss)
        content_events.add_widget(close_btn)

        popover_events.body.add_widget(content_events)
        btn_events.bind(on_release=popover_events.open)

        root.add_widget(btn_events)

        # Section 4: Animation scale
        root.add_widget(
            Label(
                text="4. Animation scale (zoom effect)",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
            )
        )

        scale_box = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))

        btn_scale_on = UButton(text="Avec scale", color="orange", size_variant="md")

        popover_scale_on = UPopover(
            trigger=btn_scale_on,
            mode="top",
            arrow=True,
            color="orange",
            enable_scale_animation=True,  # Activé
        )
        popover_scale_on.body.add_widget(
            Label(text="Animation avec zoom", color=(1, 1, 1, 1))
        )
        btn_scale_on.bind(on_release=popover_scale_on.open)

        btn_scale_off = UButton(text="Sans scale", color="cyan", size_variant="md")

        popover_scale_off = UPopover(
            trigger=btn_scale_off,
            mode="top",
            arrow=True,
            color="cyan",
            enable_scale_animation=False,  # Désactivé
        )
        popover_scale_off.body.add_widget(
            Label(text="Animation sans zoom", color=(1, 1, 1, 1))
        )
        btn_scale_off.bind(on_release=popover_scale_off.open)

        scale_box.add_widget(btn_scale_on)
        scale_box.add_widget(btn_scale_off)

        root.add_widget(scale_box)

        # Log counter
        self.log_label = Label(
            text="Événements: 0 ouvertures, 0 fermetures",
            size_hint_y=None,
            height=dp(40),
            font_size="14sp",
            color=(0.7, 0.7, 0.7, 1),
        )
        root.add_widget(self.log_label)

        self.open_count = 0
        self.close_count = 0

        return root

    def on_popover_open(self, instance):
        """Handler pour on_open"""
        self.open_count += 1
        self.update_log()
        print(f"✅ Popover opened (total: {self.open_count})")

    def on_popover_close(self, instance):
        """Handler pour on_close"""
        self.close_count += 1
        self.update_log()
        print(f"❌ Popover closed (total: {self.close_count})")

    def update_log(self):
        """Met à jour le label de comptage"""
        self.log_label.text = (
            f"Événements: {self.open_count} ouvertures, {self.close_count} fermetures"
        )


if __name__ == "__main__":
    UPopoverV2TestApp().run()
