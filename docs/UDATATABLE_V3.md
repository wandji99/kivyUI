# 📊 UDataTable V3 - Documentation complète

Version 3 du widget UDataTable, inspirée du composant Table de NuxtUI.

## 🆕 Nouveautés V3

### 1. Recherche et filtrage

- Barre de recherche intégrée
- Filtrage en temps réel
- Recherche multi-colonnes
- Indicateur de résultats

### 2. Multi-sélection

- Checkboxes par ligne
- Select all / Deselect all
- Compteur de sélection
- API pour récupérer les sélections

### 3. Actions sur lignes

- Boutons d'action personnalisables
- Callbacks par action
- Icônes personnalisées

### 4. Formatters de données

- Formatage personnalisé par colonne
- Support des dates, nombres, etc.
- Fonctions de transformation

### 5. Export de données

- Export CSV
- Export JSON
- Données filtrées exportées

## 📖 Propriétés

### Propriétés de base (V1/V2)

```python
columns = ListProperty([])          # Configuration des colonnes
data = ListProperty([])             # Données du tableau
selectable = BooleanProperty(True)  # Sélection de lignes
sortable = BooleanProperty(True)    # Tri par colonnes
striped = BooleanProperty(True)     # Lignes alternées
paginated = BooleanProperty(False)  # Pagination
rows_per_page = NumericProperty(10) # Lignes par page
loading = BooleanProperty(False)    # État de chargement
```

### Nouvelles propriétés V3

```python
# Recherche
searchable = BooleanProperty(False)
search_placeholder = StringProperty('Rechercher...')
search_columns = ListProperty([])  # [] = toutes les colonnes
search_query = StringProperty('')

# Multi-sélection
multi_select = BooleanProperty(False)
selected_rows = ListProperty([])

# Actions
row_actions = ListProperty([])
# Format: [{'icon': '✎', 'name': 'edit', 'callback': fn}]

# Formatters
column_formatters = DictProperty({})
# Format: {'column_key': formatter_function}

# Export
exportable = BooleanProperty(False)

# Footer
show_footer = BooleanProperty(True)
```

## 🎯 Configuration des colonnes

```python
columns = [
    {
        'key': 'id',           # Clé dans les données (requis)
        'title': 'ID',         # Titre affiché (requis)
        'width': 60,           # Largeur en pixels
        'align': 'center'      # Alignement: 'left', 'center', 'right'
    },
    {
        'key': 'name',
        'title': 'Nom',
        'width': 150,
        'align': 'left'
    }
]
```

## 🔍 Recherche

### Activer la recherche

```python
table = UDataTable(
    columns=columns,
    data=data,
    searchable=True,
    search_placeholder='Rechercher...',
    search_columns=['name', 'email']  # Colonnes à rechercher
)
```

### Recherche programmatique

```python
# Lancer une recherche
table.search('alice')

# Effacer la recherche
table.clear_search()

# Écouter les recherches
table.bind(on_search=lambda t, q: print(f'Recherche: {q}'))
```

## ✅ Multi-sélection

### Activer la multi-sélection

```python
table = UDataTable(
    columns=columns,
    data=data,
    multi_select=True
)
```

### API de sélection

```python
# Sélectionner toutes les lignes
table.select_all()

# Désélectionner toutes les lignes
table.deselect_all()

# Récupérer les lignes sélectionnées
selected = table.get_selected_rows()
# Retourne: [{'id': 1, 'name': 'Alice'}, ...]

# Écouter les sélections
table.bind(on_multi_select=lambda t, rows: print(f'{len(rows)} sélectionnées'))
```

## ⚡ Actions sur lignes

### Définir des actions

```python
def edit_row(row_data, row_index):
    print(f'Éditer: {row_data["name"]}')

def delete_row(row_data, row_index):
    print(f'Supprimer: {row_data["name"]}')

actions = [
    {
        'icon': '✎',
        'name': 'edit',
        'callback': edit_row
    },
    {
        'icon': '🗑',
        'name': 'delete',
        'callback': delete_row
    }
]

table = UDataTable(
    columns=columns,
    data=data,
    row_actions=actions
)
```

