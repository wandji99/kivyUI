#!/usr/bin/env python
"""Test des améliorations du UTextInput"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivyui.widgets import UTextInput, UButton, create_input_with_label

class TestTextInputApp(App):
    def build(self):
        scroll = ScrollView()
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20, size_hint_y=None)
        layout.bind(minimum_height=layout.setter('height'))
        
        # Titre
        layout.add_widget(Label(
            text='Test UTextInput Amélioré',
            size_hint_y=None,
            height=50,
            font_size='24sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        # Section 1: Variants
        layout.add_widget(Label(
            text='1. Variants',
            size_hint_y=None,
            height=30,
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        input1 = UTextInput(
            hint_text='Variant outline (défaut)',
            variant='outline',
            color='blue'
        )
        layout.add_widget(input1)
        
        input2 = UTextInput(
            hint_text='Variant none (sans bordure)',
            variant='none',
            color='green'
        )
        layout.add_widget(input2)
        
        # Section 2: Tailles
        layout.add_widget(Label(
            text='2. Tailles',
            size_hint_y=None,
            height=30,
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        for size in ['xs', 'sm', 'md', 'lg', 'xl']:
            input_size = UTextInput(
                hint_text=f'Taille {size}',
                size_variant=size,
                color='purple'
            )
            layout.add_widget(input_size)
        
        # Section 3: Icônes
        layout.add_widget(Label(
            text='3. Icônes',
            size_hint_y=None,
            height=30,
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        input_leading = UTextInput(
            hint_text='Avec icône à gauche',
            leading_icon='material-symbols--search-rounded.png',
            color='cyan'
        )
        layout.add_widget(input_leading)
        
        input_trailing = UTextInput(
            hint_text='Avec icône à droite',
            trailing_icon='material-symbols--check-circle-rounded.png',
            color='green'
        )
        layout.add_widget(input_trailing)
        
        input_both = UTextInput(
            hint_text='Avec icônes des deux côtés',
            leading_icon='material-symbols--person-rounded.png',
            trailing_icon='material-symbols--visibility-rounded.png',
            color='blue'
        )
        layout.add_widget(input_both)
        
        # Section 4: Clearable
        layout.add_widget(Label(
            text='4. Bouton effacer',
            size_hint_y=None,
            height=30,
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        self.input_clearable = UTextInput(
            hint_text='Tapez du texte pour voir le bouton X',
            clearable=True,
            color='orange',
            text='Texte à effacer'
        )
        layout.add_widget(self.input_clearable)
        
        # Section 5: États
        layout.add_widget(Label(
            text='5. États',
            size_hint_y=None,
            height=30,
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        input_error = UTextInput(
            hint_text='État erreur',
            error=True,
            text='email invalide',
            color='red'
        )
        layout.add_widget(input_error)
        
        input_disabled = UTextInput(
            hint_text='État désactivé',
            disabled=True,
            text='Champ désactivé',
            color='stone'
        )
        layout.add_widget(input_disabled)
        
        # Section 6: Types spéciaux
        layout.add_widget(Label(
            text='6. Types spéciaux',
            size_hint_y=None,
            height=30,
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        input_password = UTextInput(
            hint_text='Mot de passe',
            password=True,
            leading_icon='material-symbols--lock-rounded.png',
            color='red'
        )
        layout.add_widget(input_password)
        
        input_multiline = UTextInput(
            hint_text='Texte multiligne...',
            multiline=True,
            color='blue',
            input_height=100
        )
        layout.add_widget(input_multiline)
        
        # Section 7: Avec label et messages
        layout.add_widget(Label(
            text='7. Avec label et messages',
            size_hint_y=None,
            height=30,
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        container1, input_with_label = create_input_with_label(
            label_text='Nom complet',
            hint_message='Entrez votre nom et prénom',
            hint_text='John Doe',
            color='blue'
        )
        layout.add_widget(container1)
        
        container2, input_with_error = create_input_with_label(
            label_text='Email',
            error_message='Format d\'email invalide',
            hint_text='exemple@email.com',
            color='red',
            error=True,
            text='email@invalide'
        )
        layout.add_widget(container2)
        
        # Boutons de test
        layout.add_widget(Label(
            text='8. Actions',
            size_hint_y=None,
            height=30,
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        controls = BoxLayout(size_hint_y=None, height=50, spacing=10)
        
        btn_clear = UButton(
            text='Effacer clearable',
            color='red',
            size_hint_x=None,
            width=180
        )
        btn_clear.bind(on_release=lambda x: self.input_clearable.clear())
        controls.add_widget(btn_clear)
        
        btn_toggle_error = UButton(
            text='Toggle erreur',
            color='orange',
            size_hint_x=None,
            width=150
        )
        btn_toggle_error.bind(on_release=lambda x: setattr(input_error, 'error', not input_error.error))
        controls.add_widget(btn_toggle_error)
        
        layout.add_widget(controls)
        
        # Info
        layout.add_widget(Label(
            text='Testez : hover, focus, saisie de texte, états',
            size_hint_y=None,
            height=40,
            color=(0.7, 0.7, 0.7, 1)
        ))
        
        scroll.add_widget(layout)
        return scroll

if __name__ == '__main__':
    TestTextInputApp().run()
