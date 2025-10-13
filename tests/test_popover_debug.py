"""
Test simple pour déboguer UPopover
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from kivyui.widgets import UButton, UPopover


class TestPopoverDebugApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=dp(50), spacing=dp(30))
        
        # Header
        layout.add_widget(Label(
            text='Test Debug UPopover',
            size_hint_y=None,
            height=dp(40),
            font_size='20sp',
            bold=True
        ))
        
        # Test buttons
        buttons_layout = BoxLayout(spacing=dp(20), size_hint_y=None, height=dp(60))
        
        for mode in ['top', 'bottom', 'left', 'right']:
            btn = UButton(
                text=mode.capitalize(),
                color='blue',
                variant='solid',
                size_hint_x=None,
                width=dp(120)
            )
            
            popover = UPopover(
                trigger=btn,
                mode=mode,
                arrow=True,
                color='blue',
                variant='elevated',
                card_size=(dp(200), dp(100))
            )
            
            content = BoxLayout(orientation='vertical', spacing=dp(8))
            content.add_widget(Label(
                text=f'Popover {mode}',
                color=(1, 1, 1, 1),
                size_hint_y=None,
                height=dp(30)
            ))
            
            close_btn = UButton(
                text='Fermer',
                color='stone',
                size_hint_y=None,
                height=dp(35)
            )
            close_btn.bind(on_release=popover.dismiss)
            content.add_widget(close_btn)
            
            popover.body.add_widget(content)
            
            # Debug: print when opening
            def make_open_handler(p, m):
                def handler(instance):
                    print(f'\n=== Opening popover mode: {m} ===')
                    print(f'Trigger pos: {instance.pos}')
                    print(f'Trigger size: {instance.size}')
                    print(f'Window size: {App.get_running_app().root_window.size}')
                    p.open()
                return handler
            
            btn.bind(on_release=make_open_handler(popover, mode))
            
            buttons_layout.add_widget(btn)
        
        layout.add_widget(buttons_layout)
        
        # Info
        layout.add_widget(Label(
            text='Cliquez sur un bouton pour ouvrir le popover.\nVérifiez la console pour les infos de debug.',
            color=(0.7, 0.7, 0.7, 1),
            size_hint_y=None,
            height=dp(60)
        ))
        
        return layout


if __name__ == '__main__':
    TestPopoverDebugApp().run()
