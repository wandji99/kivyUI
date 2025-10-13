# UCheckbox - Améliorations inspirées de NuxtUI

## 🎯 Vue d'ensemble

Le widget `UCheckbox` a été complètement amélioré pour offrir une expérience moderne et riche en fonctionnalités, inspirée du composant Checkbox de NuxtUI.

## ✨ Nouvelles fonctionnalités

### 1. **Icône Lucide check** ✓

Utilise maintenant une vraie icône Lucide au lieu du caractère Unicode:

```python
# Icône par défaut (check)
checkbox = UCheckbox(checked=True)

# Icône personnalisée
checkbox = UCheckbox(checked=True, check_icon='heart')
checkbox = UCheckbox(checked=True, check_icon='star')
```

### 2. **État indeterminate** ➖

Support de l'état "partiellement coché" (utile pour "select all"):

```python
# État indeterminate
checkbox = UCheckbox(indeterminate=True, color='blue')

# Icône personnalisée pour indeterminate
checkbox = UCheckbox(
    indeterminate=True,
    indeterminate_icon='minus',  # défaut
    color='purple'
)
```

### 3. **Animations fluides** 🎬

Transitions animées pour l'apparition/disparition de l'icône:

```python
# Animation automatique lors du toggle
checkbox = UCheckbox()
checkbox.checked = True  # Fade in animé
checkbox.checked = False  # Fade out animé
```

### 4. **Label cliquable** 👆

Toute la zone (checkbox + label) est maintenant cliquable:

```python
# Le label est automatiquement cliquable
container, checkbox = create_checkbox_with_label(
    text="Click anywhere on this text",
    color='blue'
)
```

### 5. **Description/Help text** 📝

Support pour un texte d'aide sous le label:

```python
container, checkbox = create_checkbox_with_label(
    text="Subscribe to newsletter",
    description="Receive weekly updates about new features",
    color='green'
)
```

### 6. **Validation** ✅

Validation intégrée avec required et error_message:

```python
container, checkbox = create_checkbox_with_label(
    text="I accept the terms",
    required=True,
    color='red'
)

# Valider
if checkbox.validate():
    print("Valid!")
else:
    print(checkbox.error_message)  # "Ce champ est requis"
```

### 7. **Meilleur styling** 🎨

Couleurs et états améliorés:

- Hover effects plus subtils
- Disabled state plus clair
- Transitions de couleur fluides
- Bordures conditionnelles

### 8. **Tailles prédéfinies** 📏

Trois tailles disponibles:

```python
UCheckbox(size_variant='small')   # 16x16
UCheckbox(size_variant='medium')  # 20x20 (default)
UCheckbox(size_variant='large')   # 24x24
```

## 📋 API complète

### Propriétés principales

```python
UCheckbox(
    # État
    checked=False,                    # Coché ou non
    indeterminate=False,              # État partiellement coché

    # Style
    color='blue',                     # Couleur du thème
    size_variant='medium',            # small, medium, large

    # Icônes personnalisables
    check_icon='check',               # Icône quand coché
    indeterminate_icon='minus',       # Icône quand indeterminate

    # Comportement
    disabled=False,                   # Désactiver la checkbox
    value='',                         # Valeur associée

    # Validation
    required=False,                   # Champ requis
    error_message='',                 # Message d'erreur
)
```

### Méthodes

```python
# Toggle l'état
checkbox.on_release()

# Valider
is_valid = checkbox.validate()

# Accéder à l'état
if checkbox.checked:
    print("Checked!")

if checkbox.indeterminate:
    print("Partially checked!")
```

### Fonction utilitaire: create_checkbox_with_label

```python
from kivyui.widgets.ucheckbox import create_checkbox_with_label

# Simple
container, checkbox = create_checkbox_with_label(
    text="Accept terms",
    color='blue'
)

# Avec description
container, checkbox = create_checkbox_with_label(
    text="Enable notifications",
    description="Get notified when someone mentions you",
    color='green',
    checked=True
)

# Avec validation
container, checkbox = create_checkbox_with_label(
    text="I agree",
    required=True,
    color='red'
)

# Ajouter au layout
layout.add_widget(container)
```

### Fonction utilitaire: create_checkbox_group

```python
from kivyui.widgets.ucheckbox import create_checkbox_group

# Créer un groupe
items = [
    "Option 1",
    "Option 2",
    "Option 3"
]

group, checkboxes = create_checkbox_group(items, color='blue')
layout.add_widget(group)

# Avec descriptions
items = [
    {
        "text": "JavaScript",
        "value": "js",
        "description": "The language of the web"
    },
    {
        "text": "Python",
        "value": "py",
        "description": "Simple and powerful"
    }
]

group, checkboxes = create_checkbox_group(items, color='cyan')

# Contrôler le groupe
group.check_all()                    # Tout cocher
group.uncheck_all()                  # Tout décocher
values = group.get_checked_values()  # Obtenir les valeurs cochées
group.set_checked_values(['js', 'py'])  # Cocher des valeurs spécifiques
```

