"""
Test UCheckbox V2 - Améliorations inspirées de NuxtUI
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets import UButton
from kivyui.widgets.ucheckbox import (
    UCheckbox,
    create_checkbox_with_label,
    create_checkbox_group,
)


class TestCheckboxV2App(App):
    def build(self):
        scroll = ScrollView()
        layout = BoxLayout(
            orientation="vertical", padding=dp(20), spacing=dp(30), size_hint_y=None
        )
        layout.bind(minimum_height=layout.setter("height"))

        # Header
        header = Label(
            text="🎨 UCheckbox V2 - NuxtUI Inspired",
            size_hint_y=None,
            height=dp(60),
            font_size="28sp",
            bold=True,
        )
        layout.add_widget(header)

        # Sections
        layout.add_widget(self.create_variants_section())
        layout.add_widget(self.create_sizes_section())
        layout.add_widget(self.create_colors_section())
        layout.add_widget(self.create_states_section())
        layout.add_widget(self.create_labels_section())
        layout.add_widget(self.create_indeterminate_section())
        layout.add_widget(self.create_interactive_section())

        scroll.add_widget(layout)
        return scroll

    def create_section_header(self, title, subtitle=""):
        """Helper to create section headers"""
        container = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(60), spacing=dp(5)
        )

        title_label = Label(
            text=title,
            size_hint_y=None,
            height=dp(30),
            font_size="20sp",
            bold=True,
            color=(1, 1, 1, 1),
        )
        container.add_widget(title_label)

        if subtitle:
            subtitle_label = Label(
                text=subtitle,
                size_hint_y=None,
                height=dp(20),
                font_size="13sp",
                color=(0.6, 0.6, 0.6, 1),
            )
            container.add_widget(subtitle_label)

        return container

    def create_variants_section(self):
        """Test all variants"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(250), spacing=dp(15)
        )

        section.add_widget(
            self.create_section_header(
                "Variants", "solid, outline, soft, ghost - inspired by NuxtUI"
            )
        )

        variants_grid = BoxLayout(
            orientation="vertical", spacing=dp(12), size_hint_y=None, height=dp(160)
        )

        for variant in ["solid", "outline", "soft", "ghost"]:
            row = BoxLayout(spacing=dp(15), size_hint_y=None, height=dp(35))

            # Label
            variant_label = Label(
                text=variant.capitalize(),
                size_hint_x=0.2,
                size_hint_y=None,
                height=dp(30),
                font_size="14sp",
                color=(0.8, 0.8, 0.8, 1),
            )
            row.add_widget(variant_label)

            # Checkboxes
            checkboxes_row = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(30))

            # Unchecked
            cb1 = UCheckbox(variant=variant, color="primary")
            checkboxes_row.add_widget(cb1)

            # Checked
            cb2 = UCheckbox(checked=True, variant=variant, color="primary")
            checkboxes_row.add_widget(cb2)

            # Indeterminate
            cb3 = UCheckbox(indeterminate=True, variant=variant, color="primary")
            checkboxes_row.add_widget(cb3)

            # Disabled
            cb4 = UCheckbox(checked=True, disabled=True, variant=variant, color="stone")
            checkboxes_row.add_widget(cb4)

            row.add_widget(checkboxes_row)
            variants_grid.add_widget(row)

        section.add_widget(variants_grid)
        return section

    def create_sizes_section(self):
        """Test all sizes"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(180), spacing=dp(15)
        )

        section.add_widget(
            self.create_section_header("Sizes", "xs, sm, md, lg, xl")
        )

        sizes_box = BoxLayout(
            spacing=dp(20), size_hint_y=None, height=dp(80), padding=[0, dp(10), 0, 0]
        )

        for size in ["xs", "sm", "md", "lg", "xl"]:
            size_container = BoxLayout(
                orientation="vertical", spacing=dp(8), size_hint_x=None, width=dp(60)
            )

            cb = UCheckbox(checked=True, size_variant=size, color="primary")
            size_container.add_widget(cb)

            size_label = Label(
                text=size,
                size_hint_y=None,
                height=dp(20),
                font_size="12sp",
                color=(0.6, 0.6, 0.6, 1),
            )
            size_container.add_widget(size_label)

            sizes_box.add_widget(size_container)

        section.add_widget(sizes_box)
        return section

    def create_colors_section(self):
        """Test all colors"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(200), spacing=dp(15)
        )

        section.add_widget(
            self.create_section_header(
                "Colors", "primary, success, warning, error + custom colors"
            )
        )

        # Semantic colors
        semantic_box = BoxLayout(spacing=dp(15), size_hint_y=None, height=dp(40))
        for color in ["primary", "success", "warning", "error"]:
            container, cb = create_checkbox_with_label(
                text=color.capitalize(), checked=True, color=color, variant="solid"
            )
            semantic_box.add_widget(container)
        section.add_widget(semantic_box)

        # Custom colors
        custom_box = BoxLayout(spacing=dp(15), size_hint_y=None, height=dp(40))
        for color in ["purple", "cyan", "pink", "orange"]:
            container, cb = create_checkbox_with_label(
                text=color.capitalize(), checked=True, color=color, variant="soft"
            )
            custom_box.add_widget(container)
        section.add_widget(custom_box)

        return section

    def create_states_section(self):
        """Test different states"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(220), spacing=dp(15)
        )

        section.add_widget(
            self.create_section_header("States", "Normal, Hover, Disabled, Required")
        )

        states_grid = BoxLayout(
            orientation="vertical", spacing=dp(10), size_hint_y=None, height=dp(140)
        )

        # Normal
        container1, cb1 = create_checkbox_with_label(
            text="Normal checkbox",
            description="Hover to see ring effect",
            color="primary",
            variant="solid",
        )
        states_grid.add_widget(container1)

        # Disabled
        container2, cb2 = create_checkbox_with_label(
            text="Disabled checkbox",
            description="Cannot be interacted with",
            checked=True,
            disabled=True,
            color="stone",
        )
        states_grid.add_widget(container2)

        # Required
        container3, cb3 = create_checkbox_with_label(
            text="Required checkbox",
            description="Must be checked",
            required=True,
            color="error",
        )
        states_grid.add_widget(container3)

        section.add_widget(states_grid)
        return section

    def create_labels_section(self):
        """Test with labels, descriptions, and help text"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(250), spacing=dp(15)
        )

        section.add_widget(
            self.create_section_header(
                "Labels & Help Text", "Label, description, and help text support"
            )
        )

        labels_box = BoxLayout(
            orientation="vertical", spacing=dp(12), size_hint_y=None, height=dp(170)
        )

        # Simple label
        container1, cb1 = create_checkbox_with_label(
            text="Accept terms and conditions", color="primary", variant="solid"
        )
        labels_box.add_widget(container1)

        # With description
        container2, cb2 = create_checkbox_with_label(
            text="Subscribe to newsletter",
            description="Receive weekly updates about new features and improvements",
            checked=True,
            color="success",
            variant="soft",
        )
        labels_box.add_widget(container2)

        # With help text (NEW)
        container3, cb3 = create_checkbox_with_label(
            text="Enable notifications",
            description="Get notified when someone mentions you",
            help_text="You can change this later in settings",
            color="purple",
            variant="outline",
        )
        labels_box.add_widget(container3)

        section.add_widget(labels_box)
        return section

    def create_indeterminate_section(self):
        """Test indeterminate state"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(250), spacing=dp(15)
        )

        section.add_widget(
            self.create_section_header(
                "Indeterminate State", "Useful for 'select all' scenarios"
            )
        )

        # Select all checkbox
        select_all_container, self.select_all_cb = create_checkbox_with_label(
            text="Select all options",
            description="Click to toggle all sub-options",
            color="violet",
            variant="solid",
        )
        section.add_widget(select_all_container)

        # Sub-options
        sub_options = BoxLayout(
            orientation="vertical",
            spacing=dp(8),
            size_hint_y=None,
            height=dp(120),
            padding=[dp(30), 0, 0, 0],
        )

        self.sub_checkboxes = []
        for i, option in enumerate(["Option 1", "Option 2", "Option 3"]):
            container, cb = create_checkbox_with_label(
                text=option, color="violet", variant="soft"
            )
            cb.bind(checked=self.update_select_all_state)
            self.sub_checkboxes.append(cb)
            sub_options.add_widget(container)

        section.add_widget(sub_options)

        # Bind select all
        self.select_all_cb.bind(checked=self.on_select_all_change)

        return section

    def create_interactive_section(self):
        """Interactive demo with callbacks"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(200), spacing=dp(15)
        )

        section.add_widget(
            self.create_section_header(
                "Interactive Demo", "With on_change callback"
            )
        )

        # Status label
        self.status_label = Label(
            text="Status: Waiting for interaction...",
            size_hint_y=None,
            height=dp(30),
            font_size="14sp",
            color=(0.7, 0.7, 0.7, 1),
        )
        section.add_widget(self.status_label)

        # Interactive checkboxes
        interactive_box = BoxLayout(
            orientation="vertical", spacing=dp(10), size_hint_y=None, height=dp(100)
        )

        for i, (text, color) in enumerate(
            [
                ("Feature A", "blue"),
                ("Feature B", "green"),
                ("Feature C", "purple"),
            ]
        ):
            container, cb = create_checkbox_with_label(
                text=text,
                description=f"Toggle {text}",
                color=color,
                variant="soft",
                on_change=self.on_checkbox_change,
            )
            interactive_box.add_widget(container)

        section.add_widget(interactive_box)
        return section

    def update_select_all_state(self, instance, value):
        """Update select all checkbox state"""
        checked_count = sum(1 for cb in self.sub_checkboxes if cb.checked)

        if checked_count == 0:
            self.select_all_cb.checked = False
            self.select_all_cb.indeterminate = False
        elif checked_count == len(self.sub_checkboxes):
            self.select_all_cb.checked = True
            self.select_all_cb.indeterminate = False
        else:
            self.select_all_cb.checked = False
            self.select_all_cb.indeterminate = True

    def on_select_all_change(self, instance, value):
        """Handle select all checkbox change"""
        if value:
            for cb in self.sub_checkboxes:
                cb.checked = True
        else:
            if not instance.indeterminate:
                for cb in self.sub_checkboxes:
                    cb.checked = False

    def on_checkbox_change(self, checkbox, checked):
        """Handle checkbox change"""
        status = "✓ Checked" if checked else "✗ Unchecked"
        self.status_label.text = f"Status: {status} - Value: {checkbox.value}"
        print(f"{status}: {checkbox.value}")


if __name__ == "__main__":
    print("=" * 60)
    print("🎨 UCheckbox V2 - NuxtUI Inspired Improvements")
    print("=" * 60)
    print("New features:")
    print("  • Variants: solid, outline, soft, ghost")
    print("  • Ring/focus effects on hover")
    print("  • Better size system: xs, sm, md, lg, xl")
    print("  • Semantic colors: primary, success, warning, error")
    print("  • Help text support")
    print("  • on_change callback")
    print("  • Improved animations with scale effect")
    print("=" * 60)
    TestCheckboxV2App().run()
