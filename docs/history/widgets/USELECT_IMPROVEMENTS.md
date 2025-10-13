# USelect - Améliorations inspirées de NuxtUI

## 🎯 Vue d'ensemble

Le widget `USelect` a été complètement amélioré pour offrir une expérience moderne et riche en fonctionnalités, inspirée du composant Select de NuxtUI.

## ✨ Nouvelles fonctionnalités

### 1. **Variants** 🎨

Quatre variants disponibles pour différents styles visuels:

```python
# Outline (default) - Bordure visible
USelect(variant='outline', color='blue')

# Soft - Fond coloré subtil
USelect(variant='soft', color='green')

# Ghost - Transparent, visible au hover
USelect(variant='ghost', color='purple')

# None - Minimal, sans bordure ni fond
USelect(variant='none', color='cyan')
```

### 2. **Icônes Lucide** 🎭

Support complet des icônes Lucide avec plusieurs options:

```python
# Leading icon (à gauche)
USelect(leading_icon='search', options=options)

# Placeholder icon (visible quand rien n'est sélectionné)
USelect(placeholder_icon='filter', options=options)

# Options avec icônes
options = [
    {"text": "Home", "value": "home", "icon": "home"},
    {"text": "Settings", "value": "settings", "icon": "settings"},
    {"text": "User", "value": "user", "icon": "user"}
]
USelect(options=options)

# Custom trailing icon (par défaut: chevron-down)
USelect(trailing_icon='chevron-down', options=options)
```

### 3. **Animations** 🎬

Animations fluides pour une meilleure UX:

- **Rotation du chevron**: Rotation de 180° à l'ouverture du dropdown
- **Loading spinner**: Animation de rotation pour l'état loading
- **Transitions de couleur**: Changements de couleur fluides au hover

```python
# Le chevron s'anime automatiquement
select = USelect(options=options)
# Rotation automatique à l'ouverture/fermeture
```

### 4. **Clearable** ❌

Bouton pour effacer rapidement la sélection:

```python
select = USelect(
    options=options,
    clearable=True,  # Affiche un bouton X quand une valeur est sélectionnée
    color='red'
)
```

### 5. **Loading State** ⏳

État de chargement avec spinner animé:

```python
select = USelect(
    options=options,
    loading=True,  # Affiche un spinner et désactive le select
    color='blue'
)

# Simuler un chargement asynchrone
def load_data():
    select.loading = True
    # ... charger les données ...
    select.options = new_options
    select.loading = False
```

### 6. **Options désactivées** 🚫

Désactiver des options individuellement:

```python
options = [
    {"text": "Enabled", "value": "enabled", "disabled": False},
    {"text": "Disabled", "value": "disabled", "disabled": True},
    {"text": "Also enabled", "value": "enabled2", "disabled": False}
]
select = USelect(options=options)
```

### 7. **Indicateur de sélection** ✓

Icône check pour l'option sélectionnée:

```python
# Automatique - l'option sélectionnée affiche une icône check
select = USelect(options=options)
select.selected_value = "option1"
# L'option "option1" affichera une icône check dans le dropdown
```

### 8. **Tailles prédéfinies** 📏

Trois tailles disponibles:

```python
USelect(size_variant='small')   # height: 32dp, font: 12sp
USelect(size_variant='medium')  # height: 40dp, font: 14sp (default)
USelect(size_variant='large')   # height: 48dp, font: 16sp
```

## 📋 API complète

### Propriétés principales

```python
USelect(
    # Contenu
    selected_value=None,              # Valeur sélectionnée
    placeholder="Sélectionner...",    # Texte placeholder
    options=[],                        # Liste des options

    # Style
    color='blue',                      # Couleur du thème
    variant='outline',                 # outline, soft, ghost, none
    size_variant='medium',             # small, medium, large

    # Icônes
    leading_icon='',                   # Icône à gauche
    trailing_icon='chevron-down',      # Icône à droite
    placeholder_icon='',               # Icône du placeholder

    # Comportement
    disabled=False,                    # Désactiver le select
    loading=False,                     # État de chargement
    clearable=False,                   # Bouton pour effacer

    # Validation
    required=False,                    # Champ requis
    error_message='',                  # Message d'erreur

    # Futures fonctionnalités
    searchable=False,                  # Recherche dans les options
    multiple=False,                    # Sélection multiple
)
```

### Format des options

Plusieurs formats supportés:

```python
# Format simple (string/number)
options = ["Option 1", "Option 2", "Option 3"]

# Format tuple (text, value)
options = [
    ("Option 1", 1),
    ("Option 2", 2),
    ("Option 3", 3)
]

# Format tuple avec icône (text, value, icon)
options = [
    ("Home", "home", "home"),
    ("Settings", "settings", "settings"),
    ("User", "user", "user")
]

# Format tuple complet (text, value, icon, disabled)
options = [
    ("Enabled", "enabled", "check", False),
    ("Disabled", "disabled", "x", True),
]

# Format dict (le plus flexible)
options = [
    {
        "text": "Option 1",
        "value": 1,
        "icon": "star",
        "disabled": False
    },
    {
        "text": "Option 2",
        "value": 2,
        "icon": "heart",
        "disabled": True
    }
]
```

### Méthodes

```python
# Sélectionner une option
select.select_option(value, text)

# Effacer la sélection
select.clear_selection()

# Valider
is_valid = select.validate()

# Définir les options
select.set_options(new_options)

# Obtenir le texte sélectionné
text = select.get_selected_text()
```

### Fonction utilitaire

