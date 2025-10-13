# 🎨 UDataTable V3 - Utilisation des icônes KivyUI

## ✨ Intégration des icônes Lucide

UDataTable V3 utilise maintenant le système d'icônes intégré de KivyUI (Lucide icons) au lieu d'emojis.

## 📍 Icônes utilisées

### Barre de recherche

```python
# Icône de recherche
Icon('search', size=24, color=(0.7, 0.7, 0.7, 1))

# Icône de fermeture (clear)
Icon('x', size=20, color=(0.7, 0.7, 0.7, 1))
```

### Boutons d'export

```python
# Export CSV
Icon('file', size=16, color=(0.3, 0.7, 0.3, 1))

# Export JSON
Icon('clipboard', size=16, color=(0.3, 0.6, 1, 1))
```

### Actions sur lignes

```python
# Éditer
Icon('pencil', size=18, color=(0.7, 0.7, 0.7, 1))

# Voir
Icon('eye', size=18, color=(0.7, 0.7, 0.7, 1))

# Supprimer
Icon('trash', size=18, color=(0.7, 0.7, 0.7, 1))
```

## 🎯 Configuration des actions

### Avant (avec emojis)

```python
actions = [
    {'icon': '✎', 'name': 'edit', 'callback': edit_fn},
    {'icon': '👁', 'name': 'view', 'callback': view_fn},
    {'icon': '🗑', 'name': 'delete', 'callback': delete_fn}
]
```

### Après (avec icônes KivyUI)

```python
actions = [
    {'icon': 'pencil', 'name': 'edit', 'callback': edit_fn},
    {'icon': 'eye', 'name': 'view', 'callback': view_fn},
    {'icon': 'trash', 'name': 'delete', 'callback': delete_fn}
]
```

## 📚 Icônes disponibles

Voici quelques icônes utiles pour les tableaux de données :

### Actions courantes

- `pencil` - Éditer
- `eye` - Voir/Afficher
- `trash` - Supprimer
- `copy` - Copier
- `download` - Télécharger
- `upload` - Uploader
- `save` - Sauvegarder
- `x` - Fermer/Annuler
- `check` - Valider/Confirmer

### Navigation

- `chevron-left` - Précédent
- `chevron-right` - Suivant
- `chevron-up` - Haut
- `chevron-down` - Bas
- `arrow-left` - Retour
- `arrow-right` - Suivant

### Données

- `file` - Fichier
- `clipboard` - Presse-papier
- `database` - Base de données
- `table` - Tableau
- `list` - Liste

### Recherche et filtres

- `search` - Recherche
- `filter` - Filtre
- `sort-asc` - Tri croissant
- `sort-desc` - Tri décroissant

### Autres

- `settings` - Paramètres
- `more-vertical` - Plus d'options (vertical)
- `more-horizontal` - Plus d'options (horizontal)
- `info` - Information
- `alert-circle` - Alerte
- `help-circle` - Aide

## 💡 Exemples d'utilisation

### Actions personnalisées

```python
actions = [
    {'icon': 'copy', 'name': 'duplicate', 'callback': duplicate_row},
    {'icon': 'download', 'name': 'export', 'callback': export_row},
    {'icon': 'settings', 'name': 'configure', 'callback': configure_row}
]

table = UDataTable(
    columns=columns,
    data=data,
    row_actions=actions
)
```

### Avec tooltips (futur)

```python
actions = [
    {
        'icon': 'pencil',
        'name': 'edit',
        'callback': edit_fn,
        'tooltip': 'Modifier cette ligne'  # Futur
    }
]
```

## 🎨 Personnalisation des couleurs

Les icônes utilisent des couleurs cohérentes avec le thème :

```python
# Couleurs par défaut
search_icon = Icon('search', color=(0.7, 0.7, 0.7, 1))  # Gris
csv_icon = Icon('file', color=(0.3, 0.7, 0.3, 1))      # Vert
json_icon = Icon('clipboard', color=(0.3, 0.6, 1, 1))  # Bleu
action_icon = Icon('pencil', color=(0.7, 0.7, 0.7, 1)) # Gris

# Personnalisation
from kivyui.data.colors import get_color

# Utiliser les couleurs KivyUI
blue_fill = get_color('blue', 'fill')
icon = Icon('search', color=blue_fill)
```

## 🔧 Implémentation technique

### Widget Icon

```python
from kivyui.icons.icon_widget import Icon

# Créer une icône
icon = Icon(
    'search',           # Nom de l'icône
    size=24,           # Taille en pixels
    color=(1, 1, 1, 1) # Couleur RGBA
)

# Propriétés
icon.icon_name = 'eye'
icon.icon_size = 32
icon.icon_color = [0.5, 0.5, 0.5, 1]
```

### Dans UDataTable

```python
# Import dynamique pour éviter dépendances circulaires
from kivyui.icons.icon_widget import Icon

# Créer et ajouter l'icône
icon = Icon('search', size=24, color=(0.7, 0.7, 0.7, 1))
container.add_widget(icon)
```

## ✅ Avantages

### Par rapport aux emojis

- ✅ **Cohérence** : Style uniforme avec KivyUI
- ✅ **Qualité** : Icônes vectorielles nettes
- ✅ **Taille** : Contrôle précis de la taille
- ✅ **Couleur** : Personnalisation facile
- ✅ **Compatibilité** : Fonctionne partout
- ✅ **Professionnalisme** : Look plus professionnel

### Par rapport aux images

- ✅ **Performance** : Pas de chargement d'images
- ✅ **Scalabilité** : Vectoriel, pas de pixelisation
- ✅ **Simplicité** : Juste un nom d'icône
- ✅ **Maintenance** : Pas de fichiers à gérer

## 📝 Notes

### Icônes non trouvées

Si une icône n'existe pas, un `?` est affiché :

```python
Icon('non-existant')  # Affiche '?'
```

### Liste complète

Pour voir toutes les icônes disponibles :

```python
from kivyui.icons.icon_font import IconFont
print(IconFont.ICONS.keys())
```

### Documentation

Voir `docs/icons.md` pour la liste complète des icônes disponibles.

## 🚀 Prochaines améliorations

### V3.1

- [ ] Tooltips sur les icônes d'action
- [ ] Icônes animées au hover
- [ ] Couleurs d'icônes selon l'état

### V4

- [ ] Icônes personnalisées par utilisateur
- [ ] Support d'autres bibliothèques d'icônes
- [ ] Icônes SVG custom

---

**Version** : 3.0.1  
**Date** : 13 octobre 2024  
**Système d'icônes** : Lucide Icons via KivyUI
