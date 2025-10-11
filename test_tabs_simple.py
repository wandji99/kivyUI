"""
Test simple pour vérifier que UTabs fonctionne correctement
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp


class TestTabsSimpleApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        
        # Header
        layout.add_widget(Label(
            text='Test Simple UTabs',
            size_hint_y=None,
            height=dp(40),
            font_size='20sp',
            bold=True
        ))
        
        # Test 1: Import
        try:
            from kivyui.widgets import UTabs
            print('✓ Import UTabs OK')
        except Exception as e:
            print(f'✗ Import UTabs failed: {e}')
            return Label(text=f'Import failed: {e}')
        
        # Test 2: Create tabs with variant line
        try:
            tabs = UTabs(
                variant='line',
                color='blue',
                size_hint_y=None,
                height=dp(300)
            )
            print('✓ Create UTabs OK')
        except Exception as e:
            print(f'✗ Create UTabs failed: {e}')
            return Label(text=f'Create failed: {e}')
        
        # Test 3: Add tabs
        try:
            tabs.add_tab('tab1', 'Propriétés', Label(text='Content 1', color=(1, 1, 1, 1)))
            tabs.add_tab('tab2', 'Parametres', Label(text='Content 2', color=(1, 1, 1, 1)))
            tabs.add_tab('tab3', 'Maitrises', Label(text='Content 3', color=(1, 1, 1, 1)))
            print('✓ Add tabs OK')
        except Exception as e:
            print(f'✗ Add tabs failed: {e}')
            return Label(text=f'Add tabs failed: {e}')
        
        # Test 4: Bind events
        try:
            tabs.bind(on_tab_change=self.on_tab_change)
            print('✓ Bind events OK')
        except Exception as e:
            print(f'✗ Bind events failed: {e}')
        
        layout.add_widget(tabs)
        
        # Info
        layout.add_widget(Label(
            text='Si vous voyez les tabs ci-dessus, le test est réussi !',
            size_hint_y=None,
            height=dp(30),
            color=(0.7, 0.7, 0.7, 1)
        ))
        
        print('\n=== Test Summary ===')
        print('All basic tests passed!')
        print('Try clicking on the tabs to test interactivity.')
        
        return layout
    
    def on_tab_change(self, instance, old_tab, new_tab):
        print(f'Tab changed: {old_tab} → {new_tab}')


if __name__ == '__main__':
    TestTabsSimpleApp().run()