## 🎨 Exemples d'utilisation

### Exemple 1: Checkbox simple

```python
from kivyui.widgets.ucheckbox import UCheckbox

# Basique
checkbox = UCheckbox(color='blue')

# Pré-cochée
checkbox = UCheckbox(checked=True, color='green')

# Avec icône personnalisée
checkbox = UCheckbox(
    checked=True,
    check_icon='heart',
    color='red'
)
```

### Exemple 2: Avec label et description

```python
from kivyui.widgets.ucheckbox import create_checkbox_with_label

container, checkbox = create_checkbox_with_label(
    text="Subscribe to newsletter",
    description="Receive weekly updates about new features and improvements",
    color='blue'
)

layout.add_widget(container)
```

### Exemple 3: Groupe de checkboxes

```python
from kivyui.widgets.ucheckbox import create_checkbox_group

# Définir les options
languages = [
    {"text": "JavaScript", "value": "js"},
    {"text": "Python", "value": "py"},
    {"text": "Rust", "value": "rust"},
    {"text": "Go", "value": "go"}
]

# Créer le groupe
group, checkboxes = create_checkbox_group(
    languages,
    color='purple'
)

layout.add_widget(group)

# Obtenir les valeurs sélectionnées
selected = group.get_checked_values()
print(f"Selected: {selected}")  # ['js', 'py']
```

### Exemple 4: Select All avec indeterminate

```python
from kivyui.widgets.ucheckbox import create_checkbox_with_label

# Checkbox "Select All"
container, select_all = create_checkbox_with_label(
    text="Select all",
    color='blue'
)

# Sub-checkboxes
sub_checkboxes = []
for option in ['Option 1', 'Option 2', 'Option 3']:
    container, cb = create_checkbox_with_label(
        text=option,
        color='blue'
    )
    sub_checkboxes.append(cb)
    layout.add_widget(container)

# Mettre à jour l'état du "Select All"
def update_select_all(*args):
    checked_count = sum(1 for cb in sub_checkboxes if cb.checked)

    if checked_count == 0:
        select_all.checked = False
        select_all.indeterminate = False
    elif checked_count == len(sub_checkboxes):
        select_all.checked = True
        select_all.indeterminate = False
    else:
        select_all.checked = False
        select_all.indeterminate = True  # État partiel!

# Bind les sub-checkboxes
for cb in sub_checkboxes:
    cb.bind(checked=update_select_all)

# Gérer le "Select All"
def on_select_all_change(instance, value):
    if value:
        for cb in sub_checkboxes:
            cb.checked = True
    else:
        if not instance.indeterminate:
            for cb in sub_checkboxes:
                cb.checked = False

select_all.bind(checked=on_select_all_change)
```

### Exemple 5: Validation

```python
from kivyui.widgets.ucheckbox import create_checkbox_with_label

# Checkbox requise
container, terms_checkbox = create_checkbox_with_label(
    text="I accept the terms and conditions",
    description="You must accept to continue",
    required=True,
    color='red'
)

layout.add_widget(container)

# Valider lors de la soumission
def on_submit():
    if terms_checkbox.validate():
        print("Form submitted!")
    else:
        print(f"Error: {terms_checkbox.error_message}")
        # Affiche: "Ce champ est requis"
```

### Exemple 6: Différentes tailles

```python
from kivyui.widgets.ucheckbox import UCheckbox

# Small
small = UCheckbox(checked=True, size_variant='small', color='blue')

# Medium (default)
medium = UCheckbox(checked=True, size_variant='medium', color='green')

# Large
large = UCheckbox(checked=True, size_variant='large', color='purple')
```

### Exemple 7: Différentes couleurs

```python
from kivyui.widgets.ucheckbox import UCheckbox

colors = ['blue', 'green', 'red', 'purple', 'orange', 'cyan', 'violet']

for color in colors:
    checkbox = UCheckbox(checked=True, color=color)
    layout.add_widget(checkbox)
```

## 🎯 Cas d'usage courants

### Formulaire d'inscription

```python
# Terms acceptance
container1, terms_cb = create_checkbox_with_label(
    text="I accept the terms and conditions",
    required=True,
    color='red'
)

# Newsletter
container2, newsletter_cb = create_checkbox_with_label(
    text="Subscribe to newsletter",
    description="Receive updates about new features",
    color='blue'
)

# Privacy
container3, privacy_cb = create_checkbox_with_label(
    text="I have read the privacy policy",
    required=True,
    color='red'
)

layout.add_widget(container1)
layout.add_widget(container2)
layout.add_widget(container3)

# Validation
def validate_form():
    valid = True
    valid &= terms_cb.validate()
    valid &= privacy_cb.validate()
    return valid
```

