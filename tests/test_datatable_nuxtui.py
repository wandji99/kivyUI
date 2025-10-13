#!/usr/bin/env python
"""Test du UDataTable amélioré - Style NuxtUI"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.clock import Clock
from kivyui.widgets import UDataTable, UButton, UToggle
from kivyui.widgets.ucheckbox import create_checkbox_with_label

class TestDataTableNuxtUIApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Titre
        layout.add_widget(Label(
            text='🎨 UDataTable - Style NuxtUI',
            size_hint_y=None,
            height=50,
            font_size='28sp',
            bold=True,
            color=(1, 1, 1, 1)
        ))
        
        # Contrôles
        controls = BoxLayout(size_hint_y=None, height=80, spacing=10, orientation='vertical')
        
        # Ligne 1 : Actions
        row1 = BoxLayout(size_hint_y=None, height=35, spacing=10)
        
        btn_add = UButton(
            text='➕ Ajouter',
            color='green',
            size_hint_x=None,
            width=120
        )
        btn_add.bind(on_release=self.add_row)
        row1.add_widget(btn_add)
        
        btn_remove = UButton(
            text='🗑️ Supprimer',
            color='red',
            size_hint_x=None,
            width=130
        )
        btn_remove.bind(on_release=self.remove_selected)
        row1.add_widget(btn_remove)
        
        btn_load = UButton(
            text='🔄 Simuler chargement',
            color='blue',
            size_hint_x=None,
            width=180
        )
        btn_load.bind(on_release=self.simulate_loading)
        row1.add_widget(btn_load)
        
        row1.add_widget(BoxLayout())  # Spacer
        controls.add_widget(row1)
        
        # Ligne 2 : Options
        row2 = BoxLayout(size_hint_y=None, height=35, spacing=15)
        
        # Toggle pagination
        pagination_container, self.pagination_toggle = create_checkbox_with_label(
            text='Pagination',
            color='blue',
            checked=False
        )
        self.pagination_toggle.bind(checked=self.toggle_pagination)
        row2.add_widget(pagination_container)
        
        # Toggle striped
        striped_container, self.striped_toggle = create_checkbox_with_label(
            text='Lignes alternées',
            color='green',
            checked=True
        )
        self.striped_toggle.bind(checked=self.toggle_striped)
        row2.add_widget(striped_container)
        
        # Toggle selectable
        select_container, self.select_toggle = create_checkbox_with_label(
            text='Sélection',
            color='purple',
            checked=True
        )
        self.select_toggle.bind(checked=self.toggle_selectable)
        row2.add_widget(select_container)
        
        row2.add_widget(BoxLayout())  # Spacer
        controls.add_widget(row2)
        
        layout.add_widget(controls)
        
        # Configuration du tableau
        columns = [
            {'key': 'id', 'title': 'ID', 'width': 60, 'align': 'center'},
            {'key': 'name', 'title': 'Nom', 'width': 150},
            {'key': 'email', 'title': 'Email', 'width': 220},
            {'key': 'age', 'title': 'Âge', 'width': 80, 'align': 'center'},
            {'key': 'role', 'title': 'Rôle', 'width': 120},
            {'key': 'status', 'title': 'Statut', 'width': 100, 'align': 'center'}
        ]
        
        # Données de test (plus de données pour tester la pagination)
        self.sample_data = [
            {'id': 1, 'name': 'Alice Martin', 'email': 'alice.martin@example.com', 'age': 28, 'role': 'Développeur', 'status': 'Actif'},
            {'id': 2, 'name': 'Bob Dupont', 'email': 'bob.dupont@example.com', 'age': 34, 'role': 'Designer', 'status': 'Inactif'},
            {'id': 3, 'name': 'Claire Bernard', 'email': 'claire.bernard@example.com', 'age': 25, 'role': 'Manager', 'status': 'Actif'},
            {'id': 4, 'name': 'David Moreau', 'email': 'david.moreau@example.com', 'age': 42, 'role': 'Développeur', 'status': 'Actif'},
            {'id': 5, 'name': 'Emma Petit', 'email': 'emma.petit@example.com', 'age': 31, 'role': 'Analyste', 'status': 'Inactif'},
            {'id': 6, 'name': 'François Leroy', 'email': 'francois.leroy@example.com', 'age': 29, 'role': 'Développeur', 'status': 'Actif'},
            {'id': 7, 'name': 'Gabrielle Roux', 'email': 'gabrielle.roux@example.com', 'age': 36, 'role': 'Designer', 'status': 'Actif'},
            {'id': 8, 'name': 'Henri Blanc', 'email': 'henri.blanc@example.com', 'age': 27, 'role': 'Manager', 'status': 'Inactif'},
            {'id': 9, 'name': 'Isabelle Noir', 'email': 'isabelle.noir@example.com', 'age': 33, 'role': 'Analyste', 'status': 'Actif'},
            {'id': 10, 'name': 'Jacques Vert', 'email': 'jacques.vert@example.com', 'age': 45, 'role': 'Développeur', 'status': 'Actif'},
            {'id': 11, 'name': 'Karine Bleu', 'email': 'karine.bleu@example.com', 'age': 30, 'role': 'Designer', 'status': 'Actif'},
            {'id': 12, 'name': 'Louis Rose', 'email': 'louis.rose@example.com', 'age': 38, 'role': 'Manager', 'status': 'Inactif'},
            {'id': 13, 'name': 'Marie Jaune', 'email': 'marie.jaune@example.com', 'age': 26, 'role': 'Analyste', 'status': 'Actif'},
            {'id': 14, 'name': 'Nicolas Gris', 'email': 'nicolas.gris@example.com', 'age': 41, 'role': 'Développeur', 'status': 'Actif'},
            {'id': 15, 'name': 'Olivia Violet', 'email': 'olivia.violet@example.com', 'age': 32, 'role': 'Designer', 'status': 'Inactif'},
        ]
        
        self.table = UDataTable(
            columns=columns,
            data=self.sample_data,
            selectable=True,
            sortable=True,
            striped=True,
            paginated=False,
            rows_per_page=5,
            size_hint_y=None,
            height=400
        )
        
        self.table.bind(on_row_select=self.on_row_select)
        self.table.bind(on_column_sort=self.on_column_sort)
        self.table.bind(on_page_change=self.on_page_change)
        
        layout.add_widget(self.table)
        
        # Info
        self.info_label = Label(
            text='✨ Nouvelles fonctionnalités : Tri avec indicateurs ↑↓, Pagination, Loading state, Animations fluides',
            size_hint_y=None,
            height=60,
            color=(0.7, 0.7, 0.7, 1),
            text_size=(None, None),
            halign='center'
        )
        layout.add_widget(self.info_label)
        
        return layout
    
    def on_row_select(self, table, row_index, row_data):
        """Gère la sélection de ligne"""
        self.info_label.text = f'✅ Sélectionné : {row_data["name"]} - {row_data["role"]} ({row_data["email"]})'
        print(f'Sélection: {row_data}')
    
    def on_column_sort(self, table, column_key):
        """Gère le tri par colonne"""
        order = 'décroissant ↓' if table._sort_reverse else 'croissant ↑'
        self.info_label.text = f'🔄 Tri par "{column_key}" en ordre {order}'
        print(f'Tri: {column_key} ({order})')
    
    def on_page_change(self, table, page):
        """Gère le changement de page"""
        total_pages = table._get_total_pages()
        self.info_label.text = f'📄 Page {page} sur {total_pages}'
        print(f'Page: {page}/{total_pages}')
    
    def add_row(self, instance):
        """Ajoute une nouvelle ligne"""
        import random
        new_id = len(self.table.data) + 1
        names = ['Pierre', 'Sophie', 'Thomas', 'Julie', 'Antoine', 'Camille']
        roles = ['Développeur', 'Designer', 'Manager', 'Analyste']
        
        first_name = random.choice(names)
        last_name = f'Test{new_id}'
        name = f'{first_name} {last_name}'
        
        new_row = {
            'id': new_id,
            'name': name,
            'email': f'{first_name.lower()}.{last_name.lower()}@example.com',
            'age': random.randint(22, 55),
            'role': random.choice(roles),
            'status': random.choice(['Actif', 'Inactif'])
        }
        
        self.table.add_row(new_row)
        self.info_label.text = f'➕ Ligne ajoutée : {name}'
    
    def remove_selected(self, instance):
        """Supprime la ligne sélectionnée"""
        if self.table.selected_row >= 0:
            row_data = self.table.get_selected_data()
            self.table.remove_row(self.table.selected_row)
            self.info_label.text = f'🗑️ Ligne supprimée : {row_data["name"]}'
        else:
            self.info_label.text = '⚠️ Aucune ligne sélectionnée'
    
    def simulate_loading(self, instance):
        """Simule un état de chargement"""
        self.table.loading = True
        self.info_label.text = '⏳ Chargement en cours...'
        
        def stop_loading(dt):
            self.table.loading = False
            self.info_label.text = '✅ Chargement terminé !'
        
        Clock.schedule_once(stop_loading, 2)
    
    def toggle_pagination(self, instance, value):
        """Active/désactive la pagination"""
        self.table.paginated = value
        status = 'activée' if value else 'désactivée'
        self.info_label.text = f'📄 Pagination {status}'
    
    def toggle_striped(self, instance, value):
        """Active/désactive les lignes alternées"""
        self.table.striped = value
        status = 'activées' if value else 'désactivées'
        self.info_label.text = f'🎨 Lignes alternées {status}'
    
    def toggle_selectable(self, instance, value):
        """Active/désactive la sélection"""
        self.table.selectable = value
        if not value:
            self.table.clear_selection()
        status = 'activée' if value else 'désactivée'
        self.info_label.text = f'👆 Sélection {status}'

if __name__ == '__main__':
    TestDataTableNuxtUIApp().run()