### Écouter les actions

```python
def on_action(table, action_name, row_data, row_index):
    print(f'Action: {action_name} sur ligne {row_index}')

table.bind(on_row_action=on_action)
```

## 🎨 Formatters de données

### Définir des formatters

```python
from datetime import datetime

formatters = {
    # Formater les nombres
    'price': lambda x: f'{x:,.2f} €'.replace(',', ' '),

    # Formater les dates
    'date': lambda x: datetime.strptime(x, '%Y-%m-%d').strftime('%d/%m/%Y'),

    # Formater les statuts
    'status': lambda x: f'✓ {x}' if x == 'Actif' else f'✗ {x}',

    # Formater les pourcentages
    'progress': lambda x: f'{x}%'
}

table = UDataTable(
    columns=columns,
    data=data,
    column_formatters=formatters
)
```

### Ajouter un formatter dynamiquement

```python
table.set_column_formatter('salary', lambda x: f'{x:,.0f} €')
```

## 📤 Export de données

### Activer l'export

```python
table = UDataTable(
    columns=columns,
    data=data,
    exportable=True
)
```

### Exporter programmatiquement

```python
# Export CSV
csv_content = table.export_to_csv()
# Retourne le contenu CSV sous forme de string

# Export JSON
json_content = table.export_to_json()
# Retourne le contenu JSON sous forme de string
```

## 📋 Exemple complet

```python
from kivy.app import App
from kivyui.widgets import UDataTable
from datetime import datetime

class MyApp(App):
    def build(self):
        # Données
        data = [
            {'id': 1, 'name': 'Alice', 'email': 'alice@example.com',
             'salary': 75000, 'date': '2024-01-15', 'status': 'Actif'},
            {'id': 2, 'name': 'Bob', 'email': 'bob@example.com',
             'salary': 55000, 'date': '2024-02-20', 'status': 'Inactif'},
        ]

        # Colonnes
        columns = [
            {'key': 'id', 'title': 'ID', 'width': 60, 'align': 'center'},
            {'key': 'name', 'title': 'Nom', 'width': 150},
            {'key': 'email', 'title': 'Email', 'width': 200},
            {'key': 'salary', 'title': 'Salaire', 'width': 120, 'align': 'right'},
            {'key': 'date', 'title': 'Date', 'width': 120, 'align': 'center'},
            {'key': 'status', 'title': 'Statut', 'width': 100, 'align': 'center'},
        ]

        # Formatters
        formatters = {
            'salary': lambda x: f'{x:,.0f} €'.replace(',', ' '),
            'date': lambda x: datetime.strptime(x, '%Y-%m-%d').strftime('%d/%m/%Y'),
            'status': lambda x: f'✓ {x}' if x == 'Actif' else f'✗ {x}'
        }

        # Actions
        actions = [
            {'icon': '✎', 'name': 'edit', 'callback': self.edit_row},
            {'icon': '🗑', 'name': 'delete', 'callback': self.delete_row}
        ]

        # Créer le tableau
        table = UDataTable(
            columns=columns,
            data=data,

            # Fonctionnalités de base
            selectable=True,
            sortable=True,
            striped=True,
            paginated=True,
            rows_per_page=10,

            # Nouvelles fonctionnalités V3
            searchable=True,
            search_placeholder='Rechercher...',
            search_columns=['name', 'email'],

            multi_select=True,
            row_actions=actions,
            column_formatters=formatters,
            exportable=True
        )

        # Événements
        table.bind(on_search=self.on_search)
        table.bind(on_multi_select=self.on_multi_select)
        table.bind(on_row_action=self.on_row_action)

        return table

    def edit_row(self, row_data, row_index):
        print(f'Éditer: {row_data["name"]}')

    def delete_row(self, row_data, row_index):
        print(f'Supprimer: {row_data["name"]}')

    def on_search(self, table, query):
        print(f'Recherche: {query}')

    def on_multi_select(self, table, selected_rows):
        print(f'{len(selected_rows)} lignes sélectionnées')

    def on_row_action(self, table, action_name, row_data, row_index):
        print(f'Action: {action_name}')

MyApp().run()
```

