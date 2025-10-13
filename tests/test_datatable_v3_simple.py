"""
Test simple UDataTable V3 - Vérification rapide
"""

import sys
from pathlib import Path

# Ajouter le dossier parent au PYTHONPATH
sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.metrics import dp
from kivyui.widgets import UDataTable


class SimpleTestApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Données simples
        data = [
            {'id': 1, 'name': 'Alice', 'email': 'alice@example.com'},
            {'id': 2, 'name': 'Bob', 'email': 'bob@example.com'},
            {'id': 3, 'name': 'Claire', 'email': 'claire@example.com'},
        ]
        
        # Colonnes
        columns = [
            {'key': 'id', 'title': 'ID', 'width': 60, 'align': 'center'},
            {'key': 'name', 'title': 'Nom', 'width': 150},
            {'key': 'email', 'title': 'Email', 'width': 200},
        ]
        
        # Créer le tableau avec fonctionnalités V3
        table = UDataTable(
            columns=columns,
            data=data,
            
            # V3 features
            searchable=True,
            multi_select=True,
            exportable=True,
            
            size_hint_y=None,
            height=dp(400)
        )
        
        # Événements
        table.bind(on_search=lambda t, q: print(f'🔍 Recherche: {q}'))
        table.bind(on_multi_select=lambda t, r: print(f'✓ {len(r)} sélectionnées'))
        
        layout.add_widget(table)
        
        return layout


if __name__ == '__main__':
    print('🚀 Lancement du test simple UDataTable V3...')
    print('   - Recherche activée')
    print('   - Multi-sélection activée')
    print('   - Export activé')
    print('')
    SimpleTestApp().run()
