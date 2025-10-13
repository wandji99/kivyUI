"""
Test de l'intégration des icônes Lucide dans les widgets KivyUI
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets import UButton, UTabs


class TestWidgetsWithIconsApp(App):
    def build(self):
        main_layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        
        # Header
        header = Label(
            text='🎨 Test Widgets avec Icônes Lucide',
            size_hint_y=None,
            height=dp(50),
            font_size='24sp',
            bold=True
        )
        main_layout.add_widget(header)
        
        # ScrollView pour le contenu
        scroll = ScrollView()
        content = BoxLayout(orientation='vertical', spacing=dp(30), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # Section 1: UButton avec icônes Lucide
        content.add_widget(self.create_button_section())
        
        # Section 2: UTabs avec icônes Lucide
        content.add_widget(self.create_tabs_section())
        
        # Section 3: Comparaison emoji vs Lucide
        content.add_widget(self.create_comparison_section())
        
        scroll.add_widget(content)
        main_layout.add_widget(scroll)
        
        return main_layout
    
    def create_button_section(self):
        """Section pour tester UButton avec icônes"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(250), spacing=dp(15))
        
        section.add_widget(Label(
            text='UButton avec icônes Lucide',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        # Boutons avec icônes Lucide
        buttons1 = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))
        
        buttons1.add_widget(UButton(
            text='Home',
            icon='home',
            color='blue',
            variant='solid'
        ))
        
        buttons1.add_widget(UButton(
            text='User',
            icon='user',
            color='green',
            variant='solid'
        ))
        
        buttons1.add_widget(UButton(
            text='Settings',
            icon='settings',
            color='purple',
            variant='solid'
        ))
        
        section.add_widget(buttons1)
        
        # Boutons outline
        buttons2 = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))
        
        buttons2.add_widget(UButton(
            text='Search',
            icon='search',
            color='blue',
            variant='outline'
        ))
        
        buttons2.add_widget(UButton(
            text='Download',
            icon='download',
            color='green',
            variant='outline'
        ))
        
        buttons2.add_widget(UButton(
            text='Upload',
            icon='upload',
            color='orange',
            variant='outline'
        ))
        
        section.add_widget(buttons2)
        
        # Boutons icon-only
        buttons3 = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))
        
        for icon_name in ['heart', 'star', 'bell', 'mail', 'trash']:
            buttons3.add_widget(UButton(
                text='',
                icon=icon_name,
                color='red' if icon_name == 'heart' else 'blue',
                variant='ghost',
                size_hint_x=None,
                width=dp(50)
            ))
        
        section.add_widget(buttons3)
        
        return section
    
    def create_tabs_section(self):
        """Section pour tester UTabs avec icônes"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(350), spacing=dp(15))
        
        section.add_widget(Label(
            text='UTabs avec icônes Lucide',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        # Tabs avec icônes Lucide
        tabs = UTabs(
            variant='line',
            color='blue',
            size_hint_y=None,
            height=dp(280)
        )
        
        tabs.add_tab(
            'home',
            'Home',
            Label(text='Home content', color=(1, 1, 1, 1)),
            icon='home'
        )
        
        tabs.add_tab(
            'user',
            'Profile',
            Label(text='Profile content', color=(1, 1, 1, 1)),
            icon='user'
        )
        
        tabs.add_tab(
            'settings',
            'Settings',
            Label(text='Settings content', color=(1, 1, 1, 1)),
            icon='settings'
        )
        
        tabs.add_tab(
            'bell',
            'Notifications',
            Label(text='Notifications content', color=(1, 1, 1, 1)),
            icon='bell',
            badge_text='5',
            badge_color='red'
        )
        
        section.add_widget(tabs)
        
        return section
    
    def create_comparison_section(self):
        """Section pour comparer emoji vs Lucide"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(200), spacing=dp(15))
        
        section.add_widget(Label(
            text='Comparaison: Emoji vs Lucide',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        # Avec emoji
        section.add_widget(Label(
            text='Avec emoji (ancien système):',
            size_hint_y=None,
            height=dp(20),
            font_size='14sp',
            color=(0.7, 0.7, 0.7, 1)
        ))
        
        emoji_buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))
        
        emoji_buttons.add_widget(UButton(
            text='Home',
            icon='🏠',
            color='blue'
        ))
        
        emoji_buttons.add_widget(UButton(
            text='User',
            icon='👤',
            color='green'
        ))
        
        section.add_widget(emoji_buttons)
        
        # Avec Lucide
        section.add_widget(Label(
            text='Avec Lucide (nouveau système):',
            size_hint_y=None,
            height=dp(20),
            font_size='14sp',
            color=(0.7, 0.7, 0.7, 1)
        ))
        
        lucide_buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))
        
        lucide_buttons.add_widget(UButton(
            text='Home',
            icon='home',
            color='blue'
        ))
        
        lucide_buttons.add_widget(UButton(
            text='User',
            icon='user',
            color='green'
        ))
        
        section.add_widget(lucide_buttons)
        
        return section


if __name__ == '__main__':
    TestWidgetsWithIconsApp().run()
