from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from kivyui.widgets import UButton, UDrawer


class TestDrawerApp(App):
    def build(self):
        # Main layout with a button to open the drawer
        main_layout = BoxLayout(orientation="vertical")

        header = BoxLayout(size_hint_y=None, height=dp(60), padding=dp(10))
        open_button = UButton(
            text="☰ Menu", size_hint=(None, None), size=(dp(100), dp(48))
        )
        open_button.bind(on_release=self.open_drawer)
        header.add_widget(open_button)

        main_layout.add_widget(header)
        main_layout.add_widget(Label(text="Contenu principal de l'application"))

        # --- Drawer Definition ---
        self.drawer = UDrawer(title="Menu de Navigation", side="left", width_ratio=0.35)

        # --- Drawer Body Content ---
        body_content = BoxLayout(
            orientation="vertical", spacing=dp(10), size_hint_y=None
        )
        body_content.bind(minimum_height=body_content.setter("height"))

        menu_items = ["Accueil", "Profil", "Messages", "Paramètres", "Aide"]
        for item in menu_items:
            menu_button = UButton(
                text=item, variant="ghost", size_hint_y=None, height=dp(48)
            )
            body_content.add_widget(menu_button)

        self.drawer.body.add_widget(body_content)

        # --- Drawer Footer Content ---
        footer_content = UButton(text="Se déconnecter", variant="outline")
        footer_content.bind(on_release=lambda x: self.drawer.dismiss())
        self.drawer.footer.add_widget(footer_content)

        return main_layout

    def open_drawer(self, instance):
        self.drawer.open()


if __name__ == "__main__":
    TestDrawerApp().run()
