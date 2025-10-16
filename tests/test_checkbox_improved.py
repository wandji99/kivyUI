"""
Test amélioré pour UCheckbox avec toutes les nouvelles fonctionnalités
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
    UCheckboxGroup
)


class TestCheckboxImprovedApp(App):
    def build(self):
        # Main scroll container
        scroll = ScrollView()
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20), size_hint_y=None)
        layout.bind(minimum_height=layout.setter('height'))
        
        # Header
        layout.add_widget(Label(
            text='🎨 UCheckbox - Test des améliorations',
            size_hint_y=None,
            height=dp(50),
            font_size='24sp',
            bold=True
        ))
        
        # Section 1: Basic checkboxes
        layout.add_widget(self.create_basic_section())
        
        # Section 2: Sizes
        layout.add_widget(self.create_sizes_section())
        
        # Section 3: Colors
        layout.add_widget(self.create_colors_section())
        
        # Section 4: States
        layout.add_widget(self.create_states_section())
        
        # Section 5: With labels and descriptions
        layout.add_widget(self.create_labels_section())
        
        # Section 6: Groups
        layout.add_widget(self.create_groups_section())
        
        # Section 7: Indeterminate
        layout.add_widget(self.create_indeterminate_section())
        
        # Section 8: Validation
        layout.add_widget(self.create_validation_section())
        
        scroll.add_widget(layout)
        return scroll
    
    def create_basic_section(self):
        """Section pour tester les checkboxes basiques"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(120), spacing=dp(10))
        
        section.add_widget(Label(
            text='Basic Checkboxes',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        checkboxes = BoxLayout(spacing=dp(20), size_hint_y=None, height=dp(30))
        
        # Unchecked
        cb1 = UCheckbox()
        checkboxes.add_widget(cb1)
        
        # Checked
        cb2 = UCheckbox(checked=True)
        checkboxes.add_widget(cb2)
        
        # With custom icon
        cb3 = UCheckbox(checked=True, check_icon='heart')
        checkboxes.add_widget(cb3)
        
        section.add_widget(checkboxes)
        return section
    
    def create_sizes_section(self):
        """Section pour tester les tailles"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(120), spacing=dp(10))
        
        section.add_widget(Label(
            text='Sizes',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        sizes_box = BoxLayout(spacing=dp(20), size_hint_y=None, height=dp(30))
        
        for size in ['small', 'medium', 'large']:
            cb = UCheckbox(checked=True, size_variant=size, color='blue')
            sizes_box.add_widget(cb)
        
        section.add_widget(sizes_box)
        return section
    
    def create_colors_section(self):
        """Section pour tester les couleurs"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(120), spacing=dp(10))
        
        section.add_widget(Label(
            text='Colors',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        colors_box = BoxLayout(spacing=dp(15), size_hint_y=None, height=dp(30))
        
        for color in ['blue', 'green', 'red', 'purple', 'orange', 'cyan']:
            cb = UCheckbox(checked=True, color=color)
            colors_box.add_widget(cb)
        
        section.add_widget(colors_box)
        return section
    
    def create_states_section(self):
        """Section pour tester les états"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150), spacing=dp(10))
        
        section.add_widget(Label(
            text='States',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        states_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, height=dp(100))
        
        # Normal
        container1, cb1 = create_checkbox_with_label(
            text="Normal checkbox",
            color='blue'
        )
        states_box.add_widget(container1)
        
        # Disabled unchecked
        container2, cb2 = create_checkbox_with_label(
            text="Disabled unchecked",
            disabled=True,
            color='stone'
        )
        states_box.add_widget(container2)
        
        # Disabled checked
        container3, cb3 = create_checkbox_with_label(
            text="Disabled checked",
            checked=True,
            disabled=True,
            color='stone'
        )
        states_box.add_widget(container3)
        
        section.add_widget(states_box)
        return section
    
    def create_labels_section(self):
        """Section pour tester avec labels et descriptions"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(200), spacing=dp(10))
        
        section.add_widget(Label(
            text='With Labels & Descriptions',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        labels_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, height=dp(150))
        
        # Simple label
        container1, cb1 = create_checkbox_with_label(
            text="Accept terms and conditions",
            color='blue'
        )
        labels_box.add_widget(container1)
        
        # With description
        container2, cb2 = create_checkbox_with_label(
            text="Subscribe to newsletter",
            description="Receive weekly updates about new features",
            color='green',
            checked=True
        )
        labels_box.add_widget(container2)
        
        # Another with description
        container3, cb3 = create_checkbox_with_label(
            text="Enable notifications",
            description="Get notified when someone mentions you",
            color='purple'
        )
        labels_box.add_widget(container3)
        
        section.add_widget(labels_box)
        return section
    
    def create_groups_section(self):
        """Section pour tester les groupes"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(250), spacing=dp(10))
        
        section.add_widget(Label(
            text='Checkbox Groups',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        # Create group
        items = [
            {"text": "JavaScript", "value": "js", "description": "The language of the web"},
            {"text": "Python", "value": "py", "description": "Simple and powerful"},
            {"text": "Rust", "value": "rust", "description": "Memory safe and fast"},
            {"text": "Go", "value": "go", "description": "Built for concurrency"}
        ]
        
        self.languages_group, self.languages_checkboxes = create_checkbox_group(
            items,
            color='cyan'
        )
        
        section.add_widget(self.languages_group)
        
        # Buttons to control group
        buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(40))
        
        check_all_btn = UButton(
            text='Check All',
            icon='square-check',
            color='green',
            size_hint_x=None,
            width=dp(120)
        )
        check_all_btn.bind(on_release=lambda x: self.languages_group.check_all())
        
        uncheck_all_btn = UButton(
            text='Uncheck All',
            icon='square',
            color='red',
            variant='outline',
            size_hint_x=None,
            width=dp(130)
        )
        uncheck_all_btn.bind(on_release=lambda x: self.languages_group.uncheck_all())
        
        get_values_btn = UButton(
            text='Get Values',
            icon='list',
            color='blue',
            size_hint_x=None,
            width=dp(120)
        )
        get_values_btn.bind(on_release=self.show_selected_languages)
        
        buttons.add_widget(check_all_btn)
        buttons.add_widget(uncheck_all_btn)
        buttons.add_widget(get_values_btn)
        
        section.add_widget(buttons)
        return section
    
    def create_indeterminate_section(self):
        """Section pour tester l'état indeterminate"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(200), spacing=dp(10))
        
        section.add_widget(Label(
            text='Indeterminate State',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        # Select all checkbox
        select_all_container, self.select_all_cb = create_checkbox_with_label(
            text="Select all options",
            color='violet'
        )
        section.add_widget(select_all_container)
        
        # Sub-options
        sub_options = BoxLayout(orientation='vertical', spacing=dp(8), size_hint_y=None, height=dp(120), padding=[dp(30), 0, 0, 0])
        
        self.sub_checkboxes = []
        for i, option in enumerate(['Option 1', 'Option 2', 'Option 3']):
            container, cb = create_checkbox_with_label(
                text=option,
                color='violet'
            )
            cb.bind(checked=self.update_select_all_state)
            self.sub_checkboxes.append(cb)
            sub_options.add_widget(container)
        
        section.add_widget(sub_options)
        
        # Bind select all
        self.select_all_cb.bind(checked=self.on_select_all_change)
        
        return section
    
    def create_validation_section(self):
        """Section pour tester la validation"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150), spacing=dp(10))
        
        section.add_widget(Label(
            text='Validation (Required)',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        # Required checkbox
        container, self.terms_cb = create_checkbox_with_label(
            text="I accept the terms and conditions",
            description="You must accept to continue",
            required=True,
            color='red'
        )
        section.add_widget(container)
        
        # Validate button
        validate_btn = UButton(
            text='Validate',
            icon='circle-check',
            color='green',
            size_hint=(None, None),
            size=(dp(150), dp(40))
        )
        validate_btn.bind(on_release=self.validate_terms)
        section.add_widget(validate_btn)
        
        return section
    
    def show_selected_languages(self, instance):
        """Show selected languages"""
        values = self.languages_group.get_checked_values()
        print(f"✓ Selected languages: {values}")
    
    def update_select_all_state(self, instance, value):
        """Update select all checkbox state based on sub-checkboxes"""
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
    
    def validate_terms(self, instance):
        """Validate terms checkbox"""
        if self.terms_cb.validate():
            print("✓ Validation passed")
        else:
            print(f"✗ Validation failed: {self.terms_cb.error_message}")


if __name__ == '__main__':
    TestCheckboxImprovedApp().run()
