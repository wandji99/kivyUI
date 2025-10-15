"""
Test UCard V2 - Améliorations avec système de couleurs V2
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.metrics import dp
from kivy.clock import Clock

from kivyui.widgets.ucard import UCard
from kivyui.widgets.ubutton import UButton


class UCardV2TestApp(App):
    def build(self):
        scroll = ScrollView()
        root = BoxLayout(
            orientation="vertical", padding=dp(20), spacing=dp(20), size_hint_y=None
        )
        root.bind(minimum_height=root.setter("height"))

        # Title
        root.add_widget(
            Label(
                text="🎴 UCard V2 - Améliorations",
                size_hint_y=None,
                height=dp(50),
                font_size="24sp",
                bold=True,
            )
        )

        # Section 1: Variants avec système de couleurs V2
        root.add_widget(
            Label(
                text="1. Variants avec système de couleurs V2",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        variants_box = BoxLayout(
            size_hint_y=None, height=dp(200), spacing=dp(10)
        )

        for variant in ["elevated", "outlined", "soft", "filled"]:
            card = UCard(
                color="primary",
                variant=variant,
                title=variant.capitalize(),
                description=f"Card avec variant {variant}",
                icon="layers",
                size_hint_x=0.25,
            )
            variants_box.add_widget(card)

        root.add_widget(variants_box)

        # Section 2: Différentes couleurs
        root.add_widget(
            Label(
                text="2. Différentes couleurs",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        colors_box = BoxLayout(
            size_hint_y=None, height=dp(200), spacing=dp(10)
        )

        for color in ["blue", "green", "purple", "orange"]:
            card = UCard(
                color=color,
                variant="soft",
                title=color.capitalize(),
                description=f"Card {color}",
                icon="palette",
                badge=color.upper(),
                size_hint_x=0.25,
            )
            colors_box.add_widget(card)

        root.add_widget(colors_box)

        # Section 3: Clickable et Selectable
        root.add_widget(
            Label(
                text="3. Interactivité (hover, click, select)",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        interactive_box = BoxLayout(
            size_hint_y=None, height=dp(200), spacing=dp(10)
        )

        # Clickable
        card_click = UCard(
            color="blue",
            variant="elevated",
            title="Clickable",
            description="Cliquez-moi !",
            icon="mouse-pointer",
            clickable=True,
            on_click=lambda card: print(f"✅ Card clicked!"),
            size_hint_x=0.33,
        )
        interactive_box.add_widget(card_click)

        # Selectable
        card_select = UCard(
            color="green",
            variant="outlined",
            title="Selectable",
            description="Sélectionnez-moi !",
            icon="check-square",
            selectable=True,
            on_select=lambda card, selected: print(
                f"✅ Card {'selected' if selected else 'deselected'}"
            ),
            size_hint_x=0.33,
        )
        interactive_box.add_widget(card_select)

        # Both
        card_both = UCard(
            color="purple",
            variant="soft",
            title="Both",
            description="Click et select !",
            icon="zap",
            clickable=True,
            selectable=True,
            on_click=lambda card: print("Clicked!"),
            on_select=lambda card, selected: print(f"Selected: {selected}"),
            size_hint_x=0.33,
        )
        interactive_box.add_widget(card_both)

        root.add_widget(interactive_box)

        # Section 4: Loading state
        root.add_widget(
            Label(
                text="4. État de chargement avec spinner",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        loading_box = BoxLayout(
            size_hint_y=None, height=dp(250), spacing=dp(10)
        )

        # Card normale
        card_normal = UCard(
            color="cyan",
            variant="elevated",
            title="Normal",
            description="Card normale",
            icon="file",
            size_hint_x=0.5,
        )
        
        # Ajouter du contenu
        content_label = Label(
            text="Contenu de la card\navec plusieurs lignes",
            size_hint_y=None,
            height=dp(60),
        )
        card_normal.add_content(content_label)
        
        loading_box.add_widget(card_normal)

        # Card en loading
        self.card_loading = UCard(
            color="orange",
            variant="elevated",
            title="Loading",
            description="Card en chargement",
            icon="loader",
            loading=True,
            size_hint_x=0.5,
        )
        
        content_label2 = Label(
            text="Le contenu est masqué\npar l'overlay de loading",
            size_hint_y=None,
            height=dp(60),
        )
        self.card_loading.add_content(content_label2)
        
        loading_box.add_widget(self.card_loading)

        root.add_widget(loading_box)

        # Bouton pour toggle loading
        toggle_btn = UButton(
            text="Toggle Loading",
            color="orange",
            variant="outline",
            size_hint_y=None,
            height=dp(40),
            on_release=lambda x: setattr(
                self.card_loading, "loading", not self.card_loading.loading
            ),
        )
        root.add_widget(toggle_btn)

        # Section 5: Avec image et footer
        root.add_widget(
            Label(
                text="5. Avec image et footer",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        card_full = UCard(
            color="pink",
            variant="elevated",
            title="Card complète",
            description="Avec tous les éléments",
            icon="image",
            badge="NEW",
            badge_color="red",
            size_hint_y=None,
            height=dp(350),
        )

        # Contenu
        content = Label(
            text="Ceci est le contenu principal de la card.\n"
            "Il peut contenir n'importe quel widget.",
            size_hint_y=None,
            height=dp(80),
        )
        card_full.add_content(content)

        # Footer avec boutons
        footer_box = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(8))
        
        btn1 = UButton(
            text="Action 1",
            color="pink",
            variant="solid",
            size_variant="sm",
        )
        btn2 = UButton(
            text="Action 2",
            color="pink",
            variant="ghost",
            size_variant="sm",
        )
        
        footer_box.add_widget(btn1)
        footer_box.add_widget(btn2)
        
        card_full.add_footer(footer_box)

        root.add_widget(card_full)

        # Instructions
        root.add_widget(
            Label(
                text="Améliorations V2:\n"
                "• Système de couleurs V2\n"
                "• Icônes Lucide intégrées\n"
                "• Loading avec spinner animé\n"
                "• Meilleurs effets hover\n"
                "• Padding avec tokens (dp)",
                size_hint_y=None,
                height=dp(120),
                font_size="12sp",
                color=(0.6, 0.6, 0.6, 1),
                halign="left",
            )
        )

        scroll.add_widget(root)
        return scroll


if __name__ == "__main__":
    UCardV2TestApp().run()
