# 🎨 Système d'Icônes KivyUI

## Introduction

KivyUI utilise **Lucide Icons**, une bibliothèque moderne de plus de 1000 icônes vectorielles. Les icônes sont intégrées dans les widgets principaux et peuvent être utilisées facilement dans vos applications.

## Installation

### 1. Télécharger la font Lucide

```bash
wget -O kivyui/data/fonts/lucide.ttf https://github.com/lucide-icons/lucide/releases/latest/download/lucide.ttf
```

### 2. Générer le mapping

```bash
# Option A : Extraire depuis la font (recommandé)
pip install fonttools
python scripts/extract_font_mapping.py

# Option B : Utiliser le mapping pré-généré
python scripts/generate_full_mapping.py
```

### 3. Générer les constantes (optionnel)

Pour l'autocomplétion IDE :

```bash
python scripts/generate_icon_constants.py
```

## Usage de base

### Widget Icon

Le widget `Icon` affiche une icône Lucide :

```python
from kivyui.icons import Icon

# Simple
icon = Icon('home')

# Avec options
icon = Icon('user', size=32, color=(0.2, 0.6, 1, 1))
```

**Propriétés :**

- `icon_name` : Nom de l'icône (ex: 'home', 'user', 'settings')
- `icon_size` : Taille en pixels (défaut: 24)
- `icon_color` : Couleur RGBA (défaut: blanc)

### Helper function

La fonction `icon()` retourne le caractère unicode :

```python
from kivyui.icons import icon
from kivy.uix.label import Label

# Obtenir le caractère
home_char = icon('home')

# Utiliser dans un Label
label = Label(text=icon('home'), font_name='LucideIcons')
```

### Avec constantes (autocomplétion)

```python
from kivyui.icons import Icon
from kivyui.icons.icon_names import Icons

# Autocomplétion IDE
icon = Icon(Icons.HOME)
icon = Icon(Icons.USER)
icon = Icon(Icons.SETTINGS)
```

## Intégration dans les widgets

### UButton

Les boutons supportent les icônes Lucide, PNG et emoji :

```python
from kivyui.widgets import UButton

# Icône Lucide (recommandé)
button = UButton(text='Save', icon='save', color='green')

# Icon-only button
button = UButton(icon='search', color='blue')

# Emoji (toujours supporté)
button = UButton(text='Heart', icon='❤️', color='red')

# PNG (legacy)
button = UButton(text='Custom', icon='path/to/icon.png')
```

**Détection automatique :**

- Si `icon` contient `/`, `\` ou `.` → PNG
- Si `icon` est en minuscules avec tirets → Lucide
- Sinon → Emoji

### UTabs

Les tabs supportent les icônes Lucide et emoji :

```python
from kivyui.widgets import UTabs

tabs = UTabs(variant='pill', color='blue')

# Icône Lucide
tabs.add_tab('home', 'Home', content, icon='home')
tabs.add_tab('user', 'Profile', content, icon='user')

# Avec badge
tabs.add_tab('bell', 'Notifications', content, icon='bell', badge_text='5')

# Emoji (toujours supporté)
tabs.add_tab('fun', 'Fun', content, icon='🎉')
```

### UAlert

Les alertes utilisent automatiquement les icônes Lucide selon le type :

```python
from kivyui.widgets import (
    create_success_alert,
    create_error_alert,
    create_warning_alert,
    create_info_alert
)

# Success → icône 'check-circle'
alert = create_success_alert(
    title='Succès !',
    description='Opération réussie'
)

# Error → icône 'x-circle'
alert = create_error_alert(
    title='Erreur',
    description='Une erreur est survenue'
)

# Warning → icône 'alert-triangle'
alert = create_warning_alert(
    title='Attention',
    description='Action requise'
)

# Info → icône 'info'
alert = create_info_alert(
    title='Information',
    description='Voici une info'
)
```

**Mapping automatique :**

- `success` → `check-circle` ✓
- `error` → `x-circle` ✕
- `warning` → `alert-triangle` ⚠
- `info` → `info` ℹ

### UModal

Le bouton de fermeture utilise automatiquement l'icône Lucide 'x' :

```python
from kivyui.widgets import UModal

