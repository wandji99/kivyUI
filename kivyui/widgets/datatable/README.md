# 📊 UDataTable V4 - Module

Architecture modulaire du widget UDataTable.

## 📁 Structure

```
datatable/
├── __init__.py          # Exports publics
├── table.py             # Classe principale UDataTable
├── components.py        # Composants réutilisables
├── keyboard.py          # Support du clavier
├── export.py            # Fonctionnalités d'export
└── README.md            # Ce fichier
```

## 📦 Modules

### `__init__.py`

Exports publics du module :

- `UDataTable` - Classe principale
- Tous les composants (SelectCheckbox, DataTableRow, etc.)

### `table.py` (700 lignes)

Classe principale `UDataTable` avec :

- Gestion des données et du rendu
- Construction du tableau (header, content, footer)
- Recherche et filtrage
- Pagination
- Sélection (simple et multiple)
- Tri des colonnes
- Intégration des mixins (KeyboardSupport, ExportMixin)

### `components.py` (230 lignes)

Composants réutilisables :

- `SelectCheckbox` - Checkbox avec animations
- `DataTableActionButton` - Bouton d'action avec hover
- `DataTableCell` - Cellule de données
- `DataTableHeaderCell` - En-tête cliquable avec tri
- `DataTableRow` - Ligne avec hover et sélection
- `DataTableHeader` - Container d'en-tête
- `PaginationButton` - Bouton de pagination

### `keyboard.py` (140 lignes)

Mixin `KeyboardSupport` pour :

- Navigation au clavier (↑↓, Enter, Space)
- Sélection multiple (Ctrl+A, Escape)
- Pagination (Page Up/Down)
- Navigation rapide (Home, End)
- Activation/désactivation du clavier

### `export.py` (180 lignes)

Mixin `ExportMixin` pour :

- Export CSV vers fichiers
- Export JSON vers fichiers
- Export automatique avec horodatage
- Export de la sélection
- Gestion des erreurs

## 🎯 Usage

### Import

```python
# Import de la classe principale
from kivyui.widgets.datatable import UDataTable

# Import des composants (si nécessaire)
from kivyui.widgets.datatable import (
    SelectCheckbox,
    DataTableRow,
    PaginationButton,
)
```

### Utilisation basique

```python
table = UDataTable(
    columns=[
        {'key': 'id', 'title': 'ID', 'width': 60},
        {'key': 'name', 'title': 'Nom', 'width': 150},
    ],
    data=[
        {'id': 1, 'name': 'Alice'},
        {'id': 2, 'name': 'Bob'},
    ],
    keyboard_navigation=True,  # V4
    exportable=True,           # V4
)
```

## 🔧 Développement

### Ajouter une fonctionnalité

1. **Composant UI** → `components.py`
2. **Logique métier** → `table.py`
3. **Fonctionnalité transverse** → Créer un nouveau mixin

### Exemple : Ajouter un mixin

```python
# datatable/my_feature.py
class MyFeatureMixin:
    def my_method(self):
        pass

# datatable/table.py
from .my_feature import MyFeatureMixin

class UDataTable(KeyboardSupport, ExportMixin, MyFeatureMixin, BoxLayout):
    pass
```

## 🧪 Tests

```bash
# Test complet V4
python tests/test_udatatable_v4.py

# Ou avec les scripts
./run_test_v4.sh  # Linux/Mac
run_test_v4.bat   # Windows
```

## 📚 Documentation

- [Documentation complète](../../../UDATATABLE_V4_COMPLETE.md)
- [Résumé des améliorations](../../../UDATATABLE_V4_SUMMARY.md)
- [Documentation V3](../../../docs/UDATATABLE_V3.md)

## 🔄 Historique

- **V4** (2024-10-15) : Architecture modulaire, clavier, export fichiers
- **V3** (2024-10-13) : Recherche, multi-sélection, actions, formatters
- **V2** (2025-01-10) : Pagination, loading, animations
- **V1** (2024) : Version initiale

## 🤝 Contribution

Pour contribuer à UDataTable :

1. Respecter la structure modulaire
2. Ajouter des docstrings complètes
3. Tester les nouvelles fonctionnalités
4. Maintenir la rétrocompatibilité

## 📝 Notes

- Tous les modules utilisent les imports relatifs
- Les mixins sont appliqués dans l'ordre : KeyboardSupport, ExportMixin, BoxLayout
- Le fichier KV est défini dans `table.py`
- Les composants sont indépendants et réutilisables

---

**Version** : 4.0.0  
**Maintenabilité** : ⭐⭐⭐⭐⭐
