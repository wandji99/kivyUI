"""
Test rapide UCheckbox V2 - Vérification des nouvelles fonctionnalités
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets.ucheckbox import UCheckbox, create_checkbox_with_label


class QuickCheckboxApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(20))

        # Title
        layout.add_widget(
            Label(
                text="UCheckbox V2 - Quick Test",
                size_hint_y=None,
                height=dp(40),
                font_size="20sp",
                bold=True,
            )
        )

        # 1. Variants
        variants_box = BoxLayout(spacing=dp(15), size_hint_y=None, height=dp(40))
        for variant in ["solid", "outline", "soft", "ghost"]:
            cb = UCheckbox(checked=True, variant=variant, color="primary")
            variants_box.add_widget(cb)
        layout.add_widget(variants_box)

        # 2. Sizes
        sizes_box = BoxLayout(spacing=dp(15), size_hint_y=None, height=dp(40))
        for size in ["xs", "sm", "md", "lg", "xl"]:
            cb = UCheckbox(checked=True, size_variant=size, color="success")
            sizes_box.add_widget(cb)
        layout.add_widget(sizes_box)

        # 3. Colors
        colors_box = BoxLayout(spacing=dp(15), size_hint_y=None, height=dp(40))
        for color in ["primary", "success", "warning", "error"]:
            cb = UCheckbox(checked=True, color=color, variant="soft")
            colors_box.add_widget(cb)
        layout.add_widget(colors_box)

        # 4. With label and help text
        container, cb = create_checkbox_with_label(
            text="Enable notifications",
            description="Get notified when someone mentions you",
            help_text="You can change this later in settings",
            color="purple",
            variant="outline",
        )
        layout.add_widget(container)

        # 5. With callback
        def on_change(checkbox, checked):
            print(f"✓ Checkbox changed: {checked}")

        container2, cb2 = create_checkbox_with_label(
            text="Subscribe to newsletter",
            description="With on_change callback (check console)",
            color="cyan",
            variant="soft",
            on_change=on_change,
        )
        layout.add_widget(container2)

        # 6. Indeterminate
        cb_indeterminate = UCheckbox(
            indeterminate=True, color="violet", variant="solid"
        )
        layout.add_widget(cb_indeterminate)

        return layout


if __name__ == "__main__":
    print("=" * 60)
    print("🎨 UCheckbox V2 - Quick Test")
    print("=" * 60)
    print("Testing:")
    print("  ✓ Variants (solid, outline, soft, ghost)")
    print("  ✓ Sizes (xs, sm, md, lg, xl)")
    print("  ✓ Colors (primary, success, warning, error)")
    print("  ✓ Help text")
    print("  ✓ on_change callback")
    print("  ✓ Indeterminate state")
    print("=" * 60)
    QuickCheckboxApp().run()
