# 🚀 UDataTable - Guide de démarrage rapide

## Installation

Le UDataTable fait partie de la bibliothèque KivyUI. Aucune installation supplémentaire n'est nécessaire.

```python
from kivyui.widgets import UDataTable
```

## Utilisation de base

### 1. Tableau simple

```python
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivyui.widgets import UDataTable

class MyApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20)

        # Définir les colonnes
        columns = [
            {'key': 'id', 'title': 'ID', 'width': 60, 'align': 'center'},
            {'key': 'name', 'title': 'Nom', 'width': 150},
            {'key': 'email', 'title': 'Email', 'width': 200}
        ]

        # Définir les données
        data = [
            {'id': 1, 'name': 'Alice Martin', 'email': 'alice@example.com'},
            {'id': 2, 'name': 'Bob Dupont', 'email': 'bob@example.com'},
            {'id': 3, 'name': 'Claire Bernard', 'email': 'claire@example.com'}
        ]

        # Créer le tableau
        table = UDataTable(
            columns=columns,
            data=data,
            size_hint_y=None,
            height=300
        )

        layout.add_widget(table)
        return layout

MyApp().run()
```

### 2. Avec sélection et tri

```python
table = UDataTable(
    columns=columns,
    data=data,
    selectable=True,    # Active la sélection
    sortable=True,      # Active le tri
    striped=True,       # Lignes alternées
    size_hint_y=None,
    height=300
)

# Écouter la sélection
def on_select(table, row_index, row_data):
    print(f"Ligne sélectionnée : {row_data['name']}")

table.bind(on_row_select=on_select)

# Écouter le tri
def on_sort(table, column_key):
    order = 'décroissant' if table._sort_reverse else 'croissant'
    print(f"Trié par {column_key} en ordre {order}")

table.bind(on_column_sort=on_sort)
```

### 3. Avec pagination

```python
# Pour les grands datasets
large_data = [...]  # 100+ lignes

table = UDataTable(
    columns=columns,
    data=large_data,
    paginated=True,         # Active la pagination
    rows_per_page=15,       # 15 lignes par page
    size_hint_y=None,
    height=400
)

# Écouter les changements de page
def on_page_change(table, page):
    print(f"Page {page} affichée")

table.bind(on_page_change=on_page_change)
```

### 4. Avec état de chargement

```python
from kivy.clock import Clock

# Créer le tableau
table = UDataTable(columns=columns, data=[])

# Fonction de chargement
def load_data():
    # Afficher le loading
    table.loading = True

    # Simuler un appel API
    def fetch_data(dt):
        # Récupérer les données...
        table.data = fetched_data
        table.loading = False

    Clock.schedule_once(fetch_data, 2)

# Déclencher le chargement
load_data()
```

## Configuration des colonnes

### Options disponibles

```python
column = {
    'key': 'name',          # Clé dans les données (requis)
    'title': 'Nom',         # Titre affiché (requis)
    'width': 150,           # Largeur en pixels (défaut: 120)
    'align': 'left'         # Alignement: 'left', 'center', 'right' (défaut: 'left')
}
```

### Exemples

```python
columns = [
    # ID centré, petit
    {'key': 'id', 'title': 'ID', 'width': 60, 'align': 'center'},

    # Nom aligné à gauche, moyen
    {'key': 'name', 'title': 'Nom', 'width': 150},

    # Email aligné à gauche, large
    {'key': 'email', 'title': 'Email', 'width': 220},

    # Âge centré, petit
    {'key': 'age', 'title': 'Âge', 'width': 80, 'align': 'center'},

    # Statut centré, moyen
    {'key': 'status', 'title': 'Statut', 'width': 100, 'align': 'center'}
]
```

## Propriétés

### Données

```python
table.columns = [...]       # Liste des colonnes
table.data = [...]          # Liste des données
```

### Comportement

```python
table.selectable = True     # Active la sélection (défaut: True)
table.sortable = True       # Active le tri (défaut: True)
table.striped = True        # Lignes alternées (défaut: True)
```

### Pagination

```python
table.paginated = False     # Active la pagination (défaut: False)
table.rows_per_page = 10    # Lignes par page (défaut: 10)
table.current_page = 1      # Page actuelle (défaut: 1)
```

### État

```python
table.loading = False       # État de chargement (défaut: False)
table.selected_row = -1     # Index de la ligne sélectionnée (-1 = aucune)
```

## Méthodes

### Gestion des données

```python
# Ajouter une ligne
table.add_row({'id': 4, 'name': 'David', 'email': 'david@example.com'})

# Supprimer une ligne
table.remove_row(2)  # Supprime la ligne à l'index 2

# Mettre à jour une ligne
table.update_row(1, {'id': 2, 'name': 'Bob Updated', 'email': 'bob.new@example.com'})
```

### Tri

```python
# Trier par colonne
table.sort_by_column('name', reverse=False)  # Tri croissant
table.sort_by_column('age', reverse=True)    # Tri décroissant
```

### Sélection

```python
# Obtenir les données de la ligne sélectionnée
selected_data = table.get_selected_data()
if selected_data:
    print(f"Sélectionné : {selected_data['name']}")

# Effacer la sélection
table.clear_selection()
```

## Événements

### on_row_select

Déclenché quand une ligne est sélectionnée.

```python
def on_row_select(table, row_index, row_data):
    print(f"Index: {row_index}")
    print(f"Données: {row_data}")

table.bind(on_row_select=on_row_select)
```

### on_column_sort

Déclenché quand un en-tête est cliqué pour trier.

```python
def on_column_sort(table, column_key):
    print(f"Colonne: {column_key}")
    print(f"Ordre: {'décroissant' if table._sort_reverse else 'croissant'}")

table.bind(on_column_sort=on_column_sort)
```

