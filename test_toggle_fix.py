#!/usr/bin/env python
"""Test rapide du UToggle corrigé"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivyui.widgets import UToggle

class TestToggleApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=50, spacing=30)
        
        # Titre
        layout.add_widget(Label(
            text='Test UToggle - Cliquez sur les toggles',
            size_hint_y=None,
            height=50,
            font_size='20sp',
            color=(1, 1, 1, 1)
        ))
        
        # Toggles de différentes tailles
        for size in ['small', 'medium', 'large']:
            box = BoxLayout(size_hint_y=None, height=60, spacing=20)
            
            # Label
            box.add_widget(Label(
                text=f'{size.capitalize()}:',
                size_hint_x=0.3,
                color=(1, 1, 1, 1)
            ))
            
            # Toggle OFF
            toggle_off = UToggle(
                size_variant=size,
                color='blue',
                active=False
            )
            toggle_off.bind(active=lambda instance, value, s=size: 
                print(f'{s} OFF->ON: {value}'))
            box.add_widget(toggle_off)
            
            # Toggle ON
            toggle_on = UToggle(
                size_variant=size,
                color='green',
                active=True
            )
            toggle_on.bind(active=lambda instance, value, s=size: 
                print(f'{s} ON->OFF: {value}'))
            box.add_widget(toggle_on)
            
            layout.add_widget(box)
        
        # Instructions
        layout.add_widget(Label(
            text='Les toggles devraient s\'animer en douceur\\net changer de couleur au survol',
            size_hint_y=None,
            height=60,
            color=(0.7, 0.7, 0.7, 1)
        ))
        
        return layout

if __name__ == '__main__':
    TestToggleApp().run()
