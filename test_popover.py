import random
from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from kivyui.widgets import UButton, UPopover
from kivy.uix.floatlayout import FloatLayout


class TestPopoverApp(App):
    def build(self):
        # Main layout to center the buttons
        main_layout = BoxLayout(padding=dp(100))

        # Grid layout for the trigger buttons
        # layout = GridLayout(cols=2, spacing=dp(80))
        layout = FloatLayout()
        main_layout.add_widget(layout)

        modes = ["top", "bottom", "left", "right"]

        for mode in modes:
            # --- Trigger Button ---
            trigger_button = UButton(
                text=f"Popover on '{mode.capitalize()}'",
                size_hint=(None, None),
                size=(dp(200), dp(50)),
                pos_hint={"center_x": random.random(), "center_y": random.random()},
            )

            # --- Popover Definition ---
            popover = UPopover(
                trigger=trigger_button, mode=mode, card_size=(dp(250), dp(120))
            )

            # --- Popover Content ---
            popover_content = BoxLayout(orientation="vertical", spacing=dp(10))
            popover_content.add_widget(Label(text=f"This is a popover on the {mode}."))

            close_button = UButton(text="Close", size_hint_y=None, height=dp(40))
            close_button.bind(on_release=popover.dismiss)
            popover_content.add_widget(close_button)

            popover.body.add_widget(popover_content)

            # --- Binding ---
            trigger_button.bind(on_release=popover.open)

            layout.add_widget(trigger_button)

        return main_layout


if __name__ == "__main__":
    TestPopoverApp().run()
