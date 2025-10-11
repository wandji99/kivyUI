# UToast - Modernisation complète inspirée de NuxtUI

## 🎯 Vue d'ensemble

Le widget `UToast` a été complètement modernisé pour offrir un système de notifications riche et flexible, inspiré du composant Toast/Notification de NuxtUI.

## ✨ Nouvelles fonctionnalités

### 1. **Icônes Lucide** 🎭

Utilise maintenant les icônes Lucide au lieu des icônes Material:

```python
from kivyui.widgets.utoast import toast

toast("Success!", icon='check-circle', color='green')
toast("Error!", icon='x-circle', color='red')
toast("Warning!", icon='alert-triangle', color='orange')
```

### 2. **6 Positions** 📍

Six positions disponibles pour afficher les toasts:

```python
# Top positions
toast("Top Left", position='top-left')
toast("Top Center", position='top-center')
toast("Top Right", position='top-right')  # default

# Bottom positions
toast("Bottom Left", position='bottom-left')
toast("Bottom Center", position='bottom-center')
toast("Bottom Right", position='bottom-right')
```

### 3. **Titre + Description** 📝

Support pour un titre et une description:

```python
toast(
    title="File uploaded",
    description="Your file has been uploaded successfully",
    color='green'
)
```

### 4. **Actions personnalisées** 🔘

Boutons d'action configurables:

```python
toast(
    title="New message",
    description="You have a new message from John",
    icon='mail',
    actions=[
        {'label': 'View', 'callback': lambda: open_message()},
        {'label': 'Dismiss', 'callback': lambda: print("Dismissed")}
    ]
)
```

### 5. **Progress bar** ⏱️

Indicateur visuel du temps restant:

```python
# Avec progress bar (default)
toast("Auto-dismiss in 3s", show_progress=True, duration=3)

# Sans progress bar
toast("Clean look", show_progress=False)
```

### 6. **Closable optionnel** ❌

Option pour masquer le bouton de fermeture:

```python
# Avec bouton close (default)
toast("Closable", closable=True)

# Sans bouton close (auto-dismiss seulement)
toast("Auto-dismiss only", closable=False, duration=2)
```

### 7. **Animations améliorées** 🎬

Animations fluides selon la position:

- Slide in from top/bottom
- Slide out to top/bottom
- Smooth repositioning when toasts are dismissed

### 8. **Persistent toasts** 📌

Toasts qui ne se ferment pas automatiquement:

```python
# Persistent (duration=0)
toast("Important message", duration=0)
```

## 📋 API complète

### Fonction toast()

```python
from kivyui.widgets.utoast import toast

toast(
    title="Title",                    # Titre principal (requis)
    description="",                   # Description optionnelle
    color="blue",                     # Couleur du thème
    icon=None,                        # Icône Lucide (auto si None)
    duration=3,                       # Durée en secondes (0 = persistent)
    position="top-right",             # Position du toast
    closable=True,                    # Afficher le bouton X
    show_progress=True,               # Afficher la progress bar
    actions=None                      # Liste d'actions
)
```

### Fonctions de convenance

```python
from kivyui.widgets.utoast import (
    toast_success,
    toast_error,
    toast_warning,
    toast_info
)

# Success (green + check-circle)
toast_success("Operation successful!")
toast_success("File uploaded", "Your file has been uploaded")

# Error (red + x-circle)
toast_error("Something went wrong!")
toast_error("Upload failed", "The file size exceeds the limit")

# Warning (orange + alert-triangle)
toast_warning("Please be careful!")
toast_warning("Low storage", "You're running out of space")

# Info (blue + info)
toast_info("Here's some information")
toast_info("Update available", "Version 2.0 is ready")
```

### Format des actions

```python
actions = [
    {
        'label': 'Action Label',      # Texte du bouton
        'callback': function           # Fonction à appeler
    }
]

# Exemple
toast(
    "Friend request",
    "Alice wants to connect",
    actions=[
        {'label': 'Accept', 'callback': lambda: accept_friend()},
        {'label': 'Decline', 'callback': lambda: decline_friend()}
    ]
)
```

## 🎨 Exemples d'utilisation

### Exemple 1: Toasts basiques

```python
from kivyui.widgets.utoast import toast_success, toast_error

# Success
toast_success("Changes saved!")

# Error
toast_error("Failed to save changes")
```

### Exemple 2: Avec description

```python
from kivyui.widgets.utoast import toast_info

toast_info(
    "New update available",
    "Version 2.0 is now available for download. Click to learn more."
)
```

### Exemple 3: Différentes positions

```python
from kivyui.widgets.utoast import toast

# Top right (default)
toast("Top Right", position='top-right')

# Bottom center
toast("Bottom Center", position='bottom-center', color='purple')

# Top left
toast("Top Left", position='top-left', color='cyan')
```

### Exemple 4: Avec actions

```python
from kivyui.widgets.utoast import toast

def undo_action():
    print("Undo clicked!")
    # Restore previous state

toast(
    "Item deleted",
    "The item has been moved to trash",
    color='red',
    icon='trash-2',
    actions=[
        {'label': 'Undo', 'callback': undo_action}
    ]
)
```

### Exemple 5: Toast persistent

```python
from kivyui.widgets.utoast import toast

# Persistent toast (must be closed manually)
toast(
    "Important notice",
    "Please read this carefully before proceeding",
    duration=0,  # Won't auto-dismiss
    color='orange',
    icon='alert-circle'
)
```

