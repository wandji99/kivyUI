# UToggle - Modernisation complète inspirée de NuxtUI

## 🎯 Vue d'ensemble

Le widget `UToggle` a été modernisé pour offrir un composant Toggle/Switch riche en fonctionnalités, inspiré de NuxtUI.

## ✨ Nouvelles fonctionnalités

### 1. **Icônes Lucide** 🎭

Affichage d'icônes dans le toggle:

```python
# Check/X icons (default)
toggle = UToggle(show_icons=True, active=True)

# Custom icons
toggle = UToggle(
    show_icons=True,
    active_icon='sun',
    inactive_icon='moon',
    active=False
)
```

### 2. **Labels intégrés** 📝

Labels ON/OFF à l'intérieur du toggle:

```python
# ON/OFF
toggle = UToggle(
    active_label='ON',
    inactive_label='OFF',
    size_variant='lg',
    active=True
)

# YES/NO
toggle = UToggle(
    active_label='YES',
    inactive_label='NO',
    size_variant='lg'
)
```

### 3. **5 Tailles** 📏

Cinq tailles disponibles:

```python
UToggle(size_variant='xs')  # Extra small
UToggle(size_variant='sm')  # Small
UToggle(size_variant='md')  # Medium (default)
UToggle(size_variant='lg')  # Large
UToggle(size_variant='xl')  # Extra large
```

### 4. **Loading state** ⏳

État de chargement avec spinner:

```python
toggle = UToggle(loading=True, color='blue')
```

### 5. **Description** 💬

Texte d'aide sous le toggle:

```python
container, toggle = create_toggle_with_label(
    text="Enable notifications",
    description="Receive push notifications on your device",
    active=True
)
```

### 6. **Validation** ✅

Support pour required et validation:

```python
container, toggle = create_toggle_with_label(
    text="I accept the terms",
    required=True,
    color='red'
)

# Valider
if toggle.validate():
    print("Valid!")
else:
    print(toggle.error_message)
```

### 7. **Événements riches** 📡

Événements avec old/new value:

```python
def on_change(old_value, new_value):
    print(f"Changed: {old_value} → {new_value}")

toggle = UToggle(on_change=on_change)

# Ou avec bind
toggle.bind(on_toggle_change=lambda instance, old, new: print(f"{old} → {new}"))
```

## 📋 API complète

```python
UToggle(
    # État
    active=False,                     # État du toggle

    # Style
    color='green',                    # Couleur du thème
    size_variant='md',                # xs, sm, md, lg, xl

    # Icônes
    show_icons=False,                 # Afficher icônes
    active_icon='check',              # Icône quand actif
    inactive_icon='x',                # Icône quand inactif

    # Labels intégrés
    active_label='',                  # Label quand actif
    inactive_label='',                # Label quand inactif

    # États
    disabled=False,                   # Désactiver
    loading=False,                    # État de chargement

    # Validation
    required=False,                   # Champ requis
    error_message='',                 # Message d'erreur

    # Callbacks
    on_change=None,                   # Callback(old, new)
)
```

## 🎨 Exemples d'utilisation

### Exemple 1: Toggle simple

```python
from kivyui.widgets.utoggle import UToggle, create_toggle_with_label

# Basique
container, toggle = create_toggle_with_label(
    text="Enable feature",
    color='blue'
)
```

### Exemple 2: Avec icônes

```python
# Dark mode toggle
container, toggle = create_toggle_with_label(
    text="Dark mode",
    description="Switch between light and dark theme",
    show_icons=True,
    active_icon='moon',
    inactive_icon='sun',
    color='purple'
)
```

### Exemple 3: Avec labels ON/OFF

```python
container, toggle = create_toggle_with_label(
    text="Power",
    active_label='ON',
    inactive_label='OFF',
    size_variant='lg',
    color='green'
)
```

### Exemple 4: Avec validation

```python
container, toggle = create_toggle_with_label(
    text="I accept the terms",
    description="You must accept to continue",
    required=True,
    color='red'
)

# Valider
if toggle.validate():
    proceed()
```

### Exemple 5: Avec événements

```python
def handle_change(old_value, new_value):
    if new_value:
        enable_feature()
    else:
        disable_feature()

container, toggle = create_toggle_with_label(
    text="Enable notifications",
    on_change=handle_change,
    color='blue'
)
```

## 🎯 Comparaison avec NuxtUI

| Fonctionnalité  | NuxtUI | UToggle | Notes                   |
| --------------- | ------ | ------- | ----------------------- |
| Icônes          | ✅     | ✅      | Lucide icons            |
| Labels intégrés | ✅     | ✅      | ON/OFF personnalisables |
| Tailles         | ✅     | ✅      | 5 tailles               |
| Loading         | ✅     | ✅      | Spinner                 |
| Validation      | ✅     | ✅      | Required + error        |
| Description     | ✅     | ✅      | Help text               |
| Événements      | ✅     | ✅      | on_change               |
| Animations      | ✅     | ✅      | Smooth transitions      |
| Disabled        | ✅     | ✅      | État désactivé          |
| Colors          | ✅     | ✅      | Système de couleurs     |

## 📚 Ressources

- [Documentation NuxtUI Toggle](https://ui.nuxt.com/components/toggle)
- [Lucide Icons](https://lucide.dev/)
- [Test file](test_toggle_modern.py)
