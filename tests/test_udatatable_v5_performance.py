"""
Test UDataTable V5 - Performance avec grandes données
Test de virtualisation avec 10 000+ lignes
"""

import sys
from pathlib import Path
import time
import random

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from kivyui.widgets.datatable.table_v5 import UDataTableV5
from kivyui.widgets import UButton


class TestDataTableV5PerformanceApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=20, spacing=15)

        # Titre
        title = Label(
            text="🚀 UDataTable V5 - Test de Performance",
            size_hint_y=None,
            height=dp(50),
            font_size=dp(24),
            bold=True,
            color=(0.2, 0.2, 0.2, 1)
        )
        layout.add_widget(title)

        # Instructions
        instructions = Label(
            text="✨ Test de virtualisation avec grandes données:\n"
                 "• Génération de 10 000 lignes\n"
                 "• Virtualisation automatique (RecycleView)\n"
                 "• Performances optimales\n"
                 "• Navigation fluide",
            size_hint_y=None,
            height=dp(100),
            font_size=dp(13),
            color=(0.4, 0.4, 0.4, 1),
            halign='left',
            valign='top'
        )
        instructions.bind(size=instructions.setter('text_size'))
        layout.add_widget(instructions)

        # Statistiques
        self.stats_label = Label(
            text="Génération des données...",
            size_hint_y=None,
            height=dp(80),
            font_size=dp(12),
            color=(0.3, 0.6, 1, 1),
            halign='left',
            valign='top'
        )
        self.stats_label.bind(size=self.stats_label.setter('text_size'))
        layout.add_widget(self.stats_label)

        # Générer les données
        print("🔄 Génération de 10 000 lignes...")
        start_time = time.time()
        
        self.data = self.generate_large_dataset(10000)
        
        generation_time = time.time() - start_time
        print(f"✅ Données générées en {generation_time:.2f}s")

        # Configuration des colonnes
        columns = [
            {"key": "id", "title": "ID", "width": 80, "align": "center"},
            {"key": "name", "title": "Nom", "width": 150, "align": "left"},
            {"key": "email", "title": "Email", "width": 200, "align": "left"},
            {"key": "department", "title": "Département", "width": 120, "align": "center"},
            {"key": "salary", "title": "Salaire", "width": 120, "align": "right"},
            {"key": "status", "title": "Statut", "width": 100, "align": "center"},
        ]

        # Formatter pour le salaire
        def format_salary(value):
            return f"{value:,.0f} €".replace(",", " ")

        # Créer le tableau avec virtualisation
        print("🔄 Création du tableau...")
        start_time = time.time()
        
        self.table = UDataTableV5(
            columns=columns,
            data=self.data,
            selectable=True,
            sortable=True,
            striped=True,
            paginated=True,
            rows_per_page=50,  # Plus de lignes par page avec virtualisation
            searchable=True,
            multi_select=True,
            exportable=True,
            keyboard_navigation=True,
            use_virtualization=True,  # ✨ V5
            virtualization_threshold=100,  # ✨ V5
        )

        # Appliquer le formatter
        self.table.set_column_formatter("salary", format_salary)

        creation_time = time.time() - start_time
        print(f"✅ Tableau créé en {creation_time:.2f}s")

        # Afficher les statistiques
        self.update_stats(generation_time, creation_time)

        layout.add_widget(self.table)

        # Boutons de test
        buttons_box = BoxLayout(
            size_hint_y=None,
            height=dp(50),
            spacing=dp(10)
        )

        # Bouton pour générer plus de données
        gen_btn = UButton(
            text="Générer 5000 lignes",
            color="green",
            variant="solid",
            size_hint_x=None,
            width=dp(180)
        )
        gen_btn.bind(on_release=self.add_more_data)
        buttons_box.add_widget(gen_btn)

        # Bouton pour tester la recherche
        search_btn = UButton(
            text="Recherche aléatoire",
            color="blue",
            variant="outline",
            size_hint_x=None,
            width=dp(180)
        )
        search_btn.bind(on_release=self.random_search)
        buttons_box.add_widget(search_btn)

        # Bouton pour afficher les stats
        stats_btn = UButton(
            text="Afficher stats",
            color="purple",
            variant="outline",
            size_hint_x=None,
            width=dp(150)
        )
        stats_btn.bind(on_release=self.show_performance_stats)
        buttons_box.add_widget(stats_btn)

        # Bouton pour toggle virtualisation
        toggle_btn = UButton(
            text="Toggle virtualisation",
            color="orange",
            variant="ghost",
            size_hint_x=None,
            width=dp(180)
        )
        toggle_btn.bind(on_release=self.toggle_virtualization)
        buttons_box.add_widget(toggle_btn)

        buttons_box.add_widget(BoxLayout())  # Spacer

        layout.add_widget(buttons_box)

        return layout

    def generate_large_dataset(self, count):
        """Génère un grand jeu de données pour les tests
        
        Args:
            count: Nombre de lignes à générer
        
        Returns:
            list: Liste de dictionnaires de données
        """
        departments = ["IT", "RH", "Finance", "Marketing", "Ventes", "Support"]
        statuses = ["Actif", "Inactif", "En congé"]
        
        first_names = ["Alice", "Bob", "Claire", "David", "Emma", "François", 
                      "Gabrielle", "Henri", "Isabelle", "Jacques"]
        last_names = ["Martin", "Dupont", "Bernard", "Moreau", "Petit", "Leroy",
                     "Roux", "Blanc", "Simon", "Laurent"]
        
        data = []
        for i in range(1, count + 1):
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            
            data.append({
                "id": i,
                "name": f"{first_name} {last_name}",
                "email": f"{first_name.lower()}.{last_name.lower()}{i}@example.com",
                "department": random.choice(departments),
                "salary": random.randint(30000, 120000),
                "status": random.choice(statuses),
            })
        
        return data

    def update_stats(self, generation_time, creation_time):
        """Met à jour l'affichage des statistiques"""
        stats = self.table.get_performance_stats()
        
        self.stats_label.text = (
            f"📊 Statistiques:\n"
            f"• Génération: {generation_time:.2f}s\n"
            f"• Création tableau: {creation_time:.2f}s\n"
            f"• Mode: {stats['mode'].upper()}\n"
            f"• Lignes totales: {stats['total_rows']:,}\n"
            f"• Lignes affichées: {stats['displayed_rows']}"
        )

    def add_more_data(self, instance):
        """Ajoute plus de données au tableau"""
        print("🔄 Ajout de 5000 lignes...")
        start_time = time.time()
        
        new_data = self.generate_large_dataset(5000)
        current_max_id = max(row['id'] for row in self.table.data)
        
        # Ajuster les IDs
        for i, row in enumerate(new_data, 1):
            row['id'] = current_max_id + i
        
        # Ajouter au tableau
        self.table.data = list(self.table.data) + new_data
        
        add_time = time.time() - start_time
        print(f"✅ {len(new_data)} lignes ajoutées en {add_time:.2f}s")
        
        self.show_performance_stats(None)

    def random_search(self, instance):
        """Effectue une recherche aléatoire"""
        departments = ["IT", "RH", "Finance", "Marketing", "Ventes", "Support"]
        query = random.choice(departments)
        
        print(f"🔍 Recherche: '{query}'")
        start_time = time.time()
        
        self.table.search(query)
        
        search_time = time.time() - start_time
        print(f"✅ Recherche terminée en {search_time:.3f}s")
        
        self.show_performance_stats(None)

    def show_performance_stats(self, instance):
        """Affiche les statistiques de performance"""
        stats = self.table.get_performance_stats()
        
        print("\n" + "="*60)
        print("📊 STATISTIQUES DE PERFORMANCE")
        print("="*60)
        print(f"Mode:                  {stats['mode'].upper()}")
        print(f"Virtualisation:        {'✅ Activée' if stats['is_virtualized'] else '❌ Désactivée'}")
        print(f"Seuil virtualisation:  {stats['virtualization_threshold']} lignes")
        print(f"Lignes totales:        {stats['total_rows']:,}")
        print(f"Lignes filtrées:       {stats['filtered_rows']:,}")
        print(f"Lignes affichées:      {stats['displayed_rows']}")
        print(f"Pagination:            {'✅ Activée' if stats['paginated'] else '❌ Désactivée'}")
        if stats['paginated']:
            print(f"Page courante:         {stats['current_page']}")
        print("="*60 + "\n")

    def toggle_virtualization(self, instance):
        """Active/désactive la virtualisation"""
        self.table.use_virtualization = not self.table.use_virtualization
        
        print(f"🔄 Virtualisation: {'✅ Activée' if self.table.use_virtualization else '❌ Désactivée'}")
        
        # Reconstruire le tableau
        self.table._rebuild_table()
        
        self.show_performance_stats(None)


if __name__ == "__main__":
    print("\n" + "="*60)
    print("🚀 UDataTable V5 - Test de Performance")
    print("="*60)
    print("Test avec 10 000 lignes")
    print("Virtualisation avec RecycleView")
    print("="*60 + "\n")
    
    TestDataTableV5PerformanceApp().run()
