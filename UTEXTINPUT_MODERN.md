# UTextInput - Modernisation complète inspirée de NuxtUI

## 🎯 Vue d'ensemble

Le widget `UTextInput` a été complètement modernisé pour offrir une expérience riche en fonctionnalités, inspirée du composant Input de NuxtUI.

## ✨ Nouvelles fonctionnalités

### 1. **Icônes Lucide** 🎭

Utilise maintenant les icônes Lucide au lieu des icônes Material:

```python
# Leading icon
input = UTextInput(
    hint_text="Search...",
    leading_icon='search',
    color='blue'
)

# Trailing icon
input = UTextInput(
    hint_text="Email",
    trailing_icon='mail',
    color='cyan'
)

# Both icons
input = UTextInput(
    hint_text="Username",
    leading_icon='user',
    trailing_icon='check',
    color='green'
)
```

### 2. **4 Variants** 🎨

Quatre variants disponibles pour différents styles:

```python
# Outline (default) - Bordure visible
UTextInput(variant='outline', color='blue')

# Soft - Fond coloré subtil
UTextInput(variant='soft', color='green')

# Ghost - Transparent, visible au hover
UTextInput(variant='ghost', color='purple')

# None - Minimal, sans bordure ni fond
UTextInput(variant='none', color='cyan')
```

### 3. **Icônes cliquables** 👆

Les icônes peuvent maintenant être interactives:

```python
input = UTextInput(
    hint_text="Click the icons",
    leading_icon='info',
    trailing_icon='external-link',
    color='blue'
)

# Ajouter des callbacks
input.on_leading_icon_press = lambda: print("Leading clicked!")
input.on_trailing_icon_press = lambda: print("Trailing clicked!")
```

### 4. **Loading state** ⏳

État de chargement avec icône loader:

```python
input = UTextInput(
    hint_text="Loading...",
    loading=True,
    color='blue'
)

# Simuler un chargement asynchrone
def load_data():
    input.loading = True
    # ... charger les données ...
    input.loading = False
```

### 5. **Validation complète** ✅

Système de validation intégré:

```python
# Required
input = UTextInput(
    hint_text="Required field",
    required=True,
    color='red'
)

# Min/Max length
input = UTextInput(
    hint_text="5-20 characters",
    min_length=5,
    max_length=20,
    color='blue'
)

# Pattern (regex)
input = UTextInput(
    hint_text="Email",
    pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
    color='cyan'
)

# Valider
if input.validate():
    print("Valid!")
else:
    print(input.error_message)
```

### 6. **Compteur de caractères** 🔢

Affichage du nombre de caractères:

```python
# Avec max_length
input = UTextInput(
    hint_text="Max 100 characters",
    max_length=100,
    show_counter=True,
    color='blue'
)

# Affiche: "25/100"
```

### 7. **Clear button fonctionnel** ❌

Bouton X vraiment cliquable:

```python
input = UTextInput(
    hint_text="Type to see clear button",
    clearable=True,
    color='red'
)

# Le bouton X apparaît quand il y a du texte
# Cliquer dessus efface le texte
```

### 8. **5 Tailles** 📏

Cinq tailles prédéfinies:

```python
UTextInput(size_variant='xs')  # Extra small
UTextInput(size_variant='sm')  # Small
UTextInput(size_variant='md')  # Medium (default)
UTextInput(size_variant='lg')  # Large
UTextInput(size_variant='xl')  # Extra large
```

## 📋 API complète

### Propriétés principales

```python
UTextInput(
    # Contenu
    text='',                          # Texte de l'input
    hint_text='',                     # Placeholder

    # Style
    color='blue',                     # Couleur du thème
    variant='outline',                # outline, soft, ghost, none
    size_variant='md',                # xs, sm, md, lg, xl

    # Icônes
    leading_icon='',                  # Icône à gauche
    trailing_icon='',                 # Icône à droite
    clearable=False,                  # Bouton X pour effacer

    # États
    disabled=False,                   # Désactiver l'input
    error=False,                      # État d'erreur
    loading=False,                    # État de chargement

    # Validation
    required=False,                   # Champ requis
    min_length=0,                     # Longueur minimale
    max_length=0,                     # Longueur maximale (0 = pas de limite)
    pattern='',                       # Pattern regex
    error_message='',                 # Message d'erreur

    # Options
    multiline=False,                  # Multiligne
    password=False,                   # Mode mot de passe
    show_counter=False,               # Afficher le compteur

    # Callbacks
    on_leading_icon_press=None,       # Callback icône gauche
    on_trailing_icon_press=None,      # Callback icône droite
)
```

### Méthodes

```python
# Valider l'input
is_valid = input.validate()

# Effacer le texte
input.clear()

# Obtenir le compteur
count = input.get_character_count()  # "25/100"
```

### Fonction utilitaire

```python
from kivyui.widgets.utextinput import create_input_with_label

# Créer un input avec label
container, input = create_input_with_label(
    label_text="Email",
    hint_message="Enter your email address",
    leading_icon='mail',
    required=True,
    pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
    color='blue'
)

# Ajouter au layout
layout.add_widget(container)
```

## 🎨 Exemples d'utilisation

### Exemple 1: Formulaire complet

```python
from kivyui.widgets.utextinput import create_input_with_label

# Nom
container1, name_input = create_input_with_label(
    label_text="Name *",
    hint_message="Enter your full name",
    leading_icon='user',
    required=True,
    min_length=2,
    color='blue'
)

# Email
container2, email_input = create_input_with_label(
    label_text="Email *",
    hint_message="Enter your email",
    leading_icon='mail',
    required=True,
    pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
    color='cyan'
)

# Password
container3, password_input = create_input_with_label(
    label_text="Password *",
    hint_message="At least 8 characters",
    leading_icon='lock',
    password=True,
    required=True,
    min_length=8,
    color='red'
)

# Valider tout
def validate_form():
    valid = True
    valid &= name_input.validate()
    valid &= email_input.validate()
    valid &= password_input.validate()
    return valid
```

## 🎯 Comparaison avec NuxtUI

| Fonctionnalité    | NuxtUI | UTextInput | Notes                      |
| ----------------- | ------ | ---------- | -------------------------- |
| Variants          | ✅     | ✅         | outline, soft, ghost, none |
| Icônes            | ✅     | ✅         | Lucide icons               |
| Icônes cliquables | ✅     | ✅         | Callbacks                  |
| Loading           | ✅     | ✅         | Spinner                    |
| Validation        | ✅     | ✅         | required, pattern, min/max |
| Compteur          | ✅     | ✅         | Avec max_length            |
| Clearable         | ✅     | ✅         | Bouton X fonctionnel       |
| Tailles           | ✅     | ✅         | xs, sm, md, lg, xl         |
| Animations        | ✅     | ✅         | Transitions fluides        |
| Multiline         | ✅     | ✅         | Textarea                   |
| Password          | ✅     | ✅         | Mode masqué                |

## 📚 Ressources

- [Documentation NuxtUI Input](https://ui.nuxt.com/components/input)
- [Lucide Icons](https://lucide.dev/)
- [Test file](test_textinput_modern.py)
