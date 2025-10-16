"""
UCheckbox Showcase - Démonstration complète du widget
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets.ucheckbox import (
    UCheckbox,
    create_checkbox_with_label,
    create_checkbox_group,
)


class UCheckboxShowcaseApp(App):
    def build(self):
        scroll = ScrollView()
        layout = BoxLayout(
            orientation="vertical", padding=dp(30), spacing=dp(40), size_hint_y=None
        )
        layout.bind(minimum_height=layout.setter("height"))

        # Title
        title = Label(
            text="UCheckbox Showcase",
            size_hint_y=None,
            height=dp(80),
            font_size="32sp",
            bold=True,
        )
        layout.add_widget(title)

        # Add all sections
        sections = [
            ("Variants", self.create_variants_demo()),
            ("Sizes", self.create_sizes_demo()),
            ("Colors", self.create_colors_demo()),
            ("States", self.create_states_demo()),
            ("With Labels", self.create_labels_demo()),
            ("Indeterminate", self.create_indeterminate_demo()),
            ("Groups", self.create_groups_demo()),
        ]

        for title, section in sections:
            layout.add_widget(self.create_divider(title))
            layout.add_widget(section)

        scroll.add_widget(layout)
        return scroll

    def create_divider(self, title):
        """Create a section divider"""
        container = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(50), spacing=dp(10)
        )

        label = Label(
            text=title,
            size_hint_y=None,
            height=dp(40),
            font_size="22sp",
            bold=True,
            color=(0.3, 0.7, 1, 1),
        )
        container.add_widget(label)

        return container

    def create_variants_demo(self):
        """Demo of all variants"""
        container = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(200), spacing=dp(15)
        )

        for variant in ["solid", "outline", "soft", "ghost"]:
            row = BoxLayout(spacing=dp(20), size_hint_y=None, height=dp(40))

            # Label
            label = Label(
                text=f"{variant.capitalize()}:",
                size_hint_x=0.2,
                font_size="16sp",
                color=(0.8, 0.8, 0.8, 1),
            )
            row.add_widget(label)

            # Checkboxes
            checkboxes = BoxLayout(spacing=dp(15))

            cb1 = UCheckbox(variant=variant, color="primary")
            cb2 = UCheckbox(checked=True, variant=variant, color="primary")
            cb3 = UCheckbox(indeterminate=True, variant=variant, color="primary")

            checkboxes.add_widget(cb1)
            checkboxes.add_widget(cb2)
            checkboxes.add_widget(cb3)

            row.add_widget(checkboxes)
            container.add_widget(row)

        return container

    def create_sizes_demo(self):
        """Demo of all sizes"""
        container = BoxLayout(
            spacing=dp(30), size_hint_y=None, height=dp(100), padding=[0, dp(20), 0, 0]
        )

        for size in ["xs", "sm", "md", "lg", "xl"]:
            size_box = BoxLayout(orientation="vertical", spacing=dp(10))

            cb = UCheckbox(checked=True, size_variant=size, color="success")
            size_box.add_widget(cb)

            label = Label(
                text=size,
                size_hint_y=None,
                height=dp(20),
                font_size="14sp",
                color=(0.6, 0.6, 0.6, 1),
            )
            size_box.add_widget(label)

            container.add_widget(size_box)

        return container

    def create_colors_demo(self):
        """Demo of all colors"""
        container = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(150), spacing=dp(15)
        )

        # Semantic colors
        semantic = BoxLayout(spacing=dp(15), size_hint_y=None, height=dp(60))
        for color in ["primary", "success", "warning", "error"]:
            c, cb = create_checkbox_with_label(
                text=color.capitalize(), checked=True, color=color, variant="solid"
            )
            semantic.add_widget(c)
        container.add_widget(semantic)

        # Custom colors
        custom = BoxLayout(spacing=dp(15), size_hint_y=None, height=dp(60))
        for color in ["purple", "cyan", "pink", "orange"]:
            c, cb = create_checkbox_with_label(
                text=color.capitalize(), checked=True, color=color, variant="soft"
            )
            custom.add_widget(c)
        container.add_widget(custom)

        return container

    def create_states_demo(self):
        """Demo of different states"""
        container = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(180), spacing=dp(12)
        )

        # Normal
        c1, cb1 = create_checkbox_with_label(
            text="Normal checkbox",
            description="Hover to see ring effect",
            color="primary",
        )
        container.add_widget(c1)

        # Disabled
        c2, cb2 = create_checkbox_with_label(
            text="Disabled checkbox",
            description="Cannot be interacted with",
            checked=True,
            disabled=True,
        )
        container.add_widget(c2)

        # Required
        c3, cb3 = create_checkbox_with_label(
            text="Required checkbox",
            description="Must be checked",
            required=True,
            color="error",
        )
        container.add_widget(c3)

        return container

    def create_labels_demo(self):
        """Demo with labels and help text"""
        container = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(200), spacing=dp(12)
        )

        # Simple
        c1, cb1 = create_checkbox_with_label(
            text="Accept terms and conditions", color="primary"
        )
        container.add_widget(c1)

        # With description
        c2, cb2 = create_checkbox_with_label(
            text="Subscribe to newsletter",
            description="Receive weekly updates about new features",
            checked=True,
            color="success",
            variant="soft",
        )
        container.add_widget(c2)

        # With help text
        c3, cb3 = create_checkbox_with_label(
            text="Enable notifications",
            description="Get notified when someone mentions you",
            help_text="You can change this later in settings",
            color="purple",
            variant="outline",
        )
        container.add_widget(c3)

        return container

    def create_indeterminate_demo(self):
        """Demo of indeterminate state"""
        container = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(200), spacing=dp(12)
        )

        # Select all
        c_all, self.select_all_cb = create_checkbox_with_label(
            text="Select all options",
            description="Click to toggle all",
            color="violet",
            variant="solid",
        )
        container.add_widget(c_all)

        # Sub options
        sub_container = BoxLayout(
            orientation="vertical",
            spacing=dp(8),
            size_hint_y=None,
            height=dp(120),
            padding=[dp(30), 0, 0, 0],
        )

        self.sub_checkboxes = []
        for option in ["Option 1", "Option 2", "Option 3"]:
            c, cb = create_checkbox_with_label(
                text=option, color="violet", variant="soft"
            )
            cb.bind(checked=self.update_select_all)
            self.sub_checkboxes.append(cb)
            sub_container.add_widget(c)

        container.add_widget(sub_container)

        self.select_all_cb.bind(checked=self.on_select_all)

        return container

    def create_groups_demo(self):
        """Demo of checkbox groups"""
        container = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(200), spacing=dp(12)
        )

        items = [
            {
                "text": "JavaScript",
                "value": "js",
                "description": "The language of the web",
            },
            {"text": "Python", "value": "py", "description": "Simple and powerful"},
            {"text": "Rust", "value": "rust", "description": "Memory safe and fast"},
        ]

        group, checkboxes = create_checkbox_group(items, color="cyan", variant="soft")

        container.add_widget(group)

        return container

    def update_select_all(self, instance, value):
        """Update select all state"""
        checked = sum(1 for cb in self.sub_checkboxes if cb.checked)

        if checked == 0:
            self.select_all_cb.checked = False
            self.select_all_cb.indeterminate = False
        elif checked == len(self.sub_checkboxes):
            self.select_all_cb.checked = True
            self.select_all_cb.indeterminate = False
        else:
            self.select_all_cb.indeterminate = True

    def on_select_all(self, instance, value):
        """Handle select all"""
        if value:
            for cb in self.sub_checkboxes:
                cb.checked = True
        else:
            if not instance.indeterminate:
                for cb in self.sub_checkboxes:
                    cb.checked = False


if __name__ == "__main__":
    UCheckboxShowcaseApp().run()
