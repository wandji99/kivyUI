"""
Showcase rapide de UButton V2
Démontre les fonctionnalités principales
"""

import sys
from pathlib import Path

# Ajouter le dossier parent au PYTHONPATH
sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from kivy.clock import Clock

from kivyui.widgets import UButton


class UButtonShowcaseApp(App):
    def build(self):
        root = BoxLayout(
            orientation='vertical',
            padding=dp(30),
            spacing=dp(20)
        )
        
        # Title
        root.add_widget(Label(
            text='🎨 UButton V2 Showcase',
            size_hint_y=None,
            height=dp(50),
            font_size='28sp',
            bold=True
        ))
        
        # Variants
        root.add_widget(Label(
            text='Variants',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True
        ))
        
        variants_box = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))
        for variant in ['solid', 'outline', 'soft', 'ghost', 'link']:
            variants_box.add_widget(UButton(
                text=variant.capitalize(),
                variant=variant,
                color='blue',
                size_variant='md'
            ))
        root.add_widget(variants_box)
        
        # Sizes
        root.add_widget(Label(
            text='Sizes',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True
        ))
        
        sizes_box = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(10))
        for size in ['xs', 'sm', 'md', 'lg', 'xl']:
            sizes_box.add_widget(UButton(
                text=size.upper(),
                size_variant=size,
                color='green',
                icon='star'
            ))
        root.add_widget(sizes_box)
        
        # Icons
        root.add_widget(Label(
            text='Icons',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True
        ))
        
        icons_box = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))
        
        icons_box.add_widget(UButton(
            text='Leading',
            icon='arrow-left',
            color='purple',
            variant='outline'
        ))
        
        icons_box.add_widget(UButton(
            text='Trailing',
            trailing_icon='arrow-right',
            color='orange',
            variant='outline'
        ))
        
        icons_box.add_widget(UButton(
            text='Both',
            icon='chevron-left',
            trailing_icon='chevron-right',
            color='cyan',
            variant='soft'
        ))
        
        icons_box.add_widget(UButton(
            icon='heart',
            square=True,
            color='red'
        ))
        
        root.add_widget(icons_box)
        
        # Loading
        root.add_widget(Label(
            text='Loading State',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True
        ))
        
        self.loading_btn = UButton(
            text='Click to Load',
            color='blue',
            size_variant='lg',
            icon='download',
            size_hint_y=None,
            height=dp(50)
        )
        self.loading_btn.bind(on_release=self.start_loading)
        root.add_widget(self.loading_btn)
        
        # Block button
        root.add_widget(Label(
            text='Block Button',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True
        ))
        
        root.add_widget(UButton(
            text='Full Width Button',
            block=True,
            color='green',
            size_variant='lg',
            icon='maximize',
            size_hint_y=None,
            height=dp(50)
        ))
        
        return root
    
    def start_loading(self, instance):
        """Simulate loading"""
        instance.loading = True
        instance.loading_text = 'Downloading...'
        Clock.schedule_once(lambda dt: self.stop_loading(instance), 3)
    
    def stop_loading(self, instance):
        """Stop loading"""
        instance.loading = False
        instance.text = 'Download Complete!'
        instance.icon = 'check-circle'
        Clock.schedule_once(lambda dt: self.reset_button(instance), 2)
    
    def reset_button(self, instance):
        """Reset button"""
        instance.text = 'Click to Load'
        instance.icon = 'download'


if __name__ == '__main__':
    UButtonShowcaseApp().run()
