"""
Test du UCard modernisé avec toutes les nouvelles fonctionnalités
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button

from kivyui.widgets.ucard import UCard


class TestCardApp(App):
    def build(self):
        # Container principal
        main_layout = BoxLayout(orientation="vertical", padding=20, spacing=20)

        # Titre
        title = Label(
            text="UCard - Tests Modernes (NuxtUI Style)",
            size_hint_y=None,
            height=40,
            font_size=20,
            bold=True,
        )
        main_layout.add_widget(title)

        # ScrollView pour les cards
        scroll = ScrollView()
        content = BoxLayout(
            orientation="vertical", spacing=20, size_hint_y=None, padding=[10, 10]
        )
        content.bind(minimum_height=content.setter("height"))

        # Section: Variants
        content.add_widget(self._create_section_title("1. Variants"))

        # Elevated (défaut)
        card = UCard(
            variant="solid",
            title="Variant Elevated",
            description="Style par défaut avec élévation",
            color="blue",
        )
        card.add_content(
            Label(text="Contenu de la card", size_hint_y=None, height=40)
        )
        content.add_widget(card)

        # Outlined
        card = UCard(
            variant="outline",
            title="Variant Outlined",
            description="Bordure colorée, fond transparent",
            color="green",
        )
        card.add_content(
            Label(text="Contenu de la card", size_hint_y=None, height=40)
        )
        content.add_widget(card)

        # Filled
        card = UCard(
            variant="soft",
            title="Variant Filled",
            description="Fond coloré léger",
            color="purple",
        )
        card.add_content(
            Label(text="Contenu de la card", size_hint_y=None, height=40)
        )
        content.add_widget(card)

        # Soft (nouveau!)
        card = UCard(
            variant="soft",
            title="Variant Soft (Nouveau!)",
            description="Style moderne et élégant",
            color="orange",
        )
        card.add_content(
            Label(text="Contenu de la card", size_hint_y=None, height=40)
        )
        content.add_widget(card)

        # Section: Clickable
        content.add_widget(self._create_section_title("2. Cards Cliquables"))

        def on_card_click(card):
            print(f"✓ Card '{card.title}' cliquée!")

        card = UCard(
            title="Card Cliquable",
            description="Cliquez-moi! (voir console)",
            icon="mouse-pointer",
            clickable=True,
            on_click=on_card_click,
            color="blue",
        )
        card.add_content(
            Label(text="Effet hover au survol", size_hint_y=None, height=40)
        )
        content.add_widget(card)

        # Section: Selectable
        content.add_widget(self._create_section_title("3. Cards Sélectionnables"))

        def on_card_select(card, selected):
            print(f"{'✓' if selected else '✗'} Card '{card.title}' {'sélectionnée' if selected else 'désélectionnée'}")

        card = UCard(
            title="Card Sélectionnable",
            description="Cliquez pour sélectionner/désélectionner",
            icon="check-square",
            selectable=True,
            on_select=on_card_select,
            color="green",
        )
        card.add_content(
            Label(text="Highlight bleu quand sélectionnée", size_hint_y=None, height=40)
        )
        content.add_widget(card)

        # Section: Header Enrichi
        content.add_widget(self._create_section_title("4. Header Enrichi"))

        # Avec icône
        card = UCard(
            icon="star",
            title="Avec Icône",
            description="Icône Lucide dans le header",
            color="yellow",
        )
        card.add_content(Label(text="Contenu", size_hint_y=None, height=40))
        content.add_widget(card)

        # Avec badge
        card = UCard(
            icon="zap",
            title="Avec Badge",
            description="Badge dans le header",
            badge="Nouveau",
            badge_color="green",
            color="purple",
        )
        card.add_content(Label(text="Contenu", size_hint_y=None, height=40))
        content.add_widget(card)

        # Section: Dividers
        content.add_widget(self._create_section_title("5. Dividers"))

        card = UCard(
            title="Avec Dividers",
            description="Séparateurs entre sections",
            header_divider=True,
            footer_divider=True,
            color="cyan",
        )
        card.add_content(
            Label(text="Contenu principal", size_hint_y=None, height=60)
        )
        card.add_footer(
            Button(text="Action", size_hint_y=None, height=40)
        )
        content.add_widget(card)

        # Section: Loading
        content.add_widget(self._create_section_title("6. Loading State"))

        card = UCard(
            title="Card en Chargement",
            description="Overlay de chargement actif",
            loading=True,
            color="blue",
        )
        card.add_content(
            Label(text="Contenu masqué", size_hint_y=None, height=40)
        )
        content.add_widget(card)

        # Section: Disabled
        content.add_widget(self._create_section_title("7. Disabled State"))

        card = UCard(
            title="Card Désactivée",
            description="Pas d'interaction possible",
            clickable=True,
            disabled=True,
            color="gray",
        )
        card.add_content(
            Label(text="Pas d'effet hover", size_hint_y=None, height=40)
        )
        content.add_widget(card)

        # Section: Padding
        content.add_widget(self._create_section_title("8. Padding Options"))

        for padding in ["small", "medium", "large"]:
            card = UCard(
                title=f"Padding {padding.capitalize()}",
                description=f"Card avec padding {padding}",
                card_padding=padding,
                color="teal",
            )
            card.add_content(
                Label(text="Contenu", size_hint_y=None, height=40)
            )
            content.add_widget(card)

        # Section: Cas d'usage E-commerce
        content.add_widget(self._create_section_title("9. Cas d'Usage: E-commerce"))

        card = UCard(
            title="Nike Air Max 90",
            description="$129.99",
            badge="Nouveau",
            badge_color="green",
            icon="shopping-bag",
            clickable=True,
            on_click=lambda c: print("🛒 Voir le produit"),
            color="blue",
            variant="soft",
        )
        card.add_content(
            Label(
                text="Chaussures de sport confortables\nTaille: 42",
                size_hint_y=None,
                height=60,
            )
        )
        card.add_footer(
            Button(text="Ajouter au panier", size_hint_y=None, height=40)
        )
        content.add_widget(card)

        # Section: Cas d'usage Profil
        content.add_widget(self._create_section_title("10. Cas d'Usage: Profil"))

        card = UCard(
            title="John Doe",
            description="@johndoe • Développeur",
            badge="Vérifié",
            badge_color="blue",
            icon="user",
            selectable=True,
            on_select=lambda c, s: print(f"👤 Profil {'sélectionné' if s else 'désélectionné'}"),
            color="purple",
            variant="soft",
        )
        card.add_content(
            Label(
                text="Bio: Passionné de Python et Kivy\n📍 Paris, France",
                size_hint_y=None,
                height=60,
            )
        )
        footer_box = BoxLayout(spacing=10, size_hint_y=None, height=40)
        footer_box.add_widget(Button(text="Suivre"))
        footer_box.add_widget(Button(text="Message"))
        card.add_footer(footer_box)
        content.add_widget(card)

        # Section: Combinaisons
        content.add_widget(self._create_section_title("11. Combinaisons Avancées"))

        card = UCard(
            title="Card Complète",
            description="Toutes les fonctionnalités combinées",
            icon="sparkles",
            badge="Premium",
            badge_color="purple",
            clickable=True,
            selectable=True,
            header_divider=True,
            footer_divider=True,
            on_click=lambda c: print("🎯 Click!"),
            on_select=lambda c, s: print(f"🎯 Select: {s}"),
            color="pink",
            variant="soft",
        )
        card.add_content(
            Label(
                text="Cette card combine:\n• Clickable + Selectable\n• Icon + Badge\n• Dividers\n• Callbacks",
                size_hint_y=None,
                height=100,
            )
        )
        card.add_footer(
            Button(text="Action Principale", size_hint_y=None, height=40)
        )
        content.add_widget(card)

        scroll.add_widget(content)
        main_layout.add_widget(scroll)

        return main_layout

    def _create_section_title(self, text):
        """Crée un titre de section"""
        return Label(
            text=text,
            size_hint_y=None,
            height=30,
            font_size=16,
            bold=True,
            color=[0.3, 0.6, 1, 1],
        )


if __name__ == "__main__":
    TestCardApp().run()
