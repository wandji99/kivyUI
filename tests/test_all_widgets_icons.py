"""
Test complet de l'intégration des icônes Lucide dans tous les widgets KivyUI
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets import (
    UButton, UTabs, UAlert, UModal,
    create_success_alert, create_error_alert, create_warning_alert, create_info_alert
)


class TestAllWidgetsIconsApp(App):
    def build(self):
        main_layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        
        # Header
        header = Label(
            text='✨ Test Complet - Icônes Lucide dans KivyUI',
            size_hint_y=None,
            height=dp(50),
            font_size='24sp',
            bold=True
        )
        main_layout.add_widget(header)
        
        # ScrollView
        scroll = ScrollView()
        content = BoxLayout(orientation='vertical', spacing=dp(30), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # Section 1: UButton
        content.add_widget(self.create_button_section())
        
        # Section 2: UTabs
        content.add_widget(self.create_tabs_section())
        
        # Section 3: UAlert
        content.add_widget(self.create_alert_section())
        
        # Section 4: UModal
        content.add_widget(self.create_modal_section())
        
        scroll.add_widget(content)
        main_layout.add_widget(scroll)
        
        return main_layout
    
    def create_button_section(self):
        """Section UButton"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(200), spacing=dp(15))
        
        section.add_widget(Label(
            text='1. UButton avec icônes Lucide',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        # Boutons avec icônes
        buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))
        
        buttons.add_widget(UButton(text='Save', icon='save', color='green'))
        buttons.add_widget(UButton(text='Edit', icon='pen', color='blue'))
        buttons.add_widget(UButton(text='Delete', icon='trash', color='red'))
        buttons.add_widget(UButton(text='Download', icon='download', color='purple'))
        
        section.add_widget(buttons)
        
        # Icon-only buttons
        icon_buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))
        
        for icon in ['home', 'user', 'settings', 'search', 'bell', 'mail']:
            icon_buttons.add_widget(UButton(
                icon=icon,
                color='blue',
                variant='ghost',
                size_hint_x=None,
                width=dp(50)
            ))
        
        section.add_widget(icon_buttons)
        
        return section
    
    def create_tabs_section(self):
        """Section UTabs"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(300), spacing=dp(15))
        
        section.add_widget(Label(
            text='2. UTabs avec icônes Lucide',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        tabs = UTabs(variant='pill', color='green', size_hint_y=None, height=dp(250))
        
        tabs.add_tab('home', 'Home', Label(text='Home', color=(1, 1, 1, 1)), icon='home')
        tabs.add_tab('user', 'Profile', Label(text='Profile', color=(1, 1, 1, 1)), icon='user')
        tabs.add_tab('settings', 'Settings', Label(text='Settings', color=(1, 1, 1, 1)), icon='settings')
        tabs.add_tab('bell', 'Alerts', Label(text='Alerts', color=(1, 1, 1, 1)), icon='bell', badge_text='3')
        
        section.add_widget(tabs)
        
        return section
    
    def create_alert_section(self):
        """Section UAlert"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(350), spacing=dp(15))
        
        section.add_widget(Label(
            text='3. UAlert avec icônes Lucide',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        # Success alert
        alert_success = create_success_alert(
            title='Succès !',
            description='Votre opération a été effectuée avec succès.',
            closable=True
        )
        section.add_widget(alert_success)
        
        # Info alert
        alert_info = create_info_alert(
            title='Information',
            description='Voici une information importante.',
            closable=True
        )
        section.add_widget(alert_info)
        
        # Warning alert
        alert_warning = create_warning_alert(
            title='Attention',
            description='Cette action nécessite votre attention.',
            closable=True
        )
        section.add_widget(alert_warning)
        
        # Error alert
        alert_error = create_error_alert(
            title='Erreur',
            description='Une erreur s\'est produite.',
            closable=True
        )
        section.add_widget(alert_error)
        
        return section
    
    def create_modal_section(self):
        """Section UModal"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150), spacing=dp(15))
        
        section.add_widget(Label(
            text='4. UModal avec icône de fermeture Lucide',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        section.add_widget(Label(
            text='Le bouton de fermeture (×) utilise maintenant l\'icône Lucide "x"',
            size_hint_y=None,
            height=dp(30),
            font_size='12sp',
            color=(0.7, 0.7, 0.7, 1)
        ))
        
        # Bouton pour ouvrir le modal
        open_btn = UButton(
            text='Ouvrir Modal',
            icon='maximize',
            color='purple',
            size_hint=(None, None),
            size=(dp(150), dp(50))
        )
        open_btn.bind(on_release=self.open_modal)
        
        section.add_widget(open_btn)
        
        return section
    
    def open_modal(self, instance):
        """Ouvre un modal de test"""
        modal = UModal(
            title='Modal avec icône Lucide',
            modal_width=400,
            modal_height=250,
            closable=True
        )
        
        content = BoxLayout(orientation='vertical', spacing=dp(15), padding=dp(10))
        
        content.add_widget(Label(
            text='Le bouton de fermeture en haut à droite\nutilise l\'icône Lucide "x"',
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(50)
        ))
        
        content.add_widget(Label(
            text='Cliquez sur le X pour fermer',
            color=(0.7, 0.7, 0.7, 1),
            size_hint_y=None,
            height=dp(30)
        ))
        
        modal.add_content(content)
        
        close_btn = UButton(
            text='Fermer',
            icon='x',
            color='stone',
            size_hint_x=None,
            width=dp(100)
        )
        close_btn.bind(on_release=lambda x: modal.dismiss())
        modal.add_footer_button(close_btn)
        
        modal.open()


if __name__ == '__main__':
    TestAllWidgetsIconsApp().run()
