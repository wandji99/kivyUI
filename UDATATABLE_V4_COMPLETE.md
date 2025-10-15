# 📊 UDataTable V4 - Documentation complète

## 🎉 Nouveautés V4

### Architecture modulaire

Le code a été réorganisé en modules séparés pour une meilleure maintenabilité :

```
kivyui/widgets/datatable/
├── __init__.py          # Exports publics
├── table.py             # Classe principale UDataTable
├── components.py        # Composants réutilisables
├── keyboard.py          # Support du clavier
└── export.py            # Fonctionnalités d'export
```

### Support du clavier ⌨️

Navigation complète au clavier pour l'accessibilité :

**Touches supportées :**

- `↑` / `↓` : Naviguer entre les lignes
- `Enter` / `Space` : Sélectionner la ligne courante
- `Ctrl+A` : Sélectionner toutes les lignes (si multi_select)
- `Escape` : Désélectionner tout
- `Page Up` / `Page Down` : Changer de page (si paginated)
- `Home` : Aller à la première ligne
- `End` : Aller à la dernière ligne

**Activation :**

```python
table = UDataTable(
    columns=columns,
    data=data,
    keyboard_navigation=True  # Activé par défaut
)

# Contrôle programmatique
table.enable_keyboard()   # Activer
table.disable_keyboard()  # Désactiver
```

### Export vers fichiers 💾

Export amélioré avec sauvegarde dans des fichiers :

**Export manuel :**

```python
# Export CSV vers un fichier
table.export_to_csv('exports/data.csv')

# Export JSON vers un fichier
table.export_to_json('exports/data.json')

# Export sans fichier (retourne le contenu)
csv_content = table.export_to_csv()
json_content = table.export_to_json()
```

**Export automatique avec horodatage :**

```python
# Crée automatiquement exports/datatable_export_20241015_143022.csv
table.auto_export_csv()

# Crée automatiquement exports/datatable_export_20241015_143022.json
table.auto_export_json()

# Personnaliser le dossier
table.auto_export_csv(directory='mes_exports')
```

**Export de la sélection :**

```python
# Exporter uniquement les lignes sélectionnées
table.export_selected_to_csv('exports/selection.csv')
table.export_selected_to_json('exports/selection.json')
```

### Gestion d'erreurs améliorée 🛡️

**Formatters :**

```python
def format_date(value):
    # Si erreur, affiche la valeur brute
    try:
        return datetime.strptime(value, '%Y-%m-%d').strftime('%d/%m/%Y')
    except:
        return value

table.set_column_formatter('date', format_date)
```

Les erreurs sont maintenant loggées avec des messages informatifs :

```
Warning: Formatter error for column 'salary': division by zero
Warning: Sort error for column 'date': '<' not supported between instances of 'str' and 'int'
Error in action callback 'delete': list index out of range
```

### Documentation inline complète 📚

Toutes les méthodes ont maintenant des docstrings détaillées :

```python
def _apply_search(self):
    """Applique le filtre de recherche sur les données

    Recherche par substring (case-insensitive) dans les colonnes
    spécifiées par search_columns, ou toutes les colonnes si vide.

    Met à jour _filtered_data avec les résultats.
    Réinitialise à la page 1 si pagination active.

    Returns:
        None (modifie _filtered_data en place)
    """
```

## 📖 API complète

### Propriétés

**Propriétés de base (V1/V2) :**

```python
columns = ListProperty([])          # Configuration des colonnes
data = ListProperty([])             # Données du tableau
selectable = BooleanProperty(True)  # Sélection de lignes
sortable = BooleanProperty(True)    # Tri par colonnes
striped = BooleanProperty(True)     # Lignes alternées
paginated = BooleanProperty(False)  # Pagination
rows_per_page = NumericProperty(10) # Lignes par page
loading = BooleanProperty(False)    # État de chargement
selected_row = NumericProperty(-1)  # Index de la ligne sélectionnée
```

**Propriétés V3 :**

```python
searchable = BooleanProperty(False)
search_placeholder = StringProperty('Rechercher...')
search_columns = ListProperty([])
search_query = StringProperty('')
multi_select = BooleanProperty(False)
selected_rows = ListProperty([])
row_actions = ListProperty([])
column_formatters = DictProperty({})
exportable = BooleanProperty(False)
show_footer = BooleanProperty(True)
```