### Filtres de recherche

```python
# Catégories
categories = [
    {"text": "Electronics", "value": "electronics"},
    {"text": "Clothing", "value": "clothing"},
    {"text": "Books", "value": "books"},
    {"text": "Food", "value": "food"}
]

group, checkboxes = create_checkbox_group(
    categories,
    color='cyan'
)

# Obtenir les filtres actifs
def get_active_filters():
    return group.get_checked_values()
```

### Permissions utilisateur

```python
permissions = [
    {
        "text": "Read",
        "value": "read",
        "description": "View content"
    },
    {
        "text": "Write",
        "value": "write",
        "description": "Create and edit content"
    },
    {
        "text": "Delete",
        "value": "delete",
        "description": "Remove content"
    },
    {
        "text": "Admin",
        "value": "admin",
        "description": "Full access to all features"
    }
]

group, checkboxes = create_checkbox_group(
    permissions,
    color='violet'
)

# Pré-sélectionner certaines permissions
group.set_checked_values(['read', 'write'])
```

## 🎨 Comparaison avec NuxtUI

| Fonctionnalité  | NuxtUI | UCheckbox | Notes                          |
| --------------- | ------ | --------- | ------------------------------ |
| Icône check     | ✅     | ✅        | Lucide icons                   |
| Indeterminate   | ✅     | ✅        | État partiel                   |
| Animations      | ✅     | ✅        | Fade in/out                    |
| Label cliquable | ✅     | ✅        | Toute la zone                  |
| Description     | ✅     | ✅        | Help text                      |
| Validation      | ✅     | ✅        | Required + error               |
| Tailles         | ✅     | ✅        | small, medium, large           |
| Couleurs        | ✅     | ✅        | Système de couleurs            |
| Groupes         | ✅     | ✅        | Gestion multiple               |
| Disabled        | ✅     | ✅        | État désactivé                 |
| Custom icons    | ✅     | ✅        | check_icon, indeterminate_icon |

## 🚀 Comportement du toggle

Le comportement du toggle a été amélioré pour gérer l'état indeterminate:

```python
# État initial: unchecked
checkbox.checked = False
checkbox.indeterminate = False

# Click 1: checked
checkbox.on_release()  # checked=True, indeterminate=False

# Click 2: unchecked
checkbox.on_release()  # checked=False, indeterminate=False

# Si indeterminate
checkbox.indeterminate = True

# Click: checked (indeterminate → checked)
checkbox.on_release()  # checked=True, indeterminate=False

# Click: unchecked
checkbox.on_release()  # checked=False, indeterminate=False
```

## 📝 Notes de migration

Si vous utilisez l'ancien UCheckbox:

```python
# Ancien code
checkbox = UCheckbox(checked=True, color='blue')

# Nouveau code (compatible)
checkbox = UCheckbox(checked=True, color='blue')

# L'ancien code fonctionne toujours!
# Nouvelles fonctionnalités disponibles:
checkbox = UCheckbox(
    checked=True,
    color='blue',
    check_icon='check',  # Nouveau: icône Lucide
    indeterminate=False  # Nouveau: état partiel
)
```

## 🎨 Personnalisation avancée

### Icônes personnalisées

```python
# Icône de check personnalisée
checkbox = UCheckbox(
    checked=True,
    check_icon='heart',  # ❤️
    color='red'
)

# Icône indeterminate personnalisée
checkbox = UCheckbox(
    indeterminate=True,
    indeterminate_icon='circle',  # ⭕
    color='orange'
)
```

### Tailles personnalisées

```python
# Utiliser les tailles prédéfinies
checkbox = UCheckbox(size_variant='large')

# Ou personnaliser manuellement
checkbox = UCheckbox()
checkbox.checkbox_size = 28
checkbox.radius_value = 6
checkbox.border_width = 2.5
```

## 🐛 Résolution de problèmes

### L'icône ne s'affiche pas

- Vérifiez que le système d'icônes Lucide est bien configuré
- Utilisez des noms d'icônes valides (voir `docs/icons.md`)

### L'animation ne fonctionne pas

- L'animation est automatique lors du toggle
- Vérifiez que `icon_opacity` change bien

### Le label n'est pas cliquable

- Utilisez `create_checkbox_with_label()` qui crée un container cliquable
- Le container `UCheckboxContainer` gère automatiquement les clics

### L'état indeterminate ne fonctionne pas

- Assurez-vous que `checked=False` quand `indeterminate=True`
- Les deux états sont mutuellement exclusifs

## 📚 Ressources

- [Documentation NuxtUI Checkbox](https://ui.nuxt.com/components/checkbox)
- [Lucide Icons](https://lucide.dev/)
- [Test file](test_checkbox_improved.py)