modal = UModal(
    title='Mon Modal',
    closable=True  # Bouton X avec icône Lucide
)
```

## Icônes disponibles

Plus de 1000 icônes disponibles ! Voir la liste complète sur [lucide.dev](https://lucide.dev/icons/)

### Catégories populaires

#### Navigation

`home`, `menu`, `arrow-left`, `arrow-right`, `arrow-up`, `arrow-down`, `chevron-left`, `chevron-right`, `chevron-up`, `chevron-down`

#### Actions

`plus`, `minus`, `x`, `check`, `edit`, `trash`, `save`, `download`, `upload`, `copy`, `refresh-cw`

#### UI Elements

`search`, `filter`, `settings`, `sliders`, `more-horizontal`, `more-vertical`, `maximize`, `minimize`, `eye`, `eye-off`, `lock`, `unlock`

#### User & People

`user`, `users`, `user-plus`, `user-minus`, `user-check`, `user-x`

#### Communication

`mail`, `message-circle`, `message-square`, `phone`, `send`, `inbox`

#### Media

`image`, `file`, `file-text`, `folder`, `camera`, `video`, `music`, `mic`, `volume`, `play`, `pause`

#### Notifications

`bell`, `bell-off`, `alert-circle`, `alert-triangle`, `info`, `help-circle`

#### Social

`heart`, `star`, `bookmark`, `share`, `thumbs-up`, `thumbs-down`

#### Time & Calendar

`calendar`, `clock`, `watch`, `timer`

#### Location

`map`, `map-pin`, `navigation`, `compass`, `globe`

#### Shopping

`shopping-cart`, `shopping-bag`, `credit-card`, `dollar-sign`

#### Devices

`smartphone`, `tablet`, `laptop`, `monitor`, `wifi`, `bluetooth`, `battery`

#### Development

`code`, `terminal`, `git-branch`, `git-commit`, `github`, `database`

## Recherche d'icônes

### Lister toutes les icônes

```python
from kivyui.icons import IconFont

# Liste complète
all_icons = IconFont.list_icons()
print(f"Total: {len(all_icons)} icônes")

# Afficher les 10 premières
for icon_name in all_icons[:10]:
    print(icon_name)
```

### Rechercher des icônes

```python
from kivyui.icons import IconFont

# Rechercher par mot-clé
user_icons = IconFont.search('user')
# Résultat: ['user', 'user-check', 'user-plus', 'user-x', 'users']

arrow_icons = IconFont.search('arrow')
# Résultat: ['arrow-left', 'arrow-right', 'arrow-up', 'arrow-down', ...]
```

### Vérifier l'existence

```python
from kivyui.icons import IconFont

if IconFont.exists('home'):
    print("L'icône 'home' existe")

# Compter les icônes
count = IconFont.count()
print(f"{count} icônes disponibles")
```

## Personnalisation

### Taille

```python
from kivyui.icons import Icon

icon = Icon('home', size=16)  # Petit
icon = Icon('home', size=24)  # Normal (défaut)
icon = Icon('home', size=32)  # Grand
icon = Icon('home', size=48)  # Très grand
```

### Couleur

```python
from kivyui.icons import Icon
from kivyui.data.colors import colors

# RGBA
icon = Icon('home', color=(1, 0, 0, 1))  # Rouge

# Avec le système de couleurs KivyUI
icon = Icon('home', color=colors['blue']['fill'])
icon = Icon('user', color=colors['green']['fill'])
```

### Dans un Label personnalisé

```python
from kivy.uix.label import Label
from kivyui.icons import icon

label = Label(
    text=icon('home'),
    font_name='LucideIcons',
    font_size='32sp',
    color=(0.2, 0.6, 1, 1)
)
```

## Exemples avancés

### Bouton avec icône et texte

```python
from kivyui.widgets import UButton

# Icône à gauche du texte
button = UButton(
    text='Sauvegarder',
    icon='save',
    color='green',
    variant='solid'
)
```

### Tabs avec icônes et badges

```python
from kivyui.widgets import UTabs

tabs = UTabs(variant='pill', color='purple')

