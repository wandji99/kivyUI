"""
Test rapide du UDrawer modernisé
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

from kivyui.widgets.udrawer import UDrawer


class QuickDrawerApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=20, spacing=20)

        # Titre
        layout.add_widget(
            Label(
                text="UDrawer - Test Rapide",
                size_hint_y=None,
                height=40,
                font_size=20,
                bold=True,
            )
        )

        # Boutons
        buttons = BoxLayout(orientation="vertical", spacing=10)

        # 1. Drawer simple
        btn = Button(
            text="1. Drawer Simple (Left)",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_simple(),
        )
        buttons.add_widget(btn)

        # 2. Drawer avec callbacks
        btn = Button(
            text="2. Drawer avec Callbacks (voir console)",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_callbacks(),
        )
        buttons.add_widget(btn)

        # 3. Drawer avec icône
        btn = Button(
            text="3. Drawer avec Icône",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_icon(),
        )
        buttons.add_widget(btn)

        # 4. Drawer avec footer
        btn = Button(
            text="4. Drawer avec Footer",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_footer(),
        )
        buttons.add_widget(btn)

        # 5. Drawer depuis le haut
        btn = Button(
            text="5. Drawer Top",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_top(),
        )
        buttons.add_widget(btn)

        layout.add_widget(buttons)
        return layout

    def open_simple(self):
        """Drawer simple"""
        drawer = UDrawer(
            title="Menu",
            description="Navigation principale",
            side="left",
        )
        drawer.add_content(Label(text="Menu 1\nMenu 2\nMenu 3"))
        drawer.open()

    def open_callbacks(self):
        """Drawer avec callbacks"""
        drawer = UDrawer(
            title="Callbacks",
            description="Voir la console",
            on_open=lambda d: print("✓ Ouvert!"),
            on_close=lambda d: print("✓ Fermé!"),
            on_dismiss=lambda d: print("✓ Dismissed!"),
        )
        drawer.add_content(
            Label(text="Fermez ce drawer\net regardez la console")
        )
        drawer.open()

    def open_icon(self):
        """Drawer avec icône"""
        drawer = UDrawer(
            title="Paramètres",
            description="Configuration",
            icon="settings",
            color="blue",
        )
        drawer.add_content(Label(text="Paramètre 1\nParamètre 2"))
        drawer.open()

    def open_footer(self):
        """Drawer avec footer"""
        drawer = UDrawer(
            title="Formulaire",
            description="Actions",
            icon="edit",
        )
        drawer.add_content(Label(text="Contenu du formulaire"))

        footer = BoxLayout(spacing=10, size_hint_y=None, height=50)
        footer.add_widget(Button(text="Annuler", on_release=lambda b: drawer.dismiss()))
        footer.add_widget(
            Button(
                text="Valider",
                on_release=lambda b: (print("✓ Validé!"), drawer.dismiss()),
            )
        )
        drawer.add_footer(footer)
        drawer.open()

    def open_top(self):
        """Drawer depuis le haut"""
        drawer = UDrawer(
            title="Notifications",
            description="3 nouvelles",
            icon="bell",
            side="top",
            height_ratio=0.4,
        )
        drawer.add_content(Label(text="• Notification 1\n• Notification 2\n• Notification 3"))
        drawer.open()


if __name__ == "__main__":
    QuickDrawerApp().run()
