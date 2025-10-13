"""
Test amélioré pour UModal avec toutes les nouvelles fonctionnalités
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets import UButton, UModal


class TestModalImprovedApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(20))

        # Header
        layout.add_widget(
            Label(
                text="🎨 UModal - Test des améliorations",
                size_hint_y=None,
                height=dp(50),
                font_size="24sp",
                bold=True,
            )
        )

        # Section 1: Tailles prédéfinies
        layout.add_widget(self.create_sizes_section())

        # Section 2: Variants
        layout.add_widget(self.create_variants_section())

        # Section 3: Avec description
        layout.add_widget(self.create_description_section())

        # Section 4: Scrollable
        layout.add_widget(self.create_scrollable_section())

        # Section 5: Événements
        layout.add_widget(self.create_events_section())

        return layout

    def create_sizes_section(self):
        """Section pour tester les tailles"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(120), spacing=dp(10)
        )

        section.add_widget(
            Label(
                text="Tailles prédéfinies",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))

        for size in ["small", "medium", "large", "full"]:
            btn = UButton(
                text=size.capitalize(),
                icon="maximize" if size != "full" else "maximize-2",
                color="blue",
                variant="outline",
                size_hint_x=None,
                width=dp(120),
            )
            btn.bind(on_release=lambda x, s=size: self.open_size_modal(s))
            buttons.add_widget(btn)

        section.add_widget(buttons)
        return section

    def create_variants_section(self):
        """Section pour tester les variants"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(120), spacing=dp(10)
        )

        section.add_widget(
            Label(
                text="Variants",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))

        variants = [("elevated", "blue"), ("filled", "green"), ("outlined", "purple")]

        for variant, color in variants:
            btn = UButton(
                text=variant.capitalize(),
                color=color,
                variant=variant,
                size_hint_x=None,
                width=dp(120),
            )
            btn.bind(
                on_release=lambda x, v=variant, c=color: self.open_variant_modal(v, c)
            )
            buttons.add_widget(btn)

        section.add_widget(buttons)
        return section

    def create_description_section(self):
        """Section pour tester avec description"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(120), spacing=dp(10)
        )

        section.add_widget(
            Label(
                text="Avec description",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        btn = UButton(
            text="Modal avec description",
            icon="info",
            color="cyan",
            size_hint=(None, None),
            size=(dp(200), dp(50)),
        )
        btn.bind(on_release=self.open_description_modal)

        section.add_widget(btn)
        return section

    def create_scrollable_section(self):
        """Section pour tester le scroll"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(120), spacing=dp(10)
        )

        section.add_widget(
            Label(
                text="Contenu scrollable",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        btn = UButton(
            text="Modal avec scroll",
            icon="arrow-down",
            color="orange",
            size_hint=(None, None),
            size=(dp(180), dp(50)),
        )
        btn.bind(on_release=self.open_scrollable_modal)

        section.add_widget(btn)
        return section

    def create_events_section(self):
        """Section pour tester les événements"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(120), spacing=dp(10)
        )

        section.add_widget(
            Label(
                text="Événements et prevent dismiss",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))

        btn1 = UButton(
            text="Avec événements",
            icon="zap",
            color="violet",
            size_hint_x=None,
            width=dp(160),
        )
        btn1.bind(on_release=self.open_events_modal)

        btn2 = UButton(
            text="Prevent dismiss",
            icon="lock",
            color="red",
            variant="outline",
            size_hint_x=None,
            width=dp(160),
        )
        btn2.bind(on_release=self.open_prevent_dismiss_modal)

        buttons.add_widget(btn1)
        buttons.add_widget(btn2)

        section.add_widget(buttons)
        return section

    # Modal handlers

    def open_size_modal(self, size):
        """Open modal with specific size"""
        modal = UModal(title=f"Modal {size}", size=size, closable=True)

        content = Label(text=f"Ceci est un modal de taille {size}", color=(1, 1, 1, 1))
        modal.add_content(content)

        close_btn = UButton(text="Fermer", icon="x", color="stone")
        close_btn.bind(on_release=modal.dismiss)
        modal.add_footer_button(close_btn)

        modal.open()

    def open_variant_modal(self, variant, color):
        """Open modal with specific variant"""
        modal = UModal(
            title=f"Variant: {variant}",
            variant=variant,
            color=color,
            size="medium",
            closable=True,
        )

        content = Label(
            text=f"Modal avec variant {variant} et couleur {color}", color=(1, 1, 1, 1)
        )
        modal.add_content(content)

        ok_btn = UButton(text="OK", icon="check", color=color)
        ok_btn.bind(on_release=modal.dismiss)
        modal.add_footer_button(ok_btn)

        modal.open()

    def open_description_modal(self, instance=None):
        """Open modal with description"""
        modal = UModal(
            title="Confirmation",
            description="Êtes-vous sûr de vouloir continuer cette action ?",
            size="medium",
            color="cyan",
            closable=True,
        )

        content = Label(
            text="Cette action est irréversible.\nVeuillez confirmer votre choix.",
            color=(0.8, 0.8, 0.8, 1),
            halign="center",
        )
        modal.add_content(content)

        cancel_btn = UButton(text="Annuler", icon="x", color="stone", variant="ghost")
        cancel_btn.bind(on_release=modal.dismiss)

        confirm_btn = UButton(text="Confirmer", icon="check", color="cyan")
        confirm_btn.bind(on_release=lambda x: self.confirm_action(modal))

        modal.add_footer_button(cancel_btn)
        modal.add_footer_button(confirm_btn)

        modal.open()

    def open_scrollable_modal(self, instance=None):
        """Open modal with scrollable content"""
        modal = UModal(
            title="Contenu long",
            description="Ce modal contient beaucoup de contenu",
            size="medium",
            scrollable=True,
            color="orange",
            closable=True,
        )

        # Ajouter beaucoup de contenu
        content = BoxLayout(orientation="vertical", spacing=dp(10), size_hint_y=None)
        content.bind(minimum_height=content.setter("height"))

        for i in range(1, 21):
            content.add_widget(
                Label(
                    text=f"Ligne {i} - Contenu scrollable",
                    color=(1, 1, 1, 1),
                    size_hint_y=None,
                    height=dp(30),
                )
            )

        modal.add_content(content)

        close_btn = UButton(text="Fermer", icon="x", color="orange")
        close_btn.bind(on_release=modal.dismiss)
        modal.add_footer_button(close_btn)

        modal.open()

    def open_events_modal(self, instance=None):
        """Open modal with events"""
        modal = UModal(
            title="Modal avec événements",
            description="Vérifiez la console pour voir les événements",
            size="medium",
            color="violet",
            closable=True,
        )

        # Bind events
        modal.bind(on_modal_open=lambda x: print("✓ Modal opened"))
        modal.bind(on_modal_dismiss=lambda x: print("✓ Modal dismissed"))

        content = Label(
            text="Les événements on_modal_open et on_modal_dismiss\nsont déclenchés. Vérifiez la console.",
            color=(1, 1, 1, 1),
            halign="center",
        )
        modal.add_content(content)

        close_btn = UButton(text="Fermer", icon="x", color="violet")
        close_btn.bind(on_release=modal.dismiss)
        modal.add_footer_button(close_btn)

        modal.open()

    def open_prevent_dismiss_modal(self, instance=None):
        """Open modal that prevents dismiss"""
        modal = UModal(
            title="Prevent Dismiss",
            description="Ce modal ne peut pas être fermé en cliquant à l'extérieur",
            size="medium",
            color="red",
            variant="outlined",
            closable=True,
            prevent_dismiss=True,
        )

        content = Label(
            text="Essayez de cliquer à l'extérieur.\nVous devez utiliser le bouton pour fermer.",
            color=(1, 1, 1, 1),
            halign="center",
        )
        modal.add_content(content)

        close_btn = UButton(text="Fermer", icon="x", color="red")
        close_btn.bind(on_release=modal.dismiss)
        modal.add_footer_button(close_btn)

        modal.open()

    def confirm_action(self, modal):
        """Confirm action"""
        print("✓ Action confirmée")
        modal.dismiss()


if __name__ == "__main__":
    TestModalImprovedApp().run()