**Propriétés V4 :**

```python
keyboard_navigation = BooleanProperty(True)  # Support du clavier
```

### Méthodes publiques

**Manipulation des données :**

```python
add_row(row_data)                    # Ajouter une ligne
remove_row(index)                    # Supprimer une ligne
update_row(index, row_data)          # Mettre à jour une ligne
```

**Sélection :**

```python
select_all()                         # Sélectionner tout
deselect_all()                       # Désélectionner tout
clear_selection()                    # Effacer la sélection
get_selected_data()                  # Données de la ligne sélectionnée
get_selected_rows()                  # Données des lignes sélectionnées
```

**Recherche :**

```python
search(query)                        # Lancer une recherche
clear_search()                       # Effacer la recherche
```

**Tri :**

```python
sort_by_column(column_key, reverse)  # Trier par colonne
```

**Formatters :**

```python
set_column_formatter(column_key, fn) # Définir un formatter
```

**Export (V4) :**

```python
# Export basique
export_to_csv(filepath=None)
export_to_json(filepath=None, indent=2)

# Export automatique
auto_export_csv(directory='exports')
auto_export_json(directory='exports')

# Export de la sélection
export_selected_to_csv(filepath=None)
export_selected_to_json(filepath=None, indent=2)
```

**Clavier (V4) :**

```python
enable_keyboard()                    # Activer le support clavier
disable_keyboard()                   # Désactiver le support clavier
```

### Événements

```python
on_row_select(row_index, row_data)
on_column_sort(column_key)
on_page_change(page)
on_search(query)
on_multi_select(selected_rows)
on_row_action(action_name, row_data, row_index)
```

## 🎯 Exemples d'utilisation

### Exemple complet

```python
from kivyui.widgets import UDataTable

# Données
data = [
    {'id': 1, 'name': 'Alice', 'email': 'alice@example.com', 'salary': 75000},
    {'id': 2, 'name': 'Bob', 'email': 'bob@example.com', 'salary': 55000},
]

# Colonnes
columns = [
    {'key': 'id', 'title': 'ID', 'width': 60, 'align': 'center'},
    {'key': 'name', 'title': 'Nom', 'width': 150},
    {'key': 'email', 'title': 'Email', 'width': 200},
    {'key': 'salary', 'title': 'Salaire', 'width': 120, 'align': 'right'},
]

# Formatter
def format_salary(value):
    return f"{value:,.0f} €".replace(",", " ")

# Actions
def on_edit(row_data, row_index):
    print(f"Éditer: {row_data['name']}")

row_actions = [
    {'icon': 'pencil', 'name': 'edit', 'callback': on_edit},
]

# Créer le tableau
table = UDataTable(
    columns=columns,
    data=data,
    selectable=True,
    sortable=True,
    striped=True,
    paginated=True,
    rows_per_page=10,
    searchable=True,
    multi_select=True,
    row_actions=row_actions,
    exportable=True,
    keyboard_navigation=True,  # V4
)

# Appliquer le formatter
table.set_column_formatter('salary', format_salary)

# Événements
table.bind(on_row_select=lambda t, idx, data: print(f"Sélectionné: {data['name']}"))
```

### Export automatique

```python
# Export avec horodatage
table.auto_export_csv()  # exports/datatable_export_20241015_143022.csv

# Export de la sélection
if table.selected_rows:
    table.export_selected_to_csv('ma_selection.csv')
```

### Navigation clavier

```python
# Le clavier est activé par défaut
table = UDataTable(
    columns=columns,
    data=data,
    keyboard_navigation=True
)

# Désactiver temporairement
table.disable_keyboard()

# Réactiver
table.enable_keyboard()
```

## 🔄 Migration depuis V3

### Changements

**Imports :**

```python
# Avant (V3)
from kivyui.widgets.udatatable import UDataTable

# Après (V4) - Fonctionne toujours !
from kivyui.widgets import UDataTable
```

**Export :**