```python
from kivyui.widgets.uselect import create_select_with_label

# Créer un select avec label et message d'erreur
container, select = create_select_with_label(
    text="Choisir une option",
    options=options,
    required=True,
    color='blue'
)

# Ajouter au layout
layout.add_widget(container)

# Accéder au select
select.selected_value = "value1"
```

## 🎨 Exemples d'utilisation

### Exemple 1: Select simple avec variants

```python
from kivyui.widgets.uselect import USelect

# Outline
select1 = USelect(
    placeholder="Choisir une couleur",
    options=[
        {"text": "Rouge", "value": "red"},
        {"text": "Vert", "value": "green"},
        {"text": "Bleu", "value": "blue"}
    ],
    variant='outline',
    color='blue'
)

# Soft
select2 = USelect(
    placeholder="Choisir une taille",
    options=["S", "M", "L", "XL"],
    variant='soft',
    color='green'
)
```

### Exemple 2: Select avec icônes

```python
countries = [
    {"text": "France", "value": "fr", "icon": "flag"},
    {"text": "USA", "value": "us", "icon": "flag"},
    {"text": "Japan", "value": "jp", "icon": "flag"}
]

select = USelect(
    placeholder="Choisir un pays",
    options=countries,
    leading_icon='globe',
    clearable=True,
    color='cyan'
)
```

### Exemple 3: Select avec validation

```python
from kivyui.widgets.uselect import create_select_with_label

container, select = create_select_with_label(
    text="Catégorie *",
    options=[
        {"text": "Électronique", "value": "electronics"},
        {"text": "Vêtements", "value": "clothing"},
        {"text": "Alimentation", "value": "food"}
    ],
    required=True,
    color='red'
)

# Valider
if select.validate():
    print("Valide:", select.selected_value)
else:
    print("Erreur:", select.error_message)
```

### Exemple 4: Select avec loading

```python
from kivy.clock import Clock

select = USelect(
    placeholder="Chargement...",
    options=[],
    loading=True,
    color='blue'
)

def load_data(dt):
    # Simuler un chargement
    select.options = [
        {"text": "Option 1", "value": 1},
        {"text": "Option 2", "value": 2}
    ]
    select.loading = False
    select.placeholder = "Choisir une option"

Clock.schedule_once(load_data, 2)
```

### Exemple 5: Select avec options désactivées

```python
select = USelect(
    placeholder="Choisir un plan",
    options=[
        {"text": "Gratuit", "value": "free", "icon": "gift"},
        {"text": "Pro", "value": "pro", "icon": "star"},
        {"text": "Enterprise (bientôt)", "value": "enterprise", "icon": "building", "disabled": True}
    ],
    color='violet'
)
```

## 🎯 Comparaison avec NuxtUI

| Fonctionnalité   | NuxtUI | USelect | Notes                      |
| ---------------- | ------ | ------- | -------------------------- |
| Variants         | ✅     | ✅      | outline, soft, ghost, none |
| Icônes           | ✅     | ✅      | Leading, trailing, options |
| Animations       | ✅     | ✅      | Chevron rotation, loading  |
| Clearable        | ✅     | ✅      | Bouton X pour effacer      |
| Loading          | ✅     | ✅      | Spinner animé              |
| Disabled options | ✅     | ✅      | Par option                 |
| Tailles          | ✅     | ✅      | small, medium, large       |
| Validation       | ✅     | ✅      | Required + error message   |
| Searchable       | ✅     | 🔜      | À venir                    |
| Multiple         | ✅     | 🔜      | À venir                    |
| Groupes          | ✅     | ❌      | Pas encore                 |

## 🚀 Prochaines étapes

1. **Searchable**: Ajouter une barre de recherche dans le dropdown
2. **Multiple**: Permettre la sélection multiple avec chips
3. **Groupes**: Organiser les options en groupes
4. **Custom rendering**: Templates personnalisés pour les options
5. **Keyboard navigation**: Navigation au clavier améliorée

## 📝 Notes de migration

Si vous utilisez l'ancien USelect:

```python
# Ancien code
select = USelect(
    options=options,
    color='blue'
)

# Nouveau code (compatible)
select = USelect(
    options=options,
    color='blue',
    variant='outline'  # Nouveau: spécifier le variant
)

# L'ancien code fonctionne toujours!
# Le variant 'outline' est le défaut
```

## 🎨 Personnalisation avancée

### Couleurs personnalisées

Les couleurs sont gérées via le système de couleurs de KivyUI:

```python
# Utiliser une couleur prédéfinie
select = USelect(color='blue', options=options)
select = USelect(color='green', options=options)
select = USelect(color='purple', options=options)

# Les variants adaptent automatiquement les couleurs
select = USelect(color='red', variant='soft', options=options)
```

### Tailles personnalisées

```python
# Utiliser les tailles prédéfinies
select = USelect(size_variant='small', options=options)

# Ou personnaliser manuellement
select = USelect(options=options)
select.select_height = 50
select.font_size = 16
select.radius_value = 10
```

## 🐛 Résolution de problèmes

### Le dropdown ne s'ouvre pas

- Vérifiez que `disabled=False` et `loading=False`
- Assurez-vous que les options ne sont pas vides

### Les icônes ne s'affichent pas

- Vérifiez que le système d'icônes Lucide est bien configuré
- Utilisez des noms d'icônes valides (voir `docs/icons.md`)

### L'animation du chevron ne fonctionne pas

- L'animation est automatique à l'ouverture/fermeture
- Vérifiez que `loading=False` (pas d'animation en mode loading)

## 📚 Ressources

- [Documentation NuxtUI Select](https://ui.nuxt.com/components/select)
- [Lucide Icons](https://lucide.dev/)
- [Test file](test_select_improved.py)
