"""
Test simple du système d'icônes KivyUI
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.metrics import dp


class TestIconsApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        
        # Header
        layout.add_widget(Label(
            text='🎨 Test Système d\'Icônes KivyUI',
            size_hint_y=None,
            height=dp(50),
            font_size='24sp',
            bold=True
        ))
        
        # Test 1: Import
        try:
            from kivyui.icons import Icon, icon, IconFont
            print('✓ Import icons OK')
            
            # Info
            count = IconFont.count()
            layout.add_widget(Label(
                text=f'Icônes disponibles: {count}',
                size_hint_y=None,
                height=dp(30),
                color=(0.7, 0.7, 0.7, 1)
            ))
            
        except Exception as e:
            print(f'✗ Import failed: {e}')
            layout.add_widget(Label(text=f'Import failed: {e}'))
            return layout
        
        # Test 2: Créer des icônes
        try:
            grid = GridLayout(cols=5, spacing=dp(20), size_hint_y=None)
            grid.bind(minimum_height=grid.setter('height'))
            
            icon_names = ['home', 'user', 'settings', 'search', 'bell',
                         'mail', 'heart', 'star', 'check', 'x']
            
            for name in icon_names:
                container = BoxLayout(orientation='vertical', spacing=dp(5), size_hint_y=None, height=dp(60))
                
                # Icône
                icon_widget = Icon(name, size=32, color=(1, 1, 1, 1))
                container.add_widget(icon_widget)
                
                # Nom
                container.add_widget(Label(
                    text=name,
                    size_hint_y=None,
                    height=dp(20),
                    font_size='10sp',
                    color=(0.7, 0.7, 0.7, 1)
                ))
                
                grid.add_widget(container)
            
            layout.add_widget(grid)
            print('✓ Created icons OK')
            
        except Exception as e:
            print(f'✗ Create icons failed: {e}')
            import traceback
            traceback.print_exc()
            layout.add_widget(Label(text=f'Create failed: {e}'))
        
        # Info
        layout.add_widget(Label(
            text='Note: Pour voir les vraies icônes, téléchargez lucide.ttf\n'
                 'Voir kivyui/data/fonts/README.md',
            size_hint_y=None,
            height=dp(50),
            color=(0.7, 0.7, 0.7, 1)
        ))
        
        return layout


if __name__ == '__main__':
    TestIconsApp().run()
