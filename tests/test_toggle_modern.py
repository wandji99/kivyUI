"""
Test moderne pour UToggle avec toutes les nouvelles fonctionnalités
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets import UButton
from kivyui.widgets.utoggle import UToggle, create_toggle_with_label


class TestToggleModernApp(App):
    def build(self):
        # Main scroll container
        scroll = ScrollView()
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20), size_hint_y=None)
        layout.bind(minimum_height=layout.setter('height'))
        
        # Header
        layout.add_widget(Label(
            text='🎨 UToggle - Test moderne',
            size_hint_y=None,
            height=dp(50),
            font_size='24sp',
            bold=True
        ))
        
        # Section 1: Basic toggles
        layout.add_widget(self.create_basic_section())
        
        # Section 2: Sizes
        layout.add_widget(self.create_sizes_section())
        
        # Section 3: With icons
        layout.add_widget(self.create_icons_section())
        
        # Section 4: With labels
        layout.add_widget(self.create_labels_section())
        
        # Section 5: States
        layout.add_widget(self.create_states_section())
        
        # Section 6: With descriptions
        layout.add_widget(self.create_descriptions_section())
        
        # Section 7: Validation
        layout.add_widget(self.create_validation_section())
        
        scroll.add_widget(layout)
        return scroll
    
    def create_basic_section(self):
        """Section pour tester les toggles basiques"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(120), spacing=dp(10))
        
        section.add_widget(Label(
            text='Basic Toggles',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        toggles = BoxLayout(spacing=dp(20), size_hint_y=None, height=dp(80))
        
        # Off
        container1, toggle1 = create_toggle_with_label(
            text="Toggle Off",
            color='green'
        )
        toggles.add_widget(container1)
        
        # On
        container2, toggle2 = create_toggle_with_label(
            text="Toggle On",
            active=True,
            color='blue'
        )
        toggles.add_widget(container2)
        
        section.add_widget(toggles)
        return section
    
    def create_sizes_section(self):
        """Section pour tester les tailles"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(250), spacing=dp(10))
        
        section.add_widget(Label(
            text='Sizes',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        sizes_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, height=dp(210))
        
        for size in ['xs', 'sm', 'md', 'lg', 'xl']:
            container, toggle = create_toggle_with_label(
                text=f"Size: {size}",
                size_variant=size,
                active=True,
                color='purple'
            )
            sizes_box.add_widget(container)
        
        section.add_widget(sizes_box)
        return section
    
    def create_icons_section(self):
        """Section pour tester avec icônes"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(180), spacing=dp(10))
        
        section.add_widget(Label(
            text='With Icons',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        icons_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, height=dp(140))
        
        # Check/X icons (default)
        container1, toggle1 = create_toggle_with_label(
            text="Check / X icons",
            show_icons=True,
            active=True,
            color='green'
        )
        toggle1.bind(on_release=lambda x: print(f"Toggle 1: {toggle1.active}"))
        icons_box.add_widget(container1)
        
        # Custom icons
        container2, toggle2 = create_toggle_with_label(
            text="Custom icons (sun/moon)",
            show_icons=True,
            active_icon='sun',
            inactive_icon='moon',
            active=False,
            color='orange'
        )
        icons_box.add_widget(container2)
        
        # Heart/X icons
        container3, toggle3 = create_toggle_with_label(
            text="Heart / X icons",
            show_icons=True,
            active_icon='heart',
            inactive_icon='x',
            active=True,
            color='red'
        )
        icons_box.add_widget(container3)
        
        section.add_widget(icons_box)
        return section
    
    def create_labels_section(self):
        """Section pour tester avec labels intégrés"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(180), spacing=dp(10))
        
        section.add_widget(Label(
            text='With Internal Labels',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        labels_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, height=dp(140))
        
        # ON/OFF
        container1, toggle1 = create_toggle_with_label(
            text="ON / OFF labels",
            active_label='ON',
            inactive_label='OFF',
            size_variant='lg',
            active=True,
            color='blue'
        )
        labels_box.add_widget(container1)
        
        # YES/NO
        container2, toggle2 = create_toggle_with_label(
            text="YES / NO labels",
            active_label='YES',
            inactive_label='NO',
            size_variant='lg',
            active=False,
            color='green'
        )
        labels_box.add_widget(container2)
        
        # I/O (binary)
        container3, toggle3 = create_toggle_with_label(
            text="I / O labels",
            active_label='I',
            inactive_label='O',
            size_variant='lg',
            active=True,
            color='cyan'
        )
        labels_box.add_widget(container3)
        
        section.add_widget(labels_box)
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
        
        # Normal
        container1, toggle1 = create_toggle_with_label(
            text="Normal toggle",
            active=True,
            color='blue'
        )
        states_box.add_widget(container1)
        
        # Disabled off
        container2, toggle2 = create_toggle_with_label(
            text="Disabled (off)",
            disabled=True,
            color='stone'
        )
        states_box.add_widget(container2)
        
        # Disabled on
        container3, toggle3 = create_toggle_with_label(
            text="Disabled (on)",
            active=True,
            disabled=True,
            color='stone'
        )
        states_box.add_widget(container3)
        
        # Loading
        container4, toggle4 = create_toggle_with_label(
            text="Loading state",
            loading=True,
            color='blue'
        )
        states_box.add_widget(container4)
        
        section.add_widget(states_box)
        return section
    
    def create_descriptions_section(self):
        """Section pour tester avec descriptions"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(200), spacing=dp(10))
        
        section.add_widget(Label(
            text='With Descriptions',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        desc_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, height=dp(160))
        
        # With description
        container1, toggle1 = create_toggle_with_label(
            text="Enable notifications",
            description="Receive push notifications on your device",
            active=True,
            color='blue'
        )
        desc_box.add_widget(container1)
        
        # With description and icons
        container2, toggle2 = create_toggle_with_label(
            text="Dark mode",
            description="Switch between light and dark theme",
            show_icons=True,
            active_icon='moon',
            inactive_icon='sun',
            active=False,
            color='purple'
        )
        desc_box.add_widget(container2)
        
        section.add_widget(desc_box)
        return section
    
    def create_validation_section(self):
        """Section pour tester la validation"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(180), spacing=dp(10))
        
        section.add_widget(Label(
            text='Validation (Required)',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        validation_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, height=dp(140))
        
        # Required toggle
        container, self.terms_toggle = create_toggle_with_label(
            text="I accept the terms and conditions",
            description="You must accept to continue",
            required=True,
            color='red'
        )
        validation_box.add_widget(container)
        
        # Validate button
        validate_btn = UButton(
            text='Validate',
            icon='check-circle',
            color='green',
            size_hint=(None, None),
            size=(dp(150), dp(40))
        )
        validate_btn.bind(on_release=self.validate_terms)
        validation_box.add_widget(validate_btn)
        
        # Event callback example
        container2, event_toggle = create_toggle_with_label(
            text="Toggle with event",
            description="Check console for events",
            color='violet'
        )
        event_toggle.bind(on_toggle_change=self.on_toggle_event)
        validation_box.add_widget(container2)
        
        section.add_widget(validation_box)
        return section
    
    def validate_terms(self, instance):
        """Validate terms toggle"""
        if self.terms_toggle.validate():
            print("✓ Validation passed")
        else:
            print(f"✗ Validation failed: {self.terms_toggle.error_message}")
    
    def on_toggle_event(self, instance, old_value, new_value):
        """Handle toggle change event"""
        print(f"✓ Toggle changed: {old_value} → {new_value}")


if __name__ == '__main__':
    TestToggleModernApp().run()
