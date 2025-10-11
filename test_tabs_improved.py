"""
Test amélioré pour UTabs avec toutes les nouvelles fonctionnalités
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp
from kivyui.widgets import UTabs, UButton, UTextInput


class TestTabsImprovedApp(App):
    def build(self):
        main_layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        
        # Header
        header = Label(
            text='🎨 UTabs - Test des améliorations',
            size_hint_y=None,
            height=dp(50),
            font_size='24sp',
            bold=True
        )
        main_layout.add_widget(header)
        
        # ScrollView pour tout le contenu
        scroll = ScrollView()
        content = BoxLayout(orientation='vertical', spacing=dp(30), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # Section 1: Variant Line (défaut)
        content.add_widget(self.create_line_variant_section())
        
        # Section 2: Variant Pill
        content.add_widget(self.create_pill_variant_section())
        
        # Section 3: Variant Card
        content.add_widget(self.create_card_variant_section())
        
        # Section 4: Avec icônes et badges
        content.add_widget(self.create_icons_badges_section())
        
        # Section 5: Tabs scrollables
        content.add_widget(self.create_scrollable_section())
        
        # Section 6: Tabs dynamiques (ajout/suppression)
        content.add_widget(self.create_dynamic_section())
        
        scroll.add_widget(content)
        main_layout.add_widget(scroll)
        
        return main_layout
    
    def create_line_variant_section(self):
        """Section pour le variant line"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(350), spacing=dp(10))
        
        title = Label(
            text='Variant: Line (défaut)',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        )
        section.add_widget(title)
        
        desc = Label(
            text='Ligne colorée sous le tab actif',
            size_hint_y=None,
            height=dp(20),
            font_size='12sp',
            color=(0.7, 0.7, 0.7, 1)
        )
        section.add_widget(desc)
        
        tabs = UTabs(
            variant='line',
            color='blue',
            size_hint_y=None,
            height=dp(280)
        )
        
        # Add tabs
        tabs.add_tab('home', 'Accueil', self.create_sample_content('Contenu de l\'accueil'))
        tabs.add_tab('profile', 'Profil', self.create_sample_content('Contenu du profil'))
        tabs.add_tab('settings', 'Paramètres', self.create_sample_content('Contenu des paramètres'))
        tabs.add_tab('about', 'À propos', self.create_sample_content('Contenu à propos'))
        
        # Bind event
        tabs.bind(on_tab_change=lambda instance, old, new: print(f'Tab changed: {old} → {new}'))
        
        section.add_widget(tabs)
        return section
    
    def create_pill_variant_section(self):
        """Section pour le variant pill"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(350), spacing=dp(10))
        
        title = Label(
            text='Variant: Pill',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        )
        section.add_widget(title)
        
        desc = Label(
            text='Fond arrondi pour le tab actif',
            size_hint_y=None,
            height=dp(20),
            font_size='12sp',
            color=(0.7, 0.7, 0.7, 1)
        )
        section.add_widget(desc)
        
        tabs = UTabs(
            variant='pill',
            color='green',
            size_hint_y=None,
            height=dp(280)
        )
        
        tabs.add_tab('dashboard', 'Dashboard', self.create_sample_content('Dashboard content'))
        tabs.add_tab('analytics', 'Analytics', self.create_sample_content('Analytics content'))
        tabs.add_tab('reports', 'Reports', self.create_sample_content('Reports content'))
        
        section.add_widget(tabs)
        return section
    
    def create_card_variant_section(self):
        """Section pour le variant card"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(350), spacing=dp(10))
        
        title = Label(
            text='Variant: Card',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        )
        section.add_widget(title)
        
        desc = Label(
            text='Tabs comme des cartes avec bordure',
            size_hint_y=None,
            height=dp(20),
            font_size='12sp',
            color=(0.7, 0.7, 0.7, 1)
        )
        section.add_widget(desc)
        
        tabs = UTabs(
            variant='card',
            color='purple',
            size_hint_y=None,
            height=dp(280)
        )
        
        tabs.add_tab('overview', 'Vue d\'ensemble', self.create_sample_content('Overview'))
        tabs.add_tab('details', 'Détails', self.create_sample_content('Details'))
        tabs.add_tab('history', 'Historique', self.create_sample_content('History'))
        
        section.add_widget(tabs)
        return section
    
    def create_icons_badges_section(self):
        """Section avec icônes et badges"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(350), spacing=dp(10))
        
        title = Label(
            text='Icônes et Badges',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        )
        section.add_widget(title)
        
        desc = Label(
            text='Tabs avec emojis et badges de notification',
            size_hint_y=None,
            height=dp(20),
            font_size='12sp',
            color=(0.7, 0.7, 0.7, 1)
        )
        section.add_widget(desc)
        
        tabs = UTabs(
            variant='pill',
            color='orange',
            size_hint_y=None,
            height=dp(280)
        )
        
        tabs.add_tab(
            'inbox',
            'Inbox',
            self.create_sample_content('Vous avez 12 nouveaux messages'),
            icon='📧',
            badge_text='12',
            badge_color='red'
        )
        tabs.add_tab(
            'notifications',
            'Notifications',
            self.create_sample_content('3 nouvelles notifications'),
            icon='🔔',
            badge_text='3',
            badge_color='blue'
        )
        tabs.add_tab(
            'tasks',
            'Tâches',
            self.create_sample_content('Vos tâches en cours'),
            icon='✓',
            badge_text='',
            badge_color='green'
        )
        tabs.add_tab(
            'calendar',
            'Calendrier',
            self.create_sample_content('Votre calendrier'),
            icon='📅'
        )
        
        section.add_widget(tabs)
        return section
    
    def create_scrollable_section(self):
        """Section avec tabs scrollables"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(350), spacing=dp(10))
        
        title = Label(
            text='Tabs Scrollables',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        )
        section.add_widget(title)
        
        desc = Label(
            text='Beaucoup de tabs avec scroll horizontal',
            size_hint_y=None,
            height=dp(20),
            font_size='12sp',
            color=(0.7, 0.7, 0.7, 1)
        )
        section.add_widget(desc)
        
        tabs = UTabs(
            variant='line',
            color='cyan',
            scrollable=True,
            size_hint_y=None,
            height=dp(280)
        )
        
        # Add many tabs
        for i in range(1, 16):
            tabs.add_tab(
                f'tab{i}',
                f'Tab {i}',
                self.create_sample_content(f'Contenu du tab {i}')
            )
        
        section.add_widget(tabs)
        return section
    
    def create_dynamic_section(self):
        """Section avec ajout/suppression dynamique"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(450), spacing=dp(10))
        
        title = Label(
            text='Tabs Dynamiques',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True,
            color=(1, 1, 1, 1)
        )
        section.add_widget(title)
        
        desc = Label(
            text='Ajoutez et supprimez des tabs dynamiquement',
            size_hint_y=None,
            height=dp(20),
            font_size='12sp',
            color=(0.7, 0.7, 0.7, 1)
        )
        section.add_widget(desc)
        
        # Controls
        controls = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))
        
        add_btn = UButton(
            text='Ajouter un tab',
            color='green',
            variant='solid',
            size_hint_x=None,
            width=dp(150)
        )
        
        remove_btn = UButton(
            text='Supprimer le tab actif',
            color='red',
            variant='outline',
            size_hint_x=None,
            width=dp(180)
        )
        
        controls.add_widget(add_btn)
        controls.add_widget(remove_btn)
        controls.add_widget(BoxLayout())  # Spacer
        
        section.add_widget(controls)
        
        # Tabs
        tabs = UTabs(
            variant='pill',
            color='violet',
            size_hint_y=None,
            height=dp(330)
        )
        
        # Initial tabs
        tabs.add_tab('tab1', 'Tab 1', self.create_sample_content('Premier tab'), closable=False)
        tabs.add_tab('tab2', 'Tab 2', self.create_sample_content('Deuxième tab'), closable=False)
        
        # Counter for new tabs
        self.tab_counter = 3
        
        # Bind buttons
        add_btn.bind(on_release=lambda x: self.add_dynamic_tab(tabs))
        remove_btn.bind(on_release=lambda x: self.remove_active_tab(tabs))
        
        # Bind events
        tabs.bind(on_tab_add=lambda instance, tab_id: print(f'Tab added: {tab_id}'))
        tabs.bind(on_tab_close=lambda instance, tab_id: print(f'Tab closed: {tab_id}'))
        
        section.add_widget(tabs)
        return section
    
    def add_dynamic_tab(self, tabs):
        """Add a new tab dynamically"""
        tab_id = f'tab{self.tab_counter}'
        tabs.add_tab(
            tab_id,
            f'Tab {self.tab_counter}',
            self.create_sample_content(f'Contenu du tab {self.tab_counter}'),
            closable=False
        )
        self.tab_counter += 1
        print(f'Added tab: {tab_id}')
    
    def remove_active_tab(self, tabs):
        """Remove the active tab"""
        if tabs.active_tab and len(tabs.tabs) > 1:
            tab_id = tabs.active_tab
            tabs.remove_tab(tab_id)
            print(f'Removed tab: {tab_id}')
        else:
            print('Cannot remove: need at least one tab')
    
    def create_sample_content(self, text):
        """Create sample content for a tab"""
        content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(15))
        
        content.add_widget(Label(
            text=text,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True
        ))
        
        content.add_widget(Label(
            text='Ceci est un exemple de contenu pour ce tab.\n'
                 'Vous pouvez y mettre n\'importe quel widget Kivy.',
            color=(0.8, 0.8, 0.8, 1),
            size_hint_y=None,
            height=dp(50)
        ))
        
        # Add some interactive content
        content.add_widget(UTextInput(
            hint_text='Tapez quelque chose...',
            color='blue',
            size_hint_y=None,
            height=dp(45)
        ))
        
        content.add_widget(UButton(
            text='Action',
            color='blue',
            size_hint=(None, None),
            size=(dp(120), dp(40))
        ))
        
        content.add_widget(BoxLayout())  # Spacer
        
        return content


if __name__ == '__main__':
    TestTabsImprovedApp().run()
