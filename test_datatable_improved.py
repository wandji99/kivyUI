#!/usr/bin/env python
"""Test des améliorations du UDataTable"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivyui.widgets import UDataTable, UButton

class TestDataTableApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Titre
        layout.add_widget(Label(
            text='Test UDataTable Amélioré',
            size_hint_y=None,
            height=50,
            font_size='24sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        # Boutons de contrôle
        controls = BoxLayout(size_hint_y=None, height=50, spacing=10)
        
        btn_add = UButton(
            text='Ajouter ligne',
            color='green',
            size_hint_x=None,
            width=150
        )
        btn_add.bind(on_release=self.add_row)
        controls.add_widget(btn_add)
        
        btn_remove = UButton(
            text='Supprimer sélection',
            color='red',
            size_hint_x=None,
            width=180
        )
        btn_remove.bind(on_release=self.remove_selected)
        controls.add_widget(btn_remove)
        
        btn_clear = UButton(
            text='Vider tableau',
            color='orange',
            size_hint_x=None,
            width=150
        )
        btn_clear.bind(on_release=self.clear_table)
        controls.add_widget(btn_clear)
        
        layout.add_widget(controls)
        
        # Configuration du tableau
        columns = [
            {'key': 'id', 'title': 'ID', 'width': 60, 'align': 'center'},
            {'key': 'name', 'title': 'Nom', 'width': 150},
            {'key': 'email', 'title': 'Email', 'width': 200},
            {'key': 'age', 'title': 'Âge', 'width': 80, 'align': 'center'},
            {'key': 'status', 'title': 'Statut', 'width': 100, 'align': 'center'}
        ]
        
        data = [
            {'id': 1, 'name': 'Alice Martin', 'email': 'alice@example.com', 'age': 28, 'status': 'Actif'},
            {'id': 2, 'name': 'Bob Dupont', 'email': 'bob@example.com', 'age': 34, 'status': 'Inactif'},
            {'id': 3, 'name': 'Claire Bernard', 'email': 'claire@example.com', 'age': 25, 'status': 'Actif'},
            {'id': 4, 'name': 'David Moreau', 'email': 'david@example.com', 'age': 42, 'status': 'Actif'},
            {'id': 5, 'name': 'Emma Petit', 'email': 'emma@example.com', 'age': 31, 'status': 'Inactif'}
        ]
        
        self.table = UDataTable(
            columns=columns,
            data=data,
            selectable=True,
            sortable=True,
            striped=True,
            size_hint_y=None,
            height=350
        )
        
        self.table.bind(on_row_select=self.on_row_select)
        self.table.bind(on_column_sort=self.on_column_sort)
        
        layout.add_widget(self.table)
        
        # Info
        self.info_label = Label(
            text='Testez : hover sur les lignes, clic pour sélectionner, clic sur en-tête pour trier',
            size_hint_y=None,
            height=40,
            color=(0.7, 0.7, 0.7, 1)
        )
        layout.add_widget(self.info_label)
        
        return layout
    
    def on_row_select(self, table, row_index, row_data):
        """Gère la sélection de ligne"""
        self.info_label.text = f'Ligne sélectionnée: {row_data["name"]} ({row_data["email"]})'
        print(f'Sélection: {row_data}')
    
    def on_column_sort(self, table, column_key):
        """Gère le tri par colonne"""
        # Tri avec alternance croissant/décroissant
        if not hasattr(table, '_sort_reverse'):
            table._sort_reverse = {}
        
        reverse = table._sort_reverse.get(column_key, False)
        table.sort_by_column(column_key, reverse)
        table._sort_reverse[column_key] = not reverse
        
        order = 'décroissant' if reverse else 'croissant'
        self.info_label.text = f'Tri par {column_key} en ordre {order}'
        print(f'Tri: {column_key} ({order})')
    
    def add_row(self, instance):
        """Ajoute une nouvelle ligne"""
        import random
        new_id = len(self.table.data) + 1
        names = ['François', 'Gabrielle', 'Henri', 'Isabelle', 'Jacques']
        name = random.choice(names) + f' {new_id}'
        
        new_row = {
            'id': new_id,
            'name': name,
            'email': f'{name.lower().replace(" ", ".")}@example.com',
            'age': random.randint(20, 60),
            'status': random.choice(['Actif', 'Inactif'])
        }
        
        self.table.add_row(new_row)
        self.info_label.text = f'Ligne ajoutée: {name}'
    
    def remove_selected(self, instance):
        """Supprime la ligne sélectionnée"""
        if self.table.selected_row >= 0:
            row_data = self.table.get_selected_data()
            self.table.remove_row(self.table.selected_row)
            self.info_label.text = f'Ligne supprimée: {row_data["name"]}'
        else:
            self.info_label.text = 'Aucune ligne sélectionnée'
    
    def clear_table(self, instance):
        """Vide le tableau"""
        self.table.data = []
        self.info_label.text = 'Tableau vidé - État vide affiché'

if __name__ == '__main__':
    TestDataTableApp().run()
