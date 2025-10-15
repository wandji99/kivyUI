"""
Test simple UDataTable V5
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivyui.widgets.datatable.table_v5 import UDataTableV5


class TestV5SimpleApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=20)

        # Données simples
        data = [
            {"id": i, "name": f"Person {i}", "value": i * 100}
            for i in range(1, 101)  # 100 lignes
        ]

        # Colonnes
        columns = [
            {"key": "id", "title": "ID", "width": 80},
            {"key": "name", "title": "Nom", "width": 150},
            {"key": "value", "title": "Valeur", "width": 100},
        ]

        # Tableau V5
        table = UDataTableV5(
            columns=columns,
            data=data,
            use_virtualization=True,
            virtualization_threshold=50,
        )

        layout.add_widget(table)
        return layout


if __name__ == "__main__":
    print("Test simple V5 avec 100 lignes")
    TestV5SimpleApp().run()