## 🎯 Événements

### Liste des événements

```python
# Sélection simple
on_row_select(row_index, row_data)

# Tri
on_column_sort(column_key)

# Pagination
on_page_change(page)

# Recherche (V3)
on_search(query)

# Multi-sélection (V3)
on_multi_select(selected_rows)

# Actions (V3)
on_row_action(action_name, row_data, row_index)
```

## 💡 Astuces

### 1. Recherche sur colonnes spécifiques

```python
# Rechercher seulement dans nom et email
table.search_columns = ['name', 'email']
```

### 2. Formatters conditionnels

```python
def format_status(value):
    if value == 'Actif':
        return f'✓ {value}'
    elif value == 'Inactif':
        return f'✗ {value}'
    else:
        return f'⚠ {value}'

formatters = {'status': format_status}
```

### 3. Actions conditionnelles

```python
def get_actions_for_row(row_data):
    actions = [
        {'icon': '👁', 'name': 'view', 'callback': view_row}
    ]

    # Ajouter "edit" seulement si actif
    if row_data['status'] == 'Actif':
        actions.append({'icon': '✎', 'name': 'edit', 'callback': edit_row})

    return actions
```

### 4. Export avec nom de fichier

```python
def export_csv_to_file():
    csv_content = table.export_to_csv()
    with open('export.csv', 'w', encoding='utf-8') as f:
        f.write(csv_content)
    print('Exporté vers export.csv')
```

## 🔄 Migration depuis V2

### Changements compatibles

Toutes les fonctionnalités V2 sont conservées. Vous pouvez utiliser V3 comme V2.

### Nouvelles fonctionnalités optionnelles

```python
# V2 (toujours fonctionnel)
table = UDataTable(
    columns=columns,
    data=data,
    selectable=True,
    sortable=True,
    paginated=True
)

# V3 (avec nouvelles fonctionnalités)
table = UDataTable(
    columns=columns,
    data=data,
    selectable=True,
    sortable=True,
    paginated=True,

    # Nouvelles options
    searchable=True,
    multi_select=True,
    exportable=True
)
```

## 📊 Performance

### Recommandations

- **< 100 lignes** : Toutes les fonctionnalités sans problème
- **100-500 lignes** : Utiliser la pagination
- **500-1000 lignes** : Pagination + recherche côté serveur recommandée
- **> 1000 lignes** : Virtualisation nécessaire (future V4)

### Optimisations

```python
# Désactiver les fonctionnalités non utilisées
table = UDataTable(
    columns=columns,
    data=data,
    searchable=False,      # Si pas besoin de recherche
    multi_select=False,    # Si pas besoin de multi-sélection
    row_actions=[],        # Si pas d'actions
    striped=False,         # Légèrement plus rapide
    show_footer=False      # Si pas besoin du footer
)
```

## 🐛 Dépannage

### La recherche ne fonctionne pas

```python
# Vérifier que searchable est True
table.searchable = True

# Vérifier les colonnes de recherche
table.search_columns = ['name', 'email']  # ou [] pour toutes
```

### Les actions ne s'affichent pas

```python
# Vérifier le format des actions
actions = [
    {
        'icon': '✎',           # Requis
        'name': 'edit',        # Requis
        'callback': edit_fn    # Requis
    }
]
```

### Les formatters ne s'appliquent pas

```python
# Vérifier que la clé correspond à une colonne
formatters = {
    'salary': lambda x: f'{x} €'  # 'salary' doit être dans columns
}
```

## 🚀 Prochaines versions

### V4 (planifié)

- Virtualisation (RecycleView) pour grandes données
- Colonnes redimensionnables
- Drag & drop pour réorganiser
- Groupement de lignes
- Colonnes sticky (fixes)

---

**Version** : 3.0  
**Date** : Octobre 2024  
**Compatibilité** : Rétrocompatible avec V2
