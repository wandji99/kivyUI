"""
Test UDataTable V3 - Nouvelles fonctionnalités
Inspiré de NuxtUI Table
"""

import sys
from pathlib import Path

# Ajouter le dossier parent au PYTHONPATH
sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.metrics import dp
from kivyui.widgets import UDataTable, UButton
from datetime import datetime


class TestDataTableV3App(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=20, spacing=15)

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
            {"key": "name", "title": "Nom", "width": 150},
            {"key": "email", "title": "Email", "width": 200},
            {"key": "role", "title": "Rôle", "width": 100, "align": "center"},
            {"key": "status", "title": "Statut", "width": 100, "align": "center"},
            {"key": "date", "title": "Date", "width": 120, "align": "center"},
            {"key": "salary", "title": "Salaire", "width": 120, "align": "right"},
        ]

        # Formatters personnalisés
        formatters = {
            "salary": lambda x: f"{x:,.0f} €".replace(",", " "),
            "date": lambda x: datetime.strptime(x, "%Y-%m-%d").strftime("%d/%m/%Y"),
            "status": lambda x: f"{x}" if x == "Actif" else f"{x}",
        }

        # Actions sur les lignes avec icônes KivyUI
        actions = [
            {"icon": "pencil", "name": "edit", "callback": self.edit_row},
            {"icon": "eye", "name": "view", "callback": self.view_row},
            {"icon": "trash", "name": "delete", "callback": self.delete_row},
        ]

        # Créer le tableau avec toutes les nouvelles fonctionnalités
        self.table = UDataTable(
            columns=columns,
            data=self.data,
            # Fonctionnalités de base
            selectable=True,
            sortable=True,
            striped=True,
            # Nouvelles fonctionnalités V3
            searchable=True,
            search_placeholder="Rechercher par nom, email ou rôle...",
            search_columns=["name", "email", "role"],
            multi_select=True,
            row_actions=actions,
            column_formatters=formatters,
            exportable=True,
            # Pagination
            paginated=True,
            rows_per_page=5,
            size_hint_y=None,
            height=dp(600),
        )

        # Événements
        self.table.bind(on_search=self.on_search)
        self.table.bind(on_multi_select=self.on_multi_select)
        self.table.bind(on_row_action=self.on_row_action)
        self.table.bind(on_column_sort=self.on_column_sort)

        layout.add_widget(self.table)

        # Boutons de test
        buttons_box = BoxLayout(size_hint_y=None, height=50, spacing=10)

        btn_select_all = UButton(
            text="Sélectionner tout",
            color="blue",
            variant="outline",
            size_hint_x=None,
            width=150,
        )
        btn_select_all.bind(on_release=lambda x: self.table.select_all())
        buttons_box.add_widget(btn_select_all)

        btn_deselect_all = UButton(
            text="Désélectionner",
            color="stone",
            variant="outline",
            size_hint_x=None,
            width=150,
        )
        btn_deselect_all.bind(on_release=lambda x: self.table.deselect_all())
        buttons_box.add_widget(btn_deselect_all)

        btn_get_selected = UButton(
            text="Afficher sélection",
            color="green",
            variant="outline",
            size_hint_x=None,
            width=150,
        )
        btn_get_selected.bind(on_release=lambda x: self.show_selected())
        buttons_box.add_widget(btn_get_selected)

        btn_loading = UButton(
            text="Simuler chargement",
            color="purple",
            variant="outline",
            size_hint_x=None,
            width=170,
        )
        btn_loading.bind(on_release=lambda x: self.simulate_loading())
        buttons_box.add_widget(btn_loading)

        layout.add_widget(buttons_box)

        return layout

    def on_search(self, table, query):
        """Callback de recherche"""
        print(f'🔍 Recherche: "{query}"')
        print(f"   Résultats: {len(table._filtered_data)} ligne(s)")

    def on_multi_select(self, table, selected_rows):
        """Callback de multi-sélection"""
        print(f"✓ Sélection: {len(selected_rows)} ligne(s)")

    def on_row_action(self, table, action_name, row_data, row_index):
        """Callback d'action sur ligne"""
        print(f'⚡ Action "{action_name}" sur: {row_data["name"]} (index {row_index})')

    def on_column_sort(self, table, column_key):
        """Callback de tri"""
        direction = "↓" if table._sort_reverse else "↑"
        print(f'🔄 Tri par "{column_key}" {direction}')

    def edit_row(self, row_data, row_index):
        """Éditer une ligne"""
        print(f"✎ Éditer: {row_data['name']}")

    def view_row(self, row_data, row_index):
        """Voir les détails d'une ligne"""
        print(f"👁 Voir: {row_data['name']}")
        print(f"   Email: {row_data['email']}")
        print(f"   Rôle: {row_data['role']}")
        print(f"   Salaire: {row_data['salary']} €")

    def delete_row(self, row_data, row_index):
        """Supprimer une ligne"""
        print(f"🗑 Supprimer: {row_data['name']}")
        # Supprimer de la liste
        self.data = [d for d in self.data if d["id"] != row_data["id"]]
        self.table.data = self.data

    def show_selected(self):
        """Affiche les lignes sélectionnées"""
        selected = self.table.get_selected_rows()
        print(f"\n📋 Lignes sélectionnées ({len(selected)}):")
        for row in selected:
            print(f"   - {row['name']} ({row['email']})")

    def simulate_loading(self):
        """Simule un chargement"""
        from kivy.clock import Clock

        self.table.loading = True
        Clock.schedule_once(lambda dt: setattr(self.table, "loading", False), 2)


if __name__ == "__main__":
    TestDataTableV3App().run()
