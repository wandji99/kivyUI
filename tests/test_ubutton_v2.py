"""
Test complet pour UButton V2 - Inspiré de NuxtUI
Démontre toutes les nouvelles fonctionnalités
"""

import sys
from pathlib import Path

# Ajouter le dossier parent au PYTHONPATH
sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.metrics import dp
from kivy.clock import Clock

from kivyui.widgets import UButton


class UButtonV2TestApp(App):
    def build(self):
        root = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(20))

        # Header
        header = Label(
            text="🎨 UButton V2 - Test Complet",
            size_hint_y=None,
            height=dp(50),
            font_size="24sp",
            bold=True,
        )
        root.add_widget(header)

        # Scrollable content
        scroll = ScrollView()
        content = BoxLayout(
            orientation="vertical",
            spacing=dp(30),
            size_hint_y=None,
            padding=[0, 0, 0, dp(20)],
        )
        content.bind(minimum_height=content.setter("height"))

        # Add all test sections
        content.add_widget(self.create_section_title("1. Variants (5 types)"))
        content.add_widget(self.create_variants_section())

        content.add_widget(self.create_section_title("2. Sizes (5 tailles)"))
        content.add_widget(self.create_sizes_section())

        content.add_widget(self.create_section_title("3. Couleurs"))
        content.add_widget(self.create_colors_section())

        content.add_widget(self.create_section_title("4. Icônes"))
        content.add_widget(self.create_icons_section())

        content.add_widget(self.create_section_title("5. Loading State"))
        content.add_widget(self.create_loading_section())

        content.add_widget(self.create_section_title("6. Disabled State"))
        content.add_widget(self.create_disabled_section())

        content.add_widget(self.create_section_title("7. Block & Square"))
        content.add_widget(self.create_layout_section())

        content.add_widget(self.create_section_title("8. Rounded"))
        content.add_widget(self.create_rounded_section())

        scroll.add_widget(content)
        root.add_widget(scroll)

        return root

    def create_section_title(self, text):
        """Create a section title"""
        return Label(
            text=text,
            size_hint_y=None,
            height=dp(40),
            font_size="20sp",
            bold=True,
            color=(0.3, 0.6, 1, 1),
        )

    def create_variants_section(self):
        """Test all 5 variants"""
        box = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(200), spacing=dp(10)
        )

        variants = ["solid", "outline", "soft", "ghost", "link"]

        for variant in variants:
            btn = UButton(
                text=f"{variant.capitalize()} Button",
                color="blue",
                variant=variant,
                size_variant="md",
                icon="check" if variant != "link" else "",
                size_hint_x=None,
                width=dp(200),
            )
            btn.bind(on_release=lambda x, v=variant: print(f"Clicked: {v}"))
            box.add_widget(btn)

        return box

    def create_sizes_section(self):
        """Test all 5 sizes"""
        box = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(250),
            spacing=dp(10),
            padding=[0, 0, 0, 0],
        )

        sizes = ["xs", "sm", "md", "lg", "xl"]

        for size in sizes:
            btn = UButton(
                text=f"Size {size.upper()}",
                color="green",
                variant="solid",
                size_variant=size,
                icon="star",
                size_hint_x=None,
            )
            box.add_widget(btn)

        return box

    def create_colors_section(self):
        """Test different colors"""
        box = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(10))

        colors = ["green", "blue", "red", "purple", "orange", "cyan"]

        for color in colors:
            btn = UButton(
                text=color.capitalize(),
                color=color,
                variant="solid",
                size_variant="sm",
                size_hint_x=None,
                width=dp(100),
            )
            box.add_widget(btn)

        return box

    def create_icons_section(self):
        """Test icon positions"""
        box = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(200), spacing=dp(10)
        )

        # Leading icon
        btn1 = UButton(
            text="Leading Icon",
            color="blue",
            variant="outline",
            icon="arrow-left",
            size_variant="md",
            size_hint_x=None,
            width=dp(180),
        )
        box.add_widget(btn1)

        # Trailing icon
        btn2 = UButton(
            text="Trailing Icon",
            color="green",
            variant="outline",
            trailing_icon="arrow-right",
            size_variant="md",
            size_hint_x=None,
            width=dp(180),
        )
        box.add_widget(btn2)

        # Both icons
        btn3 = UButton(
            text="Both Icons",
            color="purple",
            variant="soft",
            icon="chevron-left",
            trailing_icon="chevron-right",
            size_variant="md",
            size_hint_x=None,
            width=dp(180),
        )
        box.add_widget(btn3)

        # Icon only (square)
        btn4 = UButton(
            text="",
            color="orange",
            variant="solid",
            icon="heart",
            square=True,
            size_variant="md",
            size_hint_x=None,
        )
        box.add_widget(btn4)

        return box

    def create_loading_section(self):
        """Test loading state"""
        box = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(200), spacing=dp(10)
        )

        # Loading button
        self.loading_btn = UButton(
            text="Click to Load",
            color="blue",
            variant="solid",
            size_variant="md",
            size_hint_x=None,
            width=dp(180),
        )
        self.loading_btn.bind(on_release=self.toggle_loading)
        box.add_widget(self.loading_btn)

        # Loading with custom text
        btn2 = UButton(
            text="Processing",
            color="green",
            variant="outline",
            loading=True,
            loading_text="Please wait...",
            size_variant="md",
            size_hint_x=None,
            width=dp(180),
        )
        box.add_widget(btn2)

        # Loading with icon
        btn3 = UButton(
            text="Uploading",
            color="purple",
            variant="soft",
            loading=True,
            trailing_icon="upload",
            size_variant="md",
            size_hint_x=None,
            width=dp(180),
        )
        box.add_widget(btn3)

        return box

    def toggle_loading(self, instance):
        """Toggle loading state"""
        instance.loading = True
        instance.loading_text = "Loading..."
        Clock.schedule_once(lambda dt: self.stop_loading(instance), 3)

    def stop_loading(self, instance):
        """Stop loading"""
        instance.loading = False
        instance.text = "Done!"
        Clock.schedule_once(lambda dt: setattr(instance, "text", "Click to Load"), 2)

    def create_disabled_section(self):
        """Test disabled state"""
        box = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(150), spacing=dp(10)
        )

        variants = ["solid", "outline", "soft"]

        for variant in variants:
            btn = UButton(
                text=f"Disabled {variant.capitalize()}",
                color="blue",
                variant=variant,
                disabled=True,
                icon="x",
                size_variant="md",
                size_hint_x=None,
                width=dp(220),
            )
            box.add_widget(btn)

        return box

    def create_layout_section(self):
        """Test block and square layouts"""
        box = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(200), spacing=dp(10)
        )

        # Block button (full width)
        btn1 = UButton(
            text="Block Button (Full Width)",
            color="blue",
            variant="solid",
            block=True,
            icon="maximize",
            size_variant="md",
        )
        box.add_widget(btn1)

        # Square buttons
        square_box = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))

        icons = ["home", "user", "settings", "bell", "heart"]
        colors_list = ["blue", "green", "purple", "orange", "red"]

        for icon, color in zip(icons, colors_list):
            btn = UButton(
                text="",
                color=color,
                variant="solid",
                icon=icon,
                square=True,
                size_variant="md",
                size_hint_x=None,
            )
            square_box.add_widget(btn)

        box.add_widget(square_box)

        return box

    def create_rounded_section(self):
        """Test rounded buttons"""
        box = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(10))

        # Normal rounded
        btn1 = UButton(
            text="Normal",
            color="blue",
            variant="solid",
            size_variant="md",
            size_hint_x=None,
            width=dp(120),
        )
        box.add_widget(btn1)

        # Fully rounded
        btn2 = UButton(
            text="Rounded",
            color="green",
            variant="solid",
            rounded=True,
            size_variant="md",
            size_hint_x=None,
            width=dp(120),
        )
        box.add_widget(btn2)

        # Rounded with icon
        btn3 = UButton(
            text="With Icon",
            color="purple",
            variant="outline",
            rounded=True,
            icon="star",
            size_variant="md",
            size_hint_x=None,
            width=dp(140),
        )
        box.add_widget(btn3)

        return box


if __name__ == "__main__":
    UButtonV2TestApp().run()
