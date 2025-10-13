#!/usr/bin/env python
"""Test de la position initiale du thumb du UToggle"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivyui.widgets import UToggle

class TestTogglePositionApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=50, spacing=30)
        
        # Titre
        layout.add_widget(Label(
            text='Test Position Initiale du UToggle',
            size_hint_y=None,
            height=50,
            font_size='24sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        layout.add_widget(Label(
            text='Le thumb doit être correctement positionné dès le départ',
            size_hint_y=None,
            height=30,
            font_size='14sp',
            color=(0.8, 0.8, 0.8, 1)
        ))
        
        # Test avec toggles OFF (thumb à gauche)
        layout.add_widget(Label(
            text='Toggles OFF (thumb à gauche) :',
            size_hint_y=None,
            height=40,
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        off_box = BoxLayout(size_hint_y=None, height=60, spacing=20)
        for size, color in [('small', 'blue'), ('medium', 'green'), ('large', 'purple')]:
            toggle = UToggle(
                size_variant=size,
                color=color,
                active=False  # OFF
            )
            toggle.bind(active=lambda instance, value, s=size: 
                print(f'{s}: {value}'))
            off_box.add_widget(toggle)
        layout.add_widget(off_box)
        
        # Test avec toggles ON (thumb à droite)
        layout.add_widget(Label(
            text='Toggles ON (thumb à droite) :',
            size_hint_y=None,
            height=40,
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        on_box = BoxLayout(size_hint_y=None, height=60, spacing=20)
        for size, color in [('small', 'red'), ('medium', 'orange'), ('large', 'cyan')]:
            toggle = UToggle(
                size_variant=size,
                color=color,
                active=True  # ON
            )
            toggle.bind(active=lambda instance, value, s=size: 
                print(f'{s}: {value}'))
            on_box.add_widget(toggle)
        layout.add_widget(on_box)
        
        # Instructions
        layout.add_widget(Label(
            text='✅ Si le thumb est bien positionné dès le départ, le bug est corrigé !\\n'
                 '❌ Si le thumb est hors du container, le bug persiste.',
            size_hint_y=None,
            height=80,
            font_size='14sp',
            color=(0.7, 0.7, 0.7, 1)
        ))
        
        return layout

if __name__ == '__main__':
    TestTogglePositionApp().run()