### Exemple 6: Notification système

```python
from kivyui.widgets.utoast import toast

def open_message():
    print("Opening message...")

toast(
    "New message from John",
    "Hey! Are you available for a quick call?",
    icon='mail',
    color='blue',
    position='top-right',
    actions=[
        {'label': 'Reply', 'callback': open_message},
        {'label': 'Mark as read', 'callback': lambda: print("Marked")}
    ]
)
```

### Exemple 7: Progress tracking

```python
from kivyui.widgets.utoast import toast

# Upload notification with progress
toast(
    "Uploading file",
    "Please wait while we upload your file...",
    icon='upload',
    color='blue',
    duration=5,
    show_progress=True,
    closable=False
)
```

### Exemple 8: Multiple toasts

```python
from kivyui.widgets.utoast import toast_success, toast_info

# Multiple toasts stack automatically
toast_info("Processing request...")
toast_info("Validating data...")
toast_success("Request completed!")
```

## 🎯 Cas d'usage courants

### Confirmation d'action

```python
from kivyui.widgets.utoast import toast_success

def save_changes():
    # Save logic here
    toast_success("Changes saved", "Your changes have been saved successfully")
```

### Erreur de validation

```python
from kivyui.widgets.utoast import toast_error

def validate_form():
    if not email:
        toast_error("Email required", "Please enter your email address")
        return False
    return True
```

### Action avec undo

```python
from kivyui.widgets.utoast import toast

def delete_item(item_id):
    # Delete logic

    def undo():
        # Restore item
        toast_success("Item restored")

    toast(
        "Item deleted",
        "The item has been moved to trash",
        color='red',
        icon='trash-2',
        duration=5,
        actions=[
            {'label': 'Undo', 'callback': undo}
        ]
    )
```

### Notification de mise à jour

```python
from kivyui.widgets.utoast import toast

def download_update():
    print("Downloading update...")

toast(
    "Update available",
    "Version 2.0 is now available",
    icon='download',
    color='blue',
    duration=0,  # Persistent
    actions=[
        {'label': 'Download', 'callback': download_update},
        {'label': 'Later', 'callback': lambda: print("Remind later")}
    ]
)
```

## 🎯 Comparaison avec NuxtUI

| Fonctionnalité      | NuxtUI | UToast | Notes                    |
| ------------------- | ------ | ------ | ------------------------ |
| Icônes              | ✅     | ✅     | Lucide icons             |
| Positions           | ✅     | ✅     | 6 positions              |
| Titre + Description | ✅     | ✅     | Support complet          |
| Actions             | ✅     | ✅     | Boutons personnalisables |
| Progress bar        | ✅     | ✅     | Indicateur visuel        |
| Closable            | ✅     | ✅     | Optionnel                |
| Animations          | ✅     | ✅     | Slide in/out             |
| Persistent          | ✅     | ✅     | duration=0               |
| Auto-stacking       | ✅     | ✅     | Gestion automatique      |
| Colors              | ✅     | ✅     | Système de couleurs      |

## 📝 Notes de migration

Si vous utilisez l'ancien UToast:

```python
# Ancien code
from kivyui.widgets.utoast import toast

toast("Message", color='green', duration=3)

# Nouveau code (compatible)
from kivyui.widgets.utoast import toast, toast_success

# Méthode 1: Fonction toast()
toast("Message", color='green', duration=3)

# Méthode 2: Fonction de convenance (recommandé)
toast_success("Message", duration=3)

# Nouvelles fonctionnalités:
toast_success(
    "Operation successful",
    "Your changes have been saved",  # Description
    position='top-right',             # Position
    actions=[...]                     # Actions
)
```

## 🎨 Personnalisation

### Couleurs personnalisées

```python
# Utiliser les couleurs prédéfinies
toast("Message", color='blue')
toast("Message", color='green')
toast("Message", color='purple')
```

### Durées personnalisées

```python
# Court (1 seconde)
toast("Quick message", duration=1)

# Normal (3 secondes) - default
toast("Normal message", duration=3)

# Long (10 secondes)
toast("Important message", duration=10)

# Persistent (manuel)
toast("Must read", duration=0)
```

### Positions personnalisées

```python
# Coins
toast("Message", position='top-left')
toast("Message", position='top-right')
toast("Message", position='bottom-left')
toast("Message", position='bottom-right')

# Centres
toast("Message", position='top-center')
toast("Message", position='bottom-center')
```

## 🐛 Résolution de problèmes

### Les toasts ne s'affichent pas

- Vérifiez que vous appelez `toast()` ou `toast_success()` etc.
- Assurez-vous que l'application Kivy est lancée

### Les icônes ne s'affichent pas

- Vérifiez que le système d'icônes Lucide est configuré
- Utilisez des noms d'icônes valides (voir `docs/icons.md`)

### Les toasts se chevauchent

- Le système gère automatiquement le positionnement
- Vérifiez que vous utilisez la même position pour les toasts qui doivent s'empiler

### Les actions ne fonctionnent pas

- Vérifiez le format: `{'label': 'Text', 'callback': function}`
- Assurez-vous que le callback est une fonction

## 📚 Ressources

- [Documentation NuxtUI Notification](https://ui.nuxt.com/components/notification)
- [Lucide Icons](https://lucide.dev/)
- [Test file](test_toast_modern.py)
