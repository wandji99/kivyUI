"""
Test du UDrawer modernisé avec toutes les nouvelles fonctionnalités
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

from kivyui.widgets.udrawer import UDrawer
from kivyui.widgets.ubutton import UButton


class TestDrawerApp(App):
    def build(self):
        # Container principal
        main_layout = BoxLayout(orientation="vertical", padding=20, spacing=20)

        # Titre
        title = Label(
            text="UDrawer - Tests Modernes (NuxtUI Style)",
            size_hint_y=None,
            height=40,
            font_size=20,
            bold=True,
        )
        main_layout.add_widget(title)

        # Boutons pour ouvrir les drawers
        buttons_layout = BoxLayout(orientation="vertical", spacing=10)

        # Section: Positions
        buttons_layout.add_widget(
            Label(
                text="1. Positions",
                size_hint_y=None,
                height=30,
                font_size=16,
                bold=True,
                color=[0.3, 0.6, 1, 1],
            )
        )

        # Left
        btn = Button(
            text="Drawer Left",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_drawer_left(),
        )
        buttons_layout.add_widget(btn)

        # Right
        btn = Button(
            text="Drawer Right",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_drawer_right(),
        )
        buttons_layout.add_widget(btn)

        # Top
        btn = Button(
            text="Drawer Top",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_drawer_top(),
        )
        buttons_layout.add_widget(btn)

        # Bottom
        btn = Button(
            text="Drawer Bottom",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_drawer_bottom(),
        )
        buttons_layout.add_widget(btn)

        # Section: Fonctionnalités
        buttons_layout.add_widget(
            Label(
                text="2. Fonctionnalités",
                size_hint_y=None,
                height=30,
                font_size=16,
                bold=True,
                color=[0.3, 0.6, 1, 1],
            )
        )

        # Avec Callbacks
        btn = Button(
            text="Drawer avec Callbacks (voir console)",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_drawer_callbacks(),
        )
        buttons_layout.add_widget(btn)

        # Avec Icône
        btn = Button(
            text="Drawer avec Icône",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_drawer_icon(),
        )
        buttons_layout.add_widget(btn)

        # Avec Footer
        btn = Button(
            text="Drawer avec Footer",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_drawer_footer(),
        )
        buttons_layout.add_widget(btn)

        # Large
        btn = Button(
            text="Drawer Large (60%)",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_drawer_large(),
        )
        buttons_layout.add_widget(btn)

        # Sans Close on Backdrop
        btn = Button(
            text="Drawer sans Close on Backdrop",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_drawer_no_backdrop(),
        )
        buttons_layout.add_widget(btn)

        # Backdrop Foncé
        btn = Button(
            text="Drawer Backdrop Foncé",
            size_hint_y=None,
            height=50,
            on_release=lambda b: self.open_drawer_dark_backdrop(),
        )
        buttons_layout.add_widget(btn)

        main_layout.add_widget(buttons_layout)

        return main_layout

    def open_drawer_left(self):
        """Drawer depuis la gauche"""
        drawer = UDrawer(
            title="Menu Left",
            description="Navigation principale",
            side="left",
            width_ratio=0.3,
        )
        drawer.add_content(
            Label(text="Contenu du drawer\n\nMenu 1\nMenu 2\nMenu 3")
        )
        drawer.open()

    def open_drawer_right(self):
        """Drawer depuis la droite"""
        drawer = UDrawer(
            title="Menu Right",
            description="Panneau latéral",
            side="right",
            width_ratio=0.3,
        )
        drawer.add_content(Label(text="Contenu du drawer\n\nOption 1\nOption 2"))
        drawer.open()

    def open_drawer_top(self):
        """Drawer depuis le haut"""
        drawer = UDrawer(
            title="Notifications",
            description="3 nouvelles notifications",
            side="top",
            height_ratio=0.4,
        )
        drawer.add_content(
            Label(text="• Notification 1\n• Notification 2\n• Notification 3")
        )
        drawer.open()

    def open_drawer_bottom(self):
        """Drawer depuis le bas"""
        drawer = UDrawer(
            title="Actions",
            description="Choisissez une action",
            side="bottom",
            height_ratio=0.3,
        )
        drawer.add_content(Label(text="Action 1\nAction 2\nAction 3"))
        drawer.open()

    def open_drawer_callbacks(self):
        """Drawer avec callbacks"""

        def on_open(drawer):
            print("✓ Drawer ouvert!")

        def on_close(drawer):
            print("✓ Drawer fermé!")

        def on_dismiss(drawer):
            print("✓ Drawer dismissed!")

        drawer = UDrawer(
            title="Drawer avec Callbacks",
            description="Voir la console",
            on_open=on_open,
            on_close=on_close,
            on_dismiss=on_dismiss,
        )
        drawer.add_content(
            Label(
                text="Fermez ce drawer et regardez la console\n\nCallbacks:\n• on_open\n• on_close\n• on_dismiss"
            )
        )
        drawer.open()

    def open_drawer_icon(self):
        """Drawer avec icône"""
        drawer = UDrawer(
            title="Paramètres",
            description="Configurez votre application",
            icon="settings",
            color="blue",
        )
        drawer.add_content(
            Label(text="Paramètre 1\nParamètre 2\nParamètre 3")
        )
        drawer.open()

    def open_drawer_footer(self):
        """Drawer avec footer"""
        drawer = UDrawer(
            title="Formulaire",
            description="Remplissez le formulaire",
            icon="edit",
        )

        # Contenu
        content = BoxLayout(orientation="vertical", spacing=10)
        content.add_widget(Label(text="Nom:", size_hint_y=None, height=30))
        content.add_widget(Label(text="Email:", size_hint_y=None, height=30))
        content.add_widget(Label(text="Message:", size_hint_y=None, height=30))
        drawer.add_content(content)

        # Footer
        footer = BoxLayout(spacing=10, size_hint_y=None, height=50)
        footer.add_widget(
            Button(text="Annuler", on_release=lambda b: drawer.dismiss())
        )
        footer.add_widget(
            Button(
                text="Valider",
                on_release=lambda b: (print("✓ Formulaire validé!"), drawer.dismiss()),
            )
        )
        drawer.add_footer(footer)

        drawer.open()

    def open_drawer_large(self):
        """Drawer large"""
        drawer = UDrawer(
            title="Menu Principal",
            description="Navigation étendue",
            side="left",
            width_ratio=0.6,  # 60% de la largeur
        )
        drawer.add_content(
            Label(
                text="Drawer large (60%)\n\nMenu 1\nMenu 2\nMenu 3\nMenu 4\nMenu 5"
            )
        )
        drawer.open()

    def open_drawer_no_backdrop(self):
        """Drawer sans close on backdrop"""
        drawer = UDrawer(
            title="Important",
            description="Utilisez le bouton close ou ESC",
            close_on_backdrop=False,
            color="orange",
        )
        drawer.add_content(
            Label(
                text="Ce drawer ne se ferme pas\nau clic sur le backdrop.\n\nUtilisez:\n• Le bouton ×\n• La touche ESC"
            )
        )
        drawer.open()

    def open_drawer_dark_backdrop(self):
        """Drawer avec backdrop foncé"""
        drawer = UDrawer(
            title="Modal",
            description="Backdrop foncé",
            backdrop_opacity=0.8,
            color="black",
        )
        drawer.add_content(Label(text="Backdrop très foncé (80% opacity)"))
        drawer.open()


if __name__ == "__main__":
    TestDrawerApp().run()
