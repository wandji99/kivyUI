"""
Test amélioré pour USelect avec toutes les nouvelles fonctionnalités
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from kivy.clock import Clock

from kivyui.widgets import UButton
from kivyui.widgets.uselect import USelect, create_select_with_label


class TestSelectImprovedApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        
        # Header
        layout.add_widget(Label(
            text='🎨 USelect - Test des améliorations',
            size_hint_y=None,
            height=dp(50),
            font_size='24sp',
            bold=True
        ))
        
        # Section 1: Variants
        layout.add_widget(self.create_variants_section())
        
        # Section 2: Sizes
        layout.add_widget(self.create_sizes_section())
        
        # Section 3: With Icons
        layout.add_widget(self.create_icons_section())
        
        # Section 4: States
        layout.add_widget(self.create_states_section())
        
        # Section 5: Advanced
        layout.add_widget(self.create_advanced_section())
        
        return layout
    
    def create_variants_section(self):
        """Section pour tester les variants"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(180), spacing=dp(10))
        
        section.add_widget(Label(
            text='Variants',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        variants_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, height=dp(140))
        
        # Outline (default)
        container1, select1 = create_select_with_label(
            text="Outline (default)",
            options=[
                {"text": "Option 1", "value": 1},
                {"text": "Option 2", "value": 2},
                {"text": "Option 3", "value": 3}
            ],
            variant='outline',
            color='blue'
        )
        variants_box.add_widget(container1)
        
        # Soft
        container2, select2 = create_select_with_label(
            text="Soft",
            options=[
                {"text": "Option A", "value": "a"},
                {"text": "Option B", "value": "b"},
                {"text": "Option C", "value": "c"}
            ],
            variant='soft',
            color='green'
        )
        variants_box.add_widget(container2)
        
        section.add_widget(variants_box)
        return section
    
    def create_sizes_section(self):
        """Section pour tester les tailles"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(180), spacing=dp(10))
        
        section.add_widget(Label(
            text='Sizes',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        sizes_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, height=dp(140))
        
        options = [
            {"text": "Small", "value": "s"},
            {"text": "Medium", "value": "m"},
            {"text": "Large", "value": "l"}
        ]
        
        for size in ['small', 'medium', 'large']:
            container, select = create_select_with_label(
                text=f"Size: {size}",
                options=options,
                size_variant=size,
                color='purple'
            )
            sizes_box.add_widget(container)
        
        section.add_widget(sizes_box)
        return section
    
    def create_icons_section(self):
        """Section pour tester les icônes"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(220), spacing=dp(10))
        
        section.add_widget(Label(
            text='With Icons',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        icons_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, height=dp(180))
        
        # Leading icon
        container1, select1 = create_select_with_label(
            text="With leading icon",
            options=[
                {"text": "Home", "value": "home", "icon": "home"},
                {"text": "Settings", "value": "settings", "icon": "settings"},
                {"text": "User", "value": "user", "icon": "user"}
            ],
            leading_icon='search',
            color='cyan'
        )
        icons_box.add_widget(container1)
        
        # Options with icons
        container2, select2 = create_select_with_label(
            text="Options with icons",
            options=[
                {"text": "France", "value": "fr", "icon": "flag"},
                {"text": "USA", "value": "us", "icon": "flag"},
                {"text": "Japan", "value": "jp", "icon": "flag"}
            ],
            color='orange'
        )
        icons_box.add_widget(container2)
        
        # Clearable
        container3, select3 = create_select_with_label(
            text="Clearable",
            options=[
                {"text": "Apple", "value": "apple"},
                {"text": "Banana", "value": "banana"},
                {"text": "Cherry", "value": "cherry"}
            ],
            clearable=True,
            color='red'
        )
        select3.selected_value = "apple"
        icons_box.add_widget(container3)
        
        section.add_widget(icons_box)
        return section
    
    def create_states_section(self):
        """Section pour tester les états"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(180), spacing=dp(10))
        
        section.add_widget(Label(
            text='States',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        states_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, height=dp(140))
        
        # Disabled
        container1, select1 = create_select_with_label(
            text="Disabled",
            options=[
                {"text": "Option 1", "value": 1},
                {"text": "Option 2", "value": 2}
            ],
            disabled=True,
            color='stone'
        )
        select1.selected_value = 1
        states_box.add_widget(container1)
        
        # Loading
        container2, select2 = create_select_with_label(
            text="Loading",
            options=[
                {"text": "Loading...", "value": "loading"}
            ],
            loading=True,
            color='blue'
        )
        states_box.add_widget(container2)
        
        # With disabled option
        container3, select3 = create_select_with_label(
            text="With disabled option",
            options=[
                {"text": "Enabled", "value": "enabled", "disabled": False},
                {"text": "Disabled", "value": "disabled", "disabled": True},
                {"text": "Also enabled", "value": "enabled2", "disabled": False}
            ],
            color='violet'
        )
        states_box.add_widget(container3)
        
        section.add_widget(states_box)
        return section
    
    def create_advanced_section(self):
        """Section pour tester les fonctionnalités avancées"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(180), spacing=dp(10))
        
        section.add_widget(Label(
            text='Advanced Features',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        advanced_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, height=dp(140))
        
        # Required with validation
        container1, self.required_select = create_select_with_label(
            text="Required field",
            options=[
                {"text": "Valid option 1", "value": 1},
                {"text": "Valid option 2", "value": 2}
            ],
            required=True,
            color='red'
        )
        advanced_box.add_widget(container1)
        
        # Validate button
        validate_btn = UButton(
            text='Validate required field',
            icon='check-circle',
            color='green',
            size_hint=(None, None),
            size=(dp(200), dp(40))
        )
        validate_btn.bind(on_release=self.validate_required)
        advanced_box.add_widget(validate_btn)
        
        # Ghost variant
        container2, select2 = create_select_with_label(
            text="Ghost variant",
            options=[
                {"text": "Ghost 1", "value": "g1"},
                {"text": "Ghost 2", "value": "g2"}
            ],
            variant='ghost',
            color='indigo'
        )
        advanced_box.add_widget(container2)
        
        section.add_widget(advanced_box)
        return section
    
    def validate_required(self, instance):
        """Validate the required select"""
        if self.required_select.validate():
            print("✓ Validation passed")
        else:
            print("✗ Validation failed:", self.required_select.error_message)


if __name__ == '__main__':
    TestSelectImprovedApp().run()