tabs.add_tab(
    'inbox',
    'Messages',
    content,
    icon='mail',
    badge_text='12',
    badge_color='red'
)

tabs.add_tab(
    'notifications',
    'Notifications',
    content,
    icon='bell',
    badge_text='3',
    badge_color='blue'
)
```

### Grille d'icônes

```python
from kivy.uix.gridlayout import GridLayout
from kivyui.icons import Icon

grid = GridLayout(cols=8, spacing=10)

icon_names = [
    'home', 'user', 'settings', 'search', 'bell',
    'mail', 'heart', 'star', 'check', 'x',
    'plus', 'minus', 'edit', 'trash', 'download'
]

for name in icon_names:
    grid.add_widget(Icon(name, size=32, color=(1, 1, 1, 1)))
```

### Menu d'actions avec icônes

```python
from kivy.uix.boxlayout import BoxLayout
from kivyui.widgets import UButton

menu = BoxLayout(orientation='vertical', spacing=5)

actions = [
    ('edit', 'Éditer', 'blue'),
    ('copy', 'Dupliquer', 'green'),
    ('trash', 'Supprimer', 'red'),
]

for icon_name, text, color in actions:
    btn = UButton(
        text=text,
        icon=icon_name,
        color=color,
        variant='ghost'
    )
    menu.add_widget(btn)
```

## Migration depuis emoji

Si vous utilisez actuellement des emojis, la migration est simple :

### Avant (emoji)

```python
UButton(text='Home', icon='🏠')
tabs.add_tab('mail', 'Mail', content, icon='📧')
```

### Après (Lucide)

```python
UButton(text='Home', icon='home')
tabs.add_tab('mail', 'Mail', content, icon='mail')
```

**Avantages :**

- ✅ Rendu cohérent sur tous les OS
- ✅ Plus d'icônes disponibles (1000+ vs ~100)
- ✅ Style professionnel
- ✅ Scalable parfaitement

**Note :** Les emojis continuent de fonctionner ! Pas besoin de tout migrer.

## Compatibilité

### Rétrocompatibilité

✅ **100% rétrocompatible**

Tout le code existant continue de fonctionner :

```python
# Ancien code (toujours fonctionnel)
UButton(text='Home', left_icon='icon.png')
tabs.add_tab('home', 'Home', content, icon='🏠')

# Nouveau code (recommandé)
UButton(text='Home', icon='home')
tabs.add_tab('home', 'Home', content, icon='home')
```

### Fallback automatique

Si Lucide n'est pas disponible, les widgets utilisent automatiquement des emojis :

```python
# UAlert utilise Lucide si disponible, sinon emoji
create_success_alert(...)  # ✓ ou check-circle
```

## Dépannage

### Les icônes n'apparaissent pas

1. **Vérifier que lucide.ttf est téléchargé :**

   ```bash
   ls -lh kivyui/data/fonts/lucide.ttf
   ```

2. **Vérifier que le mapping existe :**

   ```bash
   ls -lh kivyui/data/fonts/lucide_mapping.json
   ```

3. **Tester le chargement :**
   ```python
   from kivyui.icons import IconFont
   IconFont.load()
   print(f"{IconFont.count()} icônes chargées")
   ```

### Icône affichée comme '?'

L'icône n'existe pas dans le mapping. Vérifiez le nom :

```python
from kivyui.icons import IconFont

# Vérifier l'existence
if IconFont.exists('home'):
    print("OK")
else:
    print("Icône introuvable")

# Rechercher des alternatives
results = IconFont.search('home')
print(results)
```

### Font non chargée

Si vous voyez des carrés ou des caractères bizarres :

```python
# Forcer le rechargement
from kivyui.icons import IconFont
IconFont._font_loaded = False
IconFont.load()
```

## Ressources

- **Site officiel Lucide :** https://lucide.dev/
- **Galerie d'icônes :** https://lucide.dev/icons/
- **Repository GitHub :** https://github.com/lucide-icons/lucide
- **Licence :** ISC (libre d'utilisation)

## Licence

Lucide Icons est sous licence ISC. Voir : https://lucide.dev/license

---

**Fait avec ❤️ pour KivyUI**