### on_page_change

Déclenché quand la page change (pagination activée).

```python
def on_page_change(table, page):
    print(f"Page: {page}")
    total = table._get_total_pages()
    print(f"Total pages: {total}")

table.bind(on_page_change=on_page_change)
```

## Exemples avancés

### 1. Tableau avec actions

```python
from kivyui.widgets import UButton

# Créer le tableau
table = UDataTable(columns=columns, data=data)

# Boutons d'action
actions = BoxLayout(size_hint_y=None, height=50, spacing=10)

btn_add = UButton(text='Ajouter', color='green')
btn_add.bind(on_release=lambda x: add_row())
actions.add_widget(btn_add)

btn_delete = UButton(text='Supprimer', color='red')
btn_delete.bind(on_release=lambda x: delete_selected())
actions.add_widget(btn_delete)

# Fonctions
def add_row():
    new_row = {'id': len(table.data) + 1, 'name': 'Nouveau', 'email': 'new@example.com'}
    table.add_row(new_row)

def delete_selected():
    if table.selected_row >= 0:
        table.remove_row(table.selected_row)
```

### 2. Chargement asynchrone

```python
import requests
from kivy.clock import Clock

def load_users():
    table.loading = True

    def fetch(dt):
        try:
            # Appel API (exemple)
            response = requests.get('https://api.example.com/users')
            users = response.json()

            # Mettre à jour le tableau
            table.data = users
        except Exception as e:
            print(f"Erreur: {e}")
        finally:
            table.loading = False

    # Exécuter après 0.1s pour laisser l'UI se mettre à jour
    Clock.schedule_once(fetch, 0.1)

# Charger au démarrage
Clock.schedule_once(lambda dt: load_users(), 0.5)
```

### 3. Filtrage personnalisé

```python
from kivyui.widgets import UTextInput

# Champ de recherche
search = UTextInput(
    hint_text='Rechercher...',
    size_hint_y=None,
    height=40
)

# Données complètes
all_data = [...]

# Fonction de filtrage
def filter_data(instance, value):
    if not value:
        table.data = all_data
    else:
        filtered = [
            row for row in all_data
            if value.lower() in row['name'].lower()
            or value.lower() in row['email'].lower()
        ]
        table.data = filtered

search.bind(text=filter_data)
```

### 4. Export CSV

```python
import csv

def export_to_csv():
    with open('export.csv', 'w', newline='', encoding='utf-8') as f:
        if not table.data:
            return

        # En-têtes
        fieldnames = [col['key'] for col in table.columns]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        # Données
        writer.writerows(table.data)

    print("Export terminé : export.csv")

btn_export = UButton(text='Export CSV', color='blue')
btn_export.bind(on_release=lambda x: export_to_csv())
```

## Astuces et bonnes pratiques

### 1. Performance avec grands datasets

```python
# ✅ Bon - Utiliser la pagination
table = UDataTable(
    data=large_data,
    paginated=True,
    rows_per_page=20
)

# ❌ Mauvais - Afficher toutes les lignes
table = UDataTable(data=large_data)  # Lent si > 100 lignes
```

### 2. Mise à jour des données

```python
# ✅ Bon - Créer une nouvelle liste
data_copy = list(table.data)
data_copy.append(new_row)
table.data = data_copy

# ❌ Mauvais - Modifier en place (pas de trigger)
table.data.append(new_row)  # Ne met pas à jour l'affichage
```

### 3. Gestion du tri

```python
# ✅ Bon - Laisser le widget gérer
table.bind(on_column_sort=lambda t, k: print(f'Trié par {k}'))

# ❌ Mauvais - Gérer manuellement (inutile)
def on_sort(table, key):
    table.sort_by_column(key, reverse)  # Déjà fait automatiquement
```

### 4. Loading state

```python
# ✅ Bon - Toujours désactiver le loading
try:
    table.loading = True
    # ... opération ...
finally:
    table.loading = False

# ❌ Mauvais - Oublier de désactiver
table.loading = True
# ... opération ...
# Oups, loading reste actif !
```

## Dépannage

### Le tableau ne s'affiche pas

```python
# Vérifier que height est défini
table = UDataTable(
    columns=columns,
    data=data,
    size_hint_y=None,
    height=300  # ← Important !
)
```

### Les données ne se mettent pas à jour

```python
# Créer une nouvelle liste au lieu de modifier en place
data_copy = list(table.data)
data_copy.append(new_row)
table.data = data_copy  # Trigger le binding
```

### Le tri ne fonctionne pas

```python
# Vérifier que sortable est True
table.sortable = True

# Vérifier que les données sont comparables
# (même type pour chaque colonne)
```

### La pagination ne s'affiche pas

```python
# Vérifier que paginated est True
table.paginated = True

# Vérifier qu'il y a assez de données
# (plus que rows_per_page)
```

## Ressources

### Fichiers de test

- `test_datatable_nuxtui.py` - Test complet avec toutes les fonctionnalités
- `test_datatable_improved.py` - Test des améliorations de base
- `main.py` - Démo intégrée

### Documentation

- `UDATATABLE_NUXTUI_IMPROVEMENTS.md` - Améliorations style NuxtUI
- `UDATATABLE_FINAL_SUMMARY.md` - Résumé complet
- `UDATATABLE_QUICK_START.md` - Ce guide

### Lancer les exemples

```bash
# Test complet
python test_datatable_nuxtui.py

# Démo principale
python main.py
```

## Support

Pour toute question ou problème :

1. Consultez la documentation complète
2. Vérifiez les exemples de test
3. Ouvrez une issue sur GitHub

---

**Bon développement avec UDataTable ! 🚀**
