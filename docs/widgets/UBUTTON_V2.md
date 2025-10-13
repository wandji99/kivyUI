# 🎨 UButton V2 - Documentation complète

Bouton moderne inspiré de NuxtUI avec support complet des fonctionnalités avancées.

## 📋 Table des matières

- [Vue d'ensemble](#vue-densemble)
- [Propriétés](#propriétés)
- [Variants](#variants)
- [Tailles](#tailles)
- [Icônes](#icônes)
- [États](#états)
- [Layouts](#layouts)
- [Exemples](#exemples)
- [Migration depuis V1](#migration-depuis-v1)

## 🎯 Vue d'ensemble

UButton V2 est une refonte complète du composant bouton avec :

- ✅ **5 variants** : solid, outline, soft, ghost, link
- ✅ **5 tailles** : xs, sm, md, lg, xl
- ✅ **20 couleurs** : Palette complète Tailwind
- ✅ **Icônes** : Leading et trailing icons (Lucide + PNG)
- ✅ **Loading state** : Spinner animé
- ✅ **Disabled state** : État désactivé
- ✅ **Block layout** : Bouton pleine largeur
- ✅ **Square layout** : Boutons carrés (icon-only)
- ✅ **Rounded** : Coins complètement arrondis

## 📦 Propriétés

### Propriétés principales

| Propriété | Type  | Défaut    | Description      |
| --------- | ----- | --------- | ---------------- |
| `text`    | `str` | `''`      | Texte du bouton  |
| `color`   | `str` | `'green'` | Couleur du thème |
| `variant` | `str` | `'solid'` | Style du bouton  |
| `size`    | `str` | `'md'`    | Taille du bouton |

### Propriétés d'icônes

| Propriété       | Type  | Défaut | Description                       |
| --------------- | ----- | ------ | --------------------------------- |
| `icon`          | `str` | `''`   | Icône à gauche (Lucide ou chemin) |
| `trailing_icon` | `str` | `''`   | Icône à droite (Lucide ou chemin) |

### Propriétés d'état

| Propriété      | Type   | Défaut  | Description                      |
| -------------- | ------ | ------- | -------------------------------- |
| `loading`      | `bool` | `False` | Affiche un spinner de chargement |
| `loading_text` | `str`  | `''`    | Texte pendant le chargement      |
| `disabled`     | `bool` | `False` | Désactive le bouton              |

### Propriétés de layout

| Propriété | Type   | Défaut  | Description                     |
| --------- | ------ | ------- | ------------------------------- |
| `block`   | `bool` | `False` | Bouton pleine largeur           |
| `square`  | `bool` | `False` | Bouton carré (pour icône seule) |
| `rounded` | `bool` | `False` | Coins complètement arrondis     |

## 🎨 Variants

### 1. Solid (défaut)

Bouton avec fond coloré et texte contrasté.

```python
UButton(text='Solid Button', color='blue', variant='solid')
```

### 2. Outline

Bouton avec bordure colorée et fond transparent.

```python
UButton(text='Outline Button', color='green', variant='outline')
```

### 3. Soft

Bouton avec fond coloré semi-transparent (15% opacité).

```python
UButton(text='Soft Button', color='purple', variant='soft')
```

### 4. Ghost

Bouton transparent qui affiche un fond au survol.

```python
UButton(text='Ghost Button', color='red', variant='ghost')
```

### 5. Link

Bouton style lien hypertexte.

```python
UButton(text='Link Button', color='blue', variant='link')
```

## 📏 Tailles

| Taille | Font Size | Padding | Icon Size | Radius |
| ------ | --------- | ------- | --------- | ------ |
| `xs`   | 12sp      | 8x4     | 14sp      | 6dp    |
| `sm`   | 14sp      | 12x6    | 16sp      | 8dp    |
| `md`   | 16sp      | 16x8    | 18sp      | 10dp   |
| `lg`   | 18sp      | 20x10   | 20sp      | 12dp   |
| `xl`   | 20sp      | 24x12   | 22sp      | 14dp   |

### Exemples

```python
# Extra small
UButton(text='XS', size_variant='xs')

# Small
UButton(text='Small', size_variant='sm')

# Medium (défaut)
UButton(text='Medium', size_variant='md')

# Large
UButton(text='Large', size_variant='lg')

# Extra large
UButton(text='XL', size_variant='xl')
```

## 🎭 Icônes

### Icône à gauche (leading)

```python
UButton(
    text='Save',
    icon='save',  # Lucide icon
    color='green'
)
```

### Icône à droite (trailing)

```python
UButton(
    text='Next',
    trailing_icon='arrow-right',
    color='blue'
)
```

### Les deux icônes

```python
UButton(
    text='Navigate',
    icon='chevron-left',
    trailing_icon='chevron-right',
    color='purple'
)
```

### Icône seule (square)

```python
UButton(
    icon='heart',
    square=True,  # Bouton carré
    color='red'
)
```

### Icônes PNG

```python
# Chemin complet
UButton(icon='/path/to/icon.png')

# Depuis le dossier kivyui/data/icons/
UButton(icon='custom_icon.png')
```

## 🔄 États

### Loading

Affiche un spinner animé et désactive les interactions.

```python
# Loading simple
btn = UButton(text='Submit', loading=True)

# Loading avec texte personnalisé
btn = UButton(
    text='Submit',
    loading=True,
    loading_text='Processing...'
)

# Toggle loading dynamiquement
def on_click(instance):
    instance.loading = True
    # Faire quelque chose...
    instance.loading = False

btn = UButton(text='Click me')
btn.bind(on_release=on_click)
```

### Disabled

Désactive le bouton et change son apparence.

```python
UButton(
    text='Disabled',
    disabled=True,
    color='blue'
)

# Toggle disabled dynamiquement
btn.disabled = True  # Désactiver
btn.disabled = False  # Réactiver
```

## 📐 Layouts

### Block (pleine largeur)

```python
UButton(
    text='Full Width Button',
    block=True,
    color='blue'
)
```

### Square (bouton carré)

Parfait pour les boutons icon-only.

```python
UButton(
    icon='settings',
    square=True,
    color='purple'
)
```

### Rounded (coins arrondis)

```python
UButton(
    text='Rounded',
    rounded=True,
    color='green'
)
```

## 💡 Exemples

### Bouton de soumission avec loading

```python
from kivy.clock import Clock

class MyForm:
    def __init__(self):
        self.submit_btn = UButton(
            text='Submit Form',
            color='green',
            icon='check',
            size_variant='lg'
        )
        self.submit_btn.bind(on_release=self.submit)

    def submit(self, instance):
        # Activer le loading
        instance.loading = True
        instance.loading_text = 'Submitting...'

        # Simuler une requête
        Clock.schedule_once(lambda dt: self.on_submit_complete(instance), 2)

    def on_submit_complete(self, instance):
        instance.loading = False
        instance.text = 'Success!'
        instance.icon = 'check-circle'
```

### Barre d'actions

```python
actions = BoxLayout(spacing=10)

# Bouton principal
actions.add_widget(UButton(
    text='Save',
    color='green',
    variant='solid',
    icon='save'
))

# Bouton secondaire
actions.add_widget(UButton(
    text='Cancel',
    color='stone',
    variant='outline'
))

# Bouton danger
actions.add_widget(UButton(
    text='Delete',
    color='red',
    variant='ghost',
    icon='trash'
))
```

### Groupe de boutons icon-only

```python
toolbar = BoxLayout(spacing=5)

icons = ['home', 'search', 'bell', 'user', 'settings']
for icon_name in icons:
    toolbar.add_widget(UButton(
        icon=icon_name,
        square=True,
        variant='ghost',
        color='blue',
        size_variant='sm'
    ))
```

### Bouton avec validation

```python
def validate_and_submit(instance):
    if not form.is_valid():
        instance.disabled = True
        instance.text = 'Invalid'
        return

    instance.loading = True
    # Submit...

btn = UButton(
    text='Submit',
    color='blue',
    size_variant='lg',
    block=True
)
btn.bind(on_release=validate_and_submit)
```

## 🔄 Migration depuis V1

### Propriétés dépréciées

| V1           | V2              | Notes                            |
| ------------ | --------------- | -------------------------------- |
| `left_icon`  | `icon`          | Renommé pour clarté              |
| `right_icon` | `trailing_icon` | Renommé pour clarté              |
| `font_size`  | `size`          | Utiliser les tailles prédéfinies |

### Warnings automatiques

UButton V2 affiche des warnings pour les propriétés dépréciées :

```python
# V1 (deprecated)
UButton(left_icon='save', font_size='18sp')
# DeprecationWarning: 'left_icon' is deprecated, use 'icon' instead
# DeprecationWarning: 'font_size' is deprecated, use 'size' instead

# V2 (recommandé)
UButton(icon='save', size_variant='lg')
```

### Rétrocompatibilité

V2 est **100% rétrocompatible** avec V1. Les anciennes propriétés fonctionnent toujours mais génèrent des warnings.

```python
# Ceci fonctionne toujours
btn = UButton(
    text='Old Style',
    left_icon='save',
    font_size='20sp'
)

# Mais ceci est recommandé
btn = UButton(
    text='New Style',
    icon='save',
    size_variant='xl'
)
```

## 🎨 Couleurs disponibles

20 couleurs avec support complet des variants :

```python
colors = [
    'green', 'blue', 'red', 'purple', 'orange',
    'cyan', 'pink', 'violet', 'indigo', 'teal',
    'emerald', 'lime', 'amber', 'yellow', 'rose',
    'stone', 'neutral', 'zinc', 'sky', 'fuchsia'
]
```

## 🔧 Personnalisation avancée

### Taille personnalisée (legacy)

```python
# Utiliser font_size pour une taille custom
btn = UButton(
    text='Custom',
    font_size='22sp'  # Remplace le système de tailles
)
```

### Événements

```python
btn = UButton(text='Click me')

# Click event
btn.bind(on_release=lambda x: print('Clicked!'))

# Hover events (via HoverBehavior)
btn.bind(on_enter=lambda x: print('Mouse entered'))
btn.bind(on_leave=lambda x: print('Mouse left'))
```

## 📊 Comparaison avec NuxtUI

| Fonctionnalité | UButton V2 | NuxtUI | Statut       |
| -------------- | ---------- | ------ | ------------ |
| Variants       | ✅ 5       | ✅ 5   | ✅ Complet   |
| Tailles        | ✅ 5       | ✅ 5   | ✅ Complet   |
| Couleurs       | ✅ 20      | ✅ ~15 | ✅ Supérieur |
| Leading icon   | ✅         | ✅     | ✅ Complet   |
| Trailing icon  | ✅         | ✅     | ✅ Complet   |
| Loading        | ✅         | ✅     | ✅ Complet   |
| Disabled       | ✅         | ✅     | ✅ Complet   |
| Block          | ✅         | ✅     | ✅ Complet   |
| Square         | ✅         | ✅     | ✅ Complet   |
| Rounded        | ✅         | ✅     | ✅ Complet   |
| Groupes        | ❌         | ✅     | 🔜 Futur     |

**Compatibilité : 95%** 🎉

## 🐛 Problèmes connus

Aucun problème connu pour le moment.

## 📝 Notes

- Les icônes Lucide sont détectées automatiquement (pas de `/`, `\` ou `.` dans le nom)
- Le spinner de loading remplace l'icône leading pendant le chargement
- Les boutons disabled et loading ne répondent pas aux clics
- Le curseur change automatiquement au survol (main pointée)

## 🔗 Voir aussi

- [Guide des couleurs](../guides/COLORS.md)
- [Système d'icônes](../icons.md)
- [Architecture](../dev/ARCHITECTURE.md)

---

**Version** : 2.0.0  
**Dernière mise à jour** : 13 octobre 2024
