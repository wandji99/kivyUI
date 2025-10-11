"""
Test amélioré pour UPopover avec toutes les nouvelles fonctionnalités
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from kivyui.widgets import UButton, UPopover, UTextInput, UCheckbox


class TestPopoverImprovedApp(App):
    def build(self):
        main_layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        
        # Header
        header = Label(
            text='🎯 UPopover - Test des améliorations',
            size_hint_y=None,
            height=dp(50),
            font_size='24sp',
            bold=True
        )
        main_layout.add_widget(header)
        
        # Section 1: Modes de placement
        main_layout.add_widget(self.create_placement_section())
        
        # Section 2: Modes avancés (start/end)
        main_layout.add_widget(self.create_advanced_modes_section())
        
        # Section 3: Styles et couleurs
        main_layout.add_widget(self.create_styles_section())
        
        # Section 4: Avec et sans flèche
        main_layout.add_widget(self.create_arrow_section())
        
        # Section 5: Contenu interactif
        main_layout.add_widget(self.create_interactive_section())
        
        return main_layout
    
    def create_placement_section(self):
        """Section pour tester les 4 placements de base"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150), spacing=dp(10))
        
        title = Label(
            text='Placements de base (avec fallback automatique)',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True
        )
        section.add_widget(title)
        
        grid = GridLayout(cols=4, spacing=dp(15), size_hint_y=None, height=dp(100))
        
        for mode in ['top', 'bottom', 'left', 'right']:
            btn = UButton(
                text=f'{mode.capitalize()}',
                color='blue',
                variant='solid',
                size_hint=(None, None),
                size=(dp(120), dp(50))
            )
            
            popover = UPopover(
                trigger=btn,
                mode=mode,
                arrow=True,
                color='blue',
                variant='elevated',
                card_size=(dp(200), dp(120))
            )
            
            content = BoxLayout(orientation='vertical', spacing=dp(8))
            content.add_widget(Label(
                text=f'Popover en mode {mode}',
                color=(1, 1, 1, 1),
                size_hint_y=None,
                height=dp(30)
            ))
            content.add_widget(Label(
                text='Avec fallback automatique\nsi pas assez de place',
                color=(0.8, 0.8, 0.8, 1),
                font_size='12sp',
                size_hint_y=None,
                height=dp(40)
            ))
            
            close_btn = UButton(
                text='Fermer',
                color='stone',
                variant='ghost',
                size_hint_y=None,
                height=dp(35)
            )
            close_btn.bind(on_release=popover.dismiss)
            content.add_widget(close_btn)
            
            popover.body.add_widget(content)
            btn.bind(on_release=popover.open)
            
            grid.add_widget(btn)
        
        section.add_widget(grid)
        return section
    
    def create_advanced_modes_section(self):
        """Section pour les modes avancés (start/end)"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150), spacing=dp(10))
        
        title = Label(
            text='Modes avancés (alignement start/end)',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True
        )
        section.add_widget(title)
        
        grid = GridLayout(cols=4, spacing=dp(15), size_hint_y=None, height=dp(100))
        
        for mode in ['top-start', 'top-end', 'bottom-start', 'bottom-end']:
            btn = UButton(
                text=mode,
                color='green',
                variant='outline',
                size_hint=(None, None),
                size=(dp(120), dp(50))
            )
            
            popover = UPopover(
                trigger=btn,
                mode=mode,
                arrow=True,
                color='green',
                variant='elevated',
                card_size=(dp(180), dp(100))
            )
            
            content = BoxLayout(orientation='vertical', spacing=dp(8))
            content.add_widget(Label(
                text=f'Mode: {mode}',
                color=(1, 1, 1, 1),
                size_hint_y=None,
                height=dp(30)
            ))
            
            close_btn = UButton(
                text='OK',
                color='green',
                size_hint_y=None,
                height=dp(35)
            )
            close_btn.bind(on_release=popover.dismiss)
            content.add_widget(close_btn)
            
            popover.body.add_widget(content)
            btn.bind(on_release=popover.open)
            
            grid.add_widget(btn)
        
        section.add_widget(grid)
        return section
    
    def create_styles_section(self):
        """Section pour tester différents styles"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150), spacing=dp(10))
        
        title = Label(
            text='Styles et couleurs',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True
        )
        section.add_widget(title)
        
        grid = GridLayout(cols=4, spacing=dp(15), size_hint_y=None, height=dp(100))
        
        styles = [
            ('purple', 'elevated'),
            ('orange', 'filled'),
            ('red', 'outlined'),
            ('cyan', 'elevated')
        ]
        
        for color, variant in styles:
            btn = UButton(
                text=f'{color}\n{variant}',
                color=color,
                variant=variant,
                size_hint=(None, None),
                size=(dp(120), dp(50))
            )
            
            popover = UPopover(
                trigger=btn,
                mode='top',
                arrow=True,
                color=color,
                variant=variant,
                card_size=(dp(200), dp(100))
            )
            
            content = BoxLayout(orientation='vertical', spacing=dp(8))
            content.add_widget(Label(
                text=f'Popover {color} {variant}',
                color=(1, 1, 1, 1),
                size_hint_y=None,
                height=dp(30)
            ))
            
            close_btn = UButton(
                text='Fermer',
                color=color,
                variant='ghost',
                size_hint_y=None,
                height=dp(35)
            )
            close_btn.bind(on_release=popover.dismiss)
            content.add_widget(close_btn)
            
            popover.body.add_widget(content)
            btn.bind(on_release=popover.open)
            
            grid.add_widget(btn)
        
        section.add_widget(grid)
        return section
    
    def create_arrow_section(self):
        """Section pour tester avec/sans flèche"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150), spacing=dp(10))
        
        title = Label(
            text='Avec et sans flèche',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True
        )
        section.add_widget(title)
        
        grid = BoxLayout(spacing=dp(15), size_hint_y=None, height=dp(100))
        
        # Avec flèche
        btn_with = UButton(
            text='Avec flèche',
            color='blue',
            variant='solid',
            size_hint=(None, None),
            size=(dp(150), dp(50))
        )
        
        popover_with = UPopover(
            trigger=btn_with,
            mode='bottom',
            arrow=True,
            color='blue',
            variant='elevated',
            card_size=(dp(200), dp(100))
        )
        
        content_with = BoxLayout(orientation='vertical', spacing=dp(8))
        content_with.add_widget(Label(
            text='Popover avec flèche ➤',
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(40)
        ))
        close_btn_with = UButton(text='Fermer', color='blue', size_hint_y=None, height=dp(35))
        close_btn_with.bind(on_release=popover_with.dismiss)
        content_with.add_widget(close_btn_with)
        
        popover_with.body.add_widget(content_with)
        btn_with.bind(on_release=popover_with.open)
        
        # Sans flèche
        btn_without = UButton(
            text='Sans flèche',
            color='stone',
            variant='outline',
            size_hint=(None, None),
            size=(dp(150), dp(50))
        )
        
        popover_without = UPopover(
            trigger=btn_without,
            mode='bottom',
            arrow=False,
            color='stone',
            variant='elevated',
            card_size=(dp(200), dp(100))
        )
        
        content_without = BoxLayout(orientation='vertical', spacing=dp(8))
        content_without.add_widget(Label(
            text='Popover sans flèche',
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(40)
        ))
        close_btn_without = UButton(text='Fermer', color='stone', size_hint_y=None, height=dp(35))
        close_btn_without.bind(on_release=popover_without.dismiss)
        content_without.add_widget(close_btn_without)
        
        popover_without.body.add_widget(content_without)
        btn_without.bind(on_release=popover_without.open)
        
        grid.add_widget(btn_with)
        grid.add_widget(BoxLayout())  # Spacer
        grid.add_widget(btn_without)
        
        section.add_widget(grid)
        return section
    
    def create_interactive_section(self):
        """Section avec contenu interactif dans le popover"""
        section = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150), spacing=dp(10))
        
        title = Label(
            text='Contenu interactif',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True
        )
        section.add_widget(title)
        
        btn_container = BoxLayout(size_hint_y=None, height=dp(100))
        
        btn = UButton(
            text='Formulaire dans popover',
            color='purple',
            variant='solid',
            size_hint=(None, None),
            size=(dp(200), dp(50)),
            pos_hint={'center_x': 0.5}
        )
        
        popover = UPopover(
            trigger=btn,
            mode='right',
            arrow=True,
            color='purple',
            variant='elevated',
            card_size=(dp(280), dp(220))
        )
        
        # Contenu avec formulaire
        form = BoxLayout(orientation='vertical', spacing=dp(10))
        
        form.add_widget(Label(
            text='Mini formulaire',
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True
        ))
        
        name_input = UTextInput(
            hint_text='Votre nom',
            color='purple',
            size_hint_y=None,
            height=dp(45)
        )
        form.add_widget(name_input)
        
        checkbox_container, checkbox = self.create_checkbox_with_label(
            'Accepter les conditions',
            'purple'
        )
        form.add_widget(checkbox_container)
        
        buttons = BoxLayout(spacing=dp(8), size_hint_y=None, height=dp(40))
        
        cancel_btn = UButton(
            text='Annuler',
            color='stone',
            variant='ghost',
            size_hint_x=0.5
        )
        cancel_btn.bind(on_release=popover.dismiss)
        
        submit_btn = UButton(
            text='Valider',
            color='purple',
            size_hint_x=0.5
        )
        submit_btn.bind(on_release=lambda x: self.submit_form(popover, name_input.text, checkbox.checked))
        
        buttons.add_widget(cancel_btn)
        buttons.add_widget(submit_btn)
        form.add_widget(buttons)
        
        popover.body.add_widget(form)
        btn.bind(on_release=popover.open)
        
        btn_container.add_widget(btn)
        section.add_widget(btn_container)
        
        return section
    
    def create_checkbox_with_label(self, text, color):
        """Helper pour créer une checkbox avec label"""
        from kivyui.widgets.ucheckbox import create_checkbox_with_label
        return create_checkbox_with_label(text=text, color=color, checked=False)
    
    def submit_form(self, popover, name, accepted):
        """Soumet le formulaire"""
        print(f'Formulaire soumis: Nom={name}, Accepté={accepted}')
        popover.dismiss()


if __name__ == '__main__':
    TestPopoverImprovedApp().run()
