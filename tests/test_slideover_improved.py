from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from kivyui.widgets import UButton, USlideover


class TestSlideoverApp(App):
    def build(self):
        # Main layout
        layout = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(20))

        # --- Buttons to open slideover from different sides ---
        buttons_layout = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))

        sides = ["left", "right", "top", "bottom"]
        for side in sides:
            button = UButton(text=f"Ouvrir depuis {side.capitalize()}")
            # Use a lambda with a default argument to capture the correct side
            button.bind(on_release=lambda instance, s=side: self.open_slideover(s))
            buttons_layout.add_widget(button)

        layout.add_widget(buttons_layout)
        layout.add_widget(Label(text="Le reste de l'application est ici."))

        # --- Slideover Definition (we only need one instance) ---
        self.slideover = USlideover(title="Panneau de configuration")

        # --- Body Content (Scrollable) ---
        body_content = BoxLayout(
            orientation="vertical", spacing=dp(15), size_hint_y=None
        )
        body_content.bind(minimum_height=body_content.setter("height"))

        body_content.add_widget(
            Label(
                text="Contenu scrollable du slideover.", size_hint_y=None, height=dp(40)
            )
        )
        for i in range(15):
            button = UButton(
                text=f"Bouton d'action {i + 1}", size_hint_y=None, height=dp(48)
            )
            body_content.add_widget(button)

        self.slideover.body.add_widget(body_content)

        # --- Footer Content ---
        footer_content = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))
        cancel_button = UButton(text="Annuler", variant="outline")
        cancel_button.bind(on_release=lambda x: self.slideover.dismiss())

        save_button = UButton(text="Sauvegarder")
        save_button.bind(on_release=lambda x: self.slideover.dismiss())

        footer_content.add_widget(cancel_button)
        footer_content.add_widget(save_button)
        self.slideover.footer.add_widget(footer_content)

        return layout

    def open_slideover(self, side):
        """Opens the slideover from a specific side."""
        self.slideover.side = side

        # Adjust dimensions for a better look depending on the side
        if side in ["left", "right"]:
            self.slideover.width_ratio = 0.4
            self.slideover.height_ratio = 1.0  # Full height
        else:  # top, bottom
            self.slideover.width_ratio = 1.0  # Full width
            self.slideover.height_ratio = 0.5

        self.slideover.open()


if __name__ == "__main__":
    TestSlideoverApp().run()