```python
# Avant (V3) - Affichait dans la console
table.export_to_csv()

# Après (V4) - Sauvegarde dans un fichier
table.export_to_csv('exports/data.csv')

# Ou utiliser l'export automatique
table.auto_export_csv()
```

### Rétrocompatibilité

✅ **V4 est 100% rétrocompatible avec V3**

Tout le code V3 fonctionne sans modification. Les nouvelles fonctionnalités sont optionnelles.

## 📊 Comparaison des versions

| Fonctionnalité             | V1  | V2  | V3  | V4  |
| -------------------------- | --- | --- | --- | --- |
| Colonnes configurables     | ✅  | ✅  | ✅  | ✅  |
| Tri par colonnes           | ✅  | ✅  | ✅  | ✅  |
| Pagination                 | ❌  | ✅  | ✅  | ✅  |
| Sélection simple           | ✅  | ✅  | ✅  | ✅  |
| Loading state              | ❌  | ✅  | ✅  | ✅  |
| Recherche/filtrage         | ❌  | ❌  | ✅  | ✅  |
| Multi-sélection            | ❌  | ❌  | ✅  | ✅  |
| Actions par ligne          | ❌  | ❌  | ✅  | ✅  |
| Formatters                 | ❌  | ❌  | ✅  | ✅  |
| Export console             | ❌  | ❌  | ✅  | ✅  |
| **Architecture modulaire** | ❌  | ❌  | ❌  | ✅  |
| **Support clavier**        | ❌  | ❌  | ❌  | ✅  |
| **Export vers fichiers**   | ❌  | ❌  | ❌  | ✅  |
| **Gestion d'erreurs**      | ⚠️  | ⚠️  | ⚠️  | ✅  |
| **Documentation inline**   | ⚠️  | ⚠️  | ⚠️  | ✅  |

## 🏗️ Architecture V4

### Structure des fichiers

```
kivyui/widgets/datatable/
├── __init__.py          # 25 lignes  - Exports publics
├── components.py        # 230 lignes - Composants UI
├── keyboard.py          # 140 lignes - Support clavier
├── export.py            # 180 lignes - Export de données
└── table.py             # 700 lignes - Classe principale
                         ─────────────
                         Total: 1275 lignes (comme V3)
```

### Avantages de la modularisation

✅ **Maintenabilité** : Code organisé par fonctionnalité  
✅ **Testabilité** : Chaque module peut être testé indépendamment  
✅ **Réutilisabilité** : Les composants peuvent être utilisés ailleurs  
✅ **Lisibilité** : Fichiers plus courts et focalisés  
✅ **Évolutivité** : Facile d'ajouter de nouvelles fonctionnalités

## 🧪 Tests

### Lancer le test

```bash
# Linux/Mac
./run_test_v4.sh

# Windows
run_test_v4.bat

# Ou directement
python tests/test_udatatable_v4.py
```

### Fonctionnalités testées

- ✅ Toutes les fonctionnalités V3
- ✅ Navigation au clavier
- ✅ Export vers fichiers
- ✅ Export de la sélection
- ✅ Gestion d'erreurs

## 🚀 Prochaines étapes (V5 ?)

### Fonctionnalités potentielles

- [ ] Colonnes redimensionnables (drag)
- [ ] Colonnes réordonnables (drag & drop)
- [ ] Filtres avancés par colonne
- [ ] Groupement de lignes
- [ ] Lignes extensibles (expand/collapse)
- [ ] Édition inline
- [ ] Sticky header/columns
- [ ] Virtualisation (RecycleView) pour grandes listes
- [ ] Export Excel/PDF
- [ ] Thèmes personnalisables
- [ ] Internationalisation (i18n)

## 📝 Notes de version

**Version** : 4.0.0  
**Date** : 15 octobre 2024  
**Compatibilité** : Python 3.10+, Kivy 2.3+  
**Rétrocompatibilité** : 100% avec V3

## 🙏 Remerciements

- Inspiré par [NuxtUI Table](https://ui.nuxt.com/components/table)
- Icônes [Lucide](https://lucide.dev/)
- Palette de couleurs [Tailwind CSS](https://tailwindcss.com/)

---

**Fait avec ❤️ pour la communauté Kivy**
