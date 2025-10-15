"""
Test UDataTable V4 - Version modulaire avec support clavier et export
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from kivyui.widgets import UDataTable, UButton
from datetime import datetime


class TestDataTableV4App(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=20, spacing=15)

        # Titre
        title = Label(
            text="🚀 UDataTable V4 - Test Complet",
            size_hint_y=None,
            height=dp(50),
            font_size=dp(24),
            bold=True,
            color=(0.2, 0.2, 0.2, 1)
        )
        layout.add_widget(title)

        # Instructions
        instructions = Label(
            text="✨ Nouvelles fonctionnalités V4:\n"
                 "• Navigation clavier: ↑↓ pour naviguer, Enter pour sélectionner\n"
                 "• Ctrl+A pour tout sélectionner, Escape pour désélectionner\n"
                 "• Page Up/Down pour changer de page\n"
                 "• Export vers fichiers (dossier 'exports/')\n"
                 "• Architecture modulaire et code amélioré",
            size_hint_y=None,
            height=dp(120),
            font_size=dp(13),
            color=(0.4, 0.4, 0.4, 1),
            halign='left',
            valign='top'
        )
        instructions.bind(size=instructions.setter('text_size'))
        layout.add_widget(instructions)

        # Données de test
        self.data = [
            {
                "id": 1,
                "name": "Alice Martin",
                "email": "alice@example.com",
                "role": "Admin",
                "status": "Actif",
                "date": "2024-01-15",
                "salary": 75000,
            },
            {
                "id": 2,
                "name": "Bob Dupont",
                "email": "bob@example.com",
                "role": "User",
                "status": "Inactif",
                "date": "2024-02-20",
                "salary": 55000,
            },
            {
                "id": 3,
                "name": "Claire Bernard",
                "email": "claire@example.com",
                "role": "Manager",
                "status": "Actif",
                "date": "2024-03-10",
                "salary": 85000,
            },
            {
                "id": 4,
                "name": "David Moreau",
                "email": "david@example.com",
                "role": "User",
                "status": "Actif",
                "date": "2024-01-25",
                "salary": 60000,
            },
            {
                "id": 5,
                "name": "Emma Petit",
                "email": "emma@example.com",
                "role": "Admin",
                "status": "Inactif",
                "date": "2024-04-05",
                "salary": 72000,
            },
            {
                "id": 6,
                "name": "François Leroy",
                "email": "francois@example.com",
                "role": "User",
                "status": "Actif",
                "date": "2024-02-14",
                "salary": 58000,
            },
            {
                "id": 7,
                "name": "Gabrielle Roux",
                "email": "gabrielle@example.com",
                "role": "Manager",
                "status": "Actif",
                "date": "2024-03-22",
                "salary": 90000,
            },
            {
                "id": 8,
                "name": "Henri Blanc",
                "email": "henri@example.com",
                "role": "User",
                "status": "Actif",
                "date": "2024-01-30",
                "salary": 62000,
            },
        ]

        # Configuration des colonnes
        columns = [
            {"key": "id", "title": "ID", "width": 60, "align": "center"},
            {"key": "name", "title": "Nom", "width": 150, "align": "left"},
            {"key": "email", "title": "Email", "width": 200, "align": "left"},
            {"key": "role", "title": "Rôle", "width": 100, "align": "center"},
            {"key": "status", "title": "Statut", "width": 100, "align": "center"},
            {"key": "salary", "title": "Salaire", "width": 120, "align": "right"},
        ]

        # Formatter pour le salaire
        def format_salary(value):
            return f"{value:,.0f} €".replace(",", " ")

        # Actions sur les lignes
        def on_edit(row_data, row_index):
            print(f"✏️  Éditer: {row_data['name']} (index {row_index})")

        def on_view(row_data, row_index):
            print(f"👁️  Voir: {row_data['name']} (index {row_index})")

        def on_delete(row_data, row_index):
            print(f"🗑️  Supprimer: {row_data['name']} (index {row_index})")
            self.table.remove_row(row_index)

        row_actions = [
            {"icon": "pencil", "name": "edit", "callback": on_edit},
            {"icon": "eye", "name": "view", "callback": on_view},
            {"icon": "trash", "name": "delete", "callback": on_delete},
        ]

        # Créer le tableau avec toutes les fonctionnalités V4
        self.table = UDataTable(
            columns=columns,
            data=self.data,
            selectable=True,
            sortable=True,
            striped=True,
            paginated=True,
            rows_per_page=5,
            searchable=True,
            search_placeholder="Rechercher par nom, email, rôle...",
            search_columns=["name", "email", "role"],
            multi_select=True,
            row_actions=row_actions,
            exportable=True,
            show_footer=True,
            keyboard_navigation=True,  # ✨ Nouveau V4
        )

        # Appliquer le formatter
        self.table.set_column_formatter("salary", format_salary)

        # Événements
        self.table.bind(on_row_select=self.on_row_select)
        self.table.bind(on_column_sort=self.on_column_sort)
        self.table.bind(on_page_change=self.on_page_change)
        self.table.bind(on_search=self.on_search)
        self.table.bind(on_multi_select=self.on_multi_select)
        self.table.bind(on_row_action=self.on_row_action)

        layout.add_widget(self.table)

        # Boutons de test
        buttons_box = BoxLayout(
            size_hint_y=None,
            height=dp(50),
            spacing=dp(10)
        )

        # Bouton pour ajouter une ligne
        add_btn = UButton(
            text="Ajouter une ligne",
            color="green",
            variant="solid",
            size_hint_x=None,
            width=dp(150)
        )
        add_btn.bind(on_release=self.add_test_row)
        buttons_box.add_widget(add_btn)

        # Bouton pour activer/désactiver le loading
        loading_btn = UButton(
            text="Toggle Loading",
            color="blue",
            variant="outline",
            size_hint_x=None,
            width=dp(150)
        )
        loading_btn.bind(on_release=self.toggle_loading)
        buttons_box.add_widget(loading_btn)

        # Bouton pour exporter la sélection
        export_sel_btn = UButton(
            text="Exporter sélection",
            color="purple",
            variant="outline",
            size_hint_x=None,
            width=dp(160)
        )
        export_sel_btn.bind(on_release=self.export_selection)
        buttons_box.add_widget(export_sel_btn)

        buttons_box.add_widget(BoxLayout())  # Spacer

        layout.add_widget(buttons_box)

        return layout

    def on_row_select(self, table, row_index, row_data):
        print(f"📌 Ligne sélectionnée: {row_data['name']} (index {row_index})")

    def on_column_sort(self, table, column_key):
        print(f"🔄 Tri par colonne: {column_key}")

    def on_page_change(self, table, page):
        print(f"📄 Changement de page: {page}")

    def on_search(self, table, query):
        print(f"🔍 Recherche: '{query}'")

    def on_multi_select(self, table, selected_rows):
        print(f"✅ Sélection multiple: {len(selected_rows)} ligne(s)")

    def on_row_action(self, table, action_name, row_data, row_index):
        print(f"⚡ Action '{action_name}' sur {row_data['name']}")

    def add_test_row(self, instance):
        """Ajoute une ligne de test"""
        new_id = len(self.table.data) + 1
        new_row = {
            "id": new_id,
            "name": f"Nouveau {new_id}",
            "email": f"nouveau{new_id}@example.com",
            "role": "User",
            "status": "Actif",
            "date": datetime.now().strftime("%Y-%m-%d"),
            "salary": 50000,
        }
        self.table.add_row(new_row)
        print(f"➕ Ligne ajoutée: {new_row['name']}")

    def toggle_loading(self, instance):
        """Active/désactive le loading"""
        self.table.loading = not self.table.loading
        print(f"⏳ Loading: {self.table.loading}")

    def export_selection(self, instance):
        """Exporte les lignes sélectionnées"""
        if self.table.selected_rows:
            success = self.table.export_selected_to_csv('exports/selection.csv')
            if success:
                print(f"✅ Export réussi: {len(self.table.selected_rows)} ligne(s)")
        else:
            print("⚠️  Aucune ligne sélectionnée")


if __name__ == "__main__":
    TestDataTableV4App().run()
