"""
Exemples rapides d'utilisation de KivyUI
Copiez et adaptez ces exemples pour vos projets
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivyui.widgets import *


# ============================================================================
# EXEMPLE 1 : Bouton simple
# ============================================================================

class ButtonExample(App):
    def build(self):
        layout = BoxLayout(padding=50, spacing=20)
        
        # Bouton basique
        btn = UButton(
            text='Cliquez-moi',
            color='blue',
            variant='solid'
        )
        btn.bind(on_release=lambda x: print('Bouton cliqué!'))
        layout.add_widget(btn)
        
        return layout


# ============================================================================
# EXEMPLE 2 : Carte avec contenu
# ============================================================================

class CardExample(App):
    def build(self):
        layout = BoxLayout(padding=50)
        
        # Créer une carte
        card = UCard(variant='elevated', color='blue')
        
        # Header
        header = UCardHeader()
        header.add_widget(UCardTitle(text='Ma Carte'))
        header.add_widget(UCardDescription(text='Description de la carte'))
        card.add_widget(header)
        
        # Contenu
        content = UCardContent()
        from kivy.uix.label import Label
        content.add_widget(Label(
            text='Contenu de la carte',
            color=(1, 1, 1, 1)
        ))
        card.add_widget(content)
        
        # Footer avec bouton
        footer = UCardFooter()
        footer.add_widget(UButton(
            text='Action',
            color='blue',
            size_hint_x=None,
            width=100
        ))
        card.add_widget(footer)
        
        layout.add_widget(card)
        return layout


# ============================================================================
# EXEMPLE 3 : Formulaire avec validation
# ============================================================================

class FormExample(App):
    def build(self):
        layout = BoxLayout(
            orientation='vertical',
            padding=50,
            spacing=20
        )
        
        # Champ nom
        self.name_input = UTextInput(
            color='blue',
            hint_text='Entrez votre nom'
        )
        layout.add_widget(self.name_input)
        
        # Champ email
        self.email_input = UTextInput(
            color='green',
            hint_text='Entrez votre email'
        )
        layout.add_widget(self.email_input)
        
        # Select niveau
        container, self.level_select = create_select_with_label(
            label_text='Niveau',
            color='purple',
            placeholder='Choisissez votre niveau'
        )
        self.level_select.options = ['Débutant', 'Intermédiaire', 'Avancé']
        layout.add_widget(container)
        
        # Bouton de soumission
        submit_btn = UButton(
            text='Soumettre',
            color='blue',
            size_hint_y=None,
            height=50
        )
        submit_btn.bind(on_release=self.submit_form)
        layout.add_widget(submit_btn)
        
        return layout
    
    def submit_form(self, instance):
        name = self.name_input.text
        email = self.email_input.text
        level = self.level_select.selected_value
        
        print(f'Formulaire soumis:')
        print(f'  Nom: {name}')
        print(f'  Email: {email}')
        print(f'  Niveau: {level}')


# ============================================================================
# EXEMPLE 4 : Modal interactif
# ============================================================================

class ModalExample(App):
    def build(self):
        layout = BoxLayout(padding=50)
        
        btn = UButton(
            text='Ouvrir Modal',
            color='purple'
        )
        btn.bind(on_release=self.open_modal)
        layout.add_widget(btn)
        
        return layout
    
    def open_modal(self, instance):
        modal = UModal(
            title='Mon Modal',
            modal_width=400,
            modal_height=300,
            closable=True
        )
        
        # Contenu
        from kivy.uix.label import Label
        content = Label(
            text='Contenu du modal',
            color=(1, 1, 1, 1)
        )
        modal.add_content(content)
        
        # Bouton de fermeture
        close_btn = UButton(
            text='Fermer',
            color='stone',
            size_hint_x=None,
            width=100
        )
        close_btn.bind(on_release=lambda x: modal.dismiss())
        modal.add_footer_button(close_btn)
        
        modal.open()


# ============================================================================
# EXEMPLE 5 : Tableau de données
# ============================================================================

class TableExample(App):
    def build(self):
        layout = BoxLayout(padding=50)
        
        # Configuration des colonnes
        columns = [
            {'key': 'id', 'title': 'ID', 'width': 60, 'align': 'center'},
            {'key': 'name', 'title': 'Nom', 'width': 150},
            {'key': 'email', 'title': 'Email', 'width': 200}
        ]
        
        # Données
        data = [
            {'id': 1, 'name': 'Alice', 'email': 'alice@example.com'},
            {'id': 2, 'name': 'Bob', 'email': 'bob@example.com'},
            {'id': 3, 'name': 'Claire', 'email': 'claire@example.com'}
        ]
        
        # Créer le tableau
        table = UDataTable(
            columns=columns,
            data=data,
            selectable=True,
            sortable=True,
            striped=True,
            size_hint_y=None,
            height=300
        )
        
        table.bind(on_row_select=self.on_row_select)
        layout.add_widget(table)
        
        return layout
    
    def on_row_select(self, table, row_index, row_data):
        print(f'Ligne sélectionnée: {row_data["name"]}')


# ============================================================================
# EXEMPLE 6 : Alertes et notifications
# ============================================================================

class AlertExample(App):
    def build(self):
        layout = BoxLayout(
            orientation='vertical',
            padding=50,
            spacing=20
        )
        
        # Boutons pour créer des alertes
        btn_success = UButton(
            text='Alert Success',
            color='green',
            size_hint_y=None,
            height=50
        )
        btn_success.bind(on_release=lambda x: self.show_alert('success'))
        layout.add_widget(btn_success)
        
        btn_error = UButton(
            text='Alert Error',
            color='red',
            size_hint_y=None,
            height=50
        )
        btn_error.bind(on_release=lambda x: self.show_alert('error'))
        layout.add_widget(btn_error)
        
        # Container pour les alertes
        self.alert_container = BoxLayout(
            orientation='vertical',
            spacing=10,
            size_hint_y=None
        )
        self.alert_container.bind(minimum_height=self.alert_container.setter('height'))
        layout.add_widget(self.alert_container)
        
        return layout
    
    def show_alert(self, alert_type):
        if alert_type == 'success':
            alert = create_success_alert(
                title='Succès !',
                description='Opération réussie',
                closable=True
            )
        else:
            alert = create_error_alert(
                title='Erreur !',
                description='Une erreur est survenue',
                closable=True
            )
        
        self.alert_container.add_widget(alert)


# ============================================================================
# EXEMPLE 7 : Toggles et Checkboxes
# ============================================================================

class ToggleCheckboxExample(App):
    def build(self):
        layout = BoxLayout(
            orientation='vertical',
            padding=50,
            spacing=30
        )
        
        # Toggles
        toggle_box = BoxLayout(size_hint_y=None, height=50, spacing=20)
        
        toggle1 = UToggle(color='blue', active=False)
        toggle1.bind(active=lambda instance, value: print(f'Toggle 1: {value}'))
        toggle_box.add_widget(toggle1)
        
        toggle2 = UToggle(color='green', active=True)
        toggle2.bind(active=lambda instance, value: print(f'Toggle 2: {value}'))
        toggle_box.add_widget(toggle2)
        
        layout.add_widget(toggle_box)
        
        # Checkboxes
        checkbox_box = BoxLayout(size_hint_y=None, height=50, spacing=20)
        
        container1, checkbox1 = create_checkbox_with_label(
            text='Option 1',
            color='blue',
            checked=False
        )
        checkbox1.bind(checked=lambda instance, value: print(f'Checkbox 1: {value}'))
        checkbox_box.add_widget(container1)
        
        container2, checkbox2 = create_checkbox_with_label(
            text='Option 2',
            color='green',
            checked=True
        )
        checkbox2.bind(checked=lambda instance, value: print(f'Checkbox 2: {value}'))
        checkbox_box.add_widget(container2)
        
        layout.add_widget(checkbox_box)
        
        return layout


# ============================================================================
# EXEMPLE 8 : Tabs avec contenu dynamique
# ============================================================================

class TabsExample(App):
    def build(self):
        layout = BoxLayout(padding=50)
        
        tabs = UTabs(size_hint_y=None, height=400)
        
        # Tab 1
        content1 = BoxLayout(orientation='vertical', padding=20, spacing=10)
        from kivy.uix.label import Label
        content1.add_widget(Label(
            text='Contenu de l\'onglet 1',
            color=(1, 1, 1, 1)
        ))
        content1.add_widget(UButton(
            text='Action 1',
            color='blue',
            size_hint_y=None,
            height=50
        ))
        tabs.add_tab('tab1', 'Onglet 1', content1)
        
        # Tab 2
        content2 = BoxLayout(orientation='vertical', padding=20, spacing=10)
        content2.add_widget(Label(
            text='Contenu de l\'onglet 2',
            color=(1, 1, 1, 1)
        ))
        tabs.add_tab('tab2', 'Onglet 2', content2, badge_text='5')
        
        # Tab 3
        content3 = BoxLayout(orientation='vertical', padding=20, spacing=10)
        content3.add_widget(Label(
            text='Contenu de l\'onglet 3',
            color=(1, 1, 1, 1)
        ))
        tabs.add_tab('tab3', 'Onglet 3', content3)
        
        layout.add_widget(tabs)
        return layout


# ============================================================================
# Lancer un exemple
# ============================================================================

if __name__ == '__main__':
    # Décommentez l'exemple que vous voulez tester
    
    # ButtonExample().run()
    # CardExample().run()
    # FormExample().run()
    # ModalExample().run()
    # TableExample().run()
    # AlertExample().run()
    # ToggleCheckboxExample().run()
    TabsExample().run()
