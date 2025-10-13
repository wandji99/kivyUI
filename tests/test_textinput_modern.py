"""
Test moderne pour UTextInput avec toutes les nouvelles fonctionnalités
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
from kivyui.widgets.utextinput import UTextInput, create_input_with_label


class TestTextInputModernApp(App):
    def build(self):
        # Main scroll container
        scroll = ScrollView()
        layout = BoxLayout(
            orientation="vertical", padding=dp(20), spacing=dp(20), size_hint_y=None
        )
        layout.bind(minimum_height=layout.setter("height"))

        # Header
        layout.add_widget(
            Label(
                text="🎨 UTextInput - Test moderne",
                size_hint_y=None,
                height=dp(50),
                font_size="24sp",
                bold=True,
            )
        )

        # Section 1: Variants
        layout.add_widget(self.create_variants_section())

        # Section 2: Sizes
        layout.add_widget(self.create_sizes_section())

        # Section 3: With Icons
        layout.add_widget(self.create_icons_section())

        # Section 4: States
        layout.add_widget(self.create_states_section())

        # Section 5: Validation
        layout.add_widget(self.create_validation_section())

        # Section 6: Advanced
        layout.add_widget(self.create_advanced_section())

        scroll.add_widget(layout)
        return scroll

    def create_variants_section(self):
        """Section pour tester les variants"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(280), spacing=dp(10)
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

        variants_box = BoxLayout(
            orientation="vertical", spacing=dp(10), size_hint_y=None, height=dp(240)
        )

        # Outline (default)
        container1, input1 = create_input_with_label(
            label_text="Outline (default)",
            hint_text="Enter text...",
            variant="outline",
            color="blue",
        )
        variants_box.add_widget(container1)

        # Soft
        container2, input2 = create_input_with_label(
            label_text="Soft", hint_text="Enter text...", variant="soft", color="green"
        )
        variants_box.add_widget(container2)

        # Ghost
        container3, input3 = create_input_with_label(
            label_text="Ghost",
            hint_text="Enter text...",
            variant="ghost",
            color="purple",
        )
        variants_box.add_widget(container3)

        # None
        container4, input4 = create_input_with_label(
            label_text="None", hint_text="Enter text...", variant="none", color="cyan"
        )
        variants_box.add_widget(container4)

        section.add_widget(variants_box)
        return section

    def create_sizes_section(self):
        """Section pour tester les tailles"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(350), spacing=dp(10)
        )

        section.add_widget(
            Label(
                text="Sizes",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        sizes_box = BoxLayout(
            orientation="vertical", spacing=dp(10), size_hint_y=None, height=dp(310)
        )

        for size in ["xs", "sm", "md", "lg", "xl"]:
            container, input_widget = create_input_with_label(
                label_text=f"Size: {size}",
                hint_text=f"{size.upper()} input",
                size_variant=size,
                color="blue",
            )
            sizes_box.add_widget(container)

        section.add_widget(sizes_box)
        return section

    def create_icons_section(self):
        """Section pour tester les icônes"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(280), spacing=dp(10)
        )

        section.add_widget(
            Label(
                text="With Icons",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        icons_box = BoxLayout(
            orientation="vertical", spacing=dp(10), size_hint_y=None, height=dp(240)
        )

        # Leading icon
        container1, input1 = create_input_with_label(
            label_text="With leading icon",
            hint_text="Search...",
            leading_icon="search",
            color="cyan",
        )
        icons_box.add_widget(container1)

        # Trailing icon
        container2, input2 = create_input_with_label(
            label_text="With trailing icon",
            hint_text="Enter email...",
            trailing_icon="mail",
            color="orange",
        )
        icons_box.add_widget(container2)

        # Both icons
        container3, input3 = create_input_with_label(
            label_text="With both icons",
            hint_text="Username",
            leading_icon="user",
            trailing_icon="check",
            color="green",
        )
        icons_box.add_widget(container3)

        # Clearable
        container4, input4 = create_input_with_label(
            label_text="Clearable",
            hint_text="Type to see clear button",
            clearable=True,
            color="red",
        )
        input4.text = "Clear me!"
        icons_box.add_widget(container4)

        section.add_widget(icons_box)
        return section

    def create_states_section(self):
        """Section pour tester les états"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(280), spacing=dp(10)
        )

        section.add_widget(
            Label(
                text="States",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        states_box = BoxLayout(
            orientation="vertical", spacing=dp(10), size_hint_y=None, height=dp(240)
        )

        # Normal
        container1, input1 = create_input_with_label(
            label_text="Normal", hint_text="Normal state", color="blue"
        )
        states_box.add_widget(container1)

        # Disabled
        container2, input2 = create_input_with_label(
            label_text="Disabled",
            hint_text="Disabled state",
            disabled=True,
            color="stone",
        )
        input2.text = "Cannot edit"
        states_box.add_widget(container2)

        # Error
        container3, input3 = create_input_with_label(
            label_text="Error", hint_text="Error state", color="red"
        )
        input3.error = True
        input3.error_message = "This field has an error"
        states_box.add_widget(container3)

        # Loading
        container4, input4 = create_input_with_label(
            label_text="Loading", hint_text="Loading state", loading=True, color="blue"
        )
        states_box.add_widget(container4)

        section.add_widget(states_box)
        return section

    def create_validation_section(self):
        """Section pour tester la validation"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(350), spacing=dp(10)
        )

        section.add_widget(
            Label(
                text="Validation",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        validation_box = BoxLayout(
            orientation="vertical", spacing=dp(10), size_hint_y=None, height=dp(310)
        )

        # Required
        container1, self.required_input = create_input_with_label(
            label_text="Required field *",
            hint_text="This field is required",
            required=True,
            color="red",
        )
        validation_box.add_widget(container1)

        # Min length
        container2, self.min_length_input = create_input_with_label(
            label_text="Min 5 characters",
            hint_text="Enter at least 5 characters",
            min_length=5,
            color="orange",
        )
        validation_box.add_widget(container2)

        # Max length with counter
        container3, self.max_length_input = create_input_with_label(
            label_text="Max 20 characters",
            hint_text="Maximum 20 characters",
            max_length=20,
            show_counter=True,
            color="blue",
        )
        validation_box.add_widget(container3)

        # Email pattern
        container4, self.email_input = create_input_with_label(
            label_text="Email",
            hint_text="Enter valid email",
            pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
            leading_icon="mail",
            color="cyan",
        )
        validation_box.add_widget(container4)

        # Validate button
        validate_btn = UButton(
            text="Validate All",
            icon="check-circle",
            color="green",
            size_hint=(None, None),
            size=(dp(150), dp(40)),
        )
        validate_btn.bind(on_release=self.validate_all)
        validation_box.add_widget(validate_btn)

        section.add_widget(validation_box)
        return section

    def create_advanced_section(self):
        """Section pour tester les fonctionnalités avancées"""
        section = BoxLayout(
            orientation="vertical", size_hint_y=None, height=dp(280), spacing=dp(10)
        )

        section.add_widget(
            Label(
                text="Advanced Features",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        advanced_box = BoxLayout(
            orientation="vertical", spacing=dp(10), size_hint_y=None, height=dp(240)
        )

        # Password
        container1, input1 = create_input_with_label(
            label_text="Password",
            hint_text="Enter password",
            password=True,
            leading_icon="lock",
            color="violet",
        )
        advanced_box.add_widget(container1)

        # Multiline
        container2, input2 = create_input_with_label(
            label_text="Multiline",
            hint_text="Enter multiple lines...",
            multiline=True,
            max_length=200,
            show_counter=True,
            color="indigo",
        )
        advanced_box.add_widget(container2)

        # Clickable icons
        container3, input3 = create_input_with_label(
            label_text="Clickable icons",
            hint_text="Click the icons",
            leading_icon="info",
            trailing_icon="external-link",
            color="blue",
        )
        input3.on_leading_icon_press = lambda: print("✓ Leading icon clicked!")
        input3.on_trailing_icon_press = lambda: print("✓ Trailing icon clicked!")
        advanced_box.add_widget(container3)

        section.add_widget(advanced_box)
        return section

    def validate_all(self, instance):
        """Validate all inputs"""
        print("\n=== Validation Results ===")

        results = []
        results.append(("Required", self.required_input.validate()))
        results.append(("Min Length", self.min_length_input.validate()))
        results.append(("Max Length", self.max_length_input.validate()))
        results.append(("Email", self.email_input.validate()))

        for name, valid in results:
            status = "✓" if valid else "✗"
            print(f"{status} {name}: {'Valid' if valid else 'Invalid'}")

        all_valid = all(valid for _, valid in results)
        print(f"\n{'✓ All valid!' if all_valid else '✗ Some fields are invalid'}")


if __name__ == "__main__":
    TestTextInputModernApp().run()
