"""
Test rapide du UCard modernisé
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

from kivyui.widgets.ucard import UCard


class QuickCardApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=20, spacing=20)

        # 1. Card simple avec header
        card = UCard(
            title="Card Simple",
            description="Avec titre et description",
            icon="star",
            color="blue",
            variant="soft",
        )
        card.add_content(Label(text="Contenu de la card", size_hint_y=None, height=40))
        layout.add_widget(card)

        # 2. Card cliquable
        def on_click(card):
            print(f"✓ Card '{card.title}' cliquée!")

        card = UCard(
            title="Card Cliquable",
            description="Cliquez-moi! (voir console)",
            icon="mouse-pointer",
            clickable=True,
            on_click=on_click,
            color="green",
        )
        card.add_content(
            Label(text="Effet hover au survol", size_hint_y=None, height=40)
        )
        layout.add_widget(card)

        # 3. Card sélectionnable
        def on_select(card, selected):
            print(f"{'✓' if selected else '✗'} Card {'sélectionnée' if selected else 'désélectionnée'}")

        card = UCard(
            title="Card Sélectionnable",
            description="Cliquez pour sélectionner",
            icon="square-check",
            selectable=True,
            on_select=on_select,
            color="purple",
        )
        card.add_content(
            Label(text="Highlight quand sélectionnée", size_hint_y=None, height=40)
        )
        layout.add_widget(card)

        # 4. Card avec badge et footer
        card = UCard(
            title="Produit",
            description="$99.99",
            icon="shopping-bag",
            badge="Nouveau",
            badge_color="green",
            header_divider=True,
            footer_divider=True,
            color="orange",
            variant="soft",
        )
        card.add_content(
            Label(text="Description du produit", size_hint_y=None, height=40)
        )
        card.add_footer(Button(text="Acheter", size_hint_y=None, height=40))
        layout.add_widget(card)

        # 5. Card complète
        card = UCard(
            title="Card Complète",
            description="Toutes les fonctionnalités",
            icon="sparkles",
            badge="Premium",
            badge_color="purple",
            clickable=True,
            selectable=True,
            header_divider=True,
            on_click=lambda c: print("🎯 Click!"),
            on_select=lambda c, s: print(f"🎯 Select: {s}"),
            color="pink",
            variant="soft",
        )
        card.add_content(
            Label(
                text="Clickable + Selectable + Badge",
                size_hint_y=None,
                height=40,
            )
        )
        layout.add_widget(card)

        return layout


if __name__ == "__main__":
    QuickCardApp().run()
