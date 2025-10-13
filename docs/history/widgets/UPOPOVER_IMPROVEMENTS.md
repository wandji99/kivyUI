# 🎯 UPopover - Améliorations inspirées de NuxtUI

## Résumé des améliorations

Le widget UPopover a été complètement amélioré pour offrir une expérience moderne et fluide, inspirée du composant Popover de NuxtUI.

## ✨ Nouvelles fonctionnalités

### 1. Modes de placement avancés

**Avant :** 4 modes de base (top, bottom, left, right)

**Après :** 12 modes de placement

- **Base :** `top`, `bottom`, `left`, `right`
- **Alignement start :** `top-start`, `bottom-start`, `left-start`, `right-start`
- **Alignement end :** `top-end`, `bottom-end`, `left-end`, `right-end`

```python
# Placement centré
popover = UPopover(trigger=btn, mode='bottom')

# Placement aligné à gauche
popover = UPopover(trigger=btn, mode='bottom-start')

# Placement aligné à droite
popover = UPopover(trigger=btn, mode='bottom-end')
```

### 2. Système de fallback automatique

Le popover détecte automatiquement s'il n'y a pas assez d'espace et bascule vers un mode alternatif.

**Ordre de fallback :**

- `bottom` → `top` → `right` → `left`
- `top` → `bottom` → `right` → `left`
- `left` → `right` → `bottom` → `top`
- `right` → `left` → `bottom` → `top`

```python
# Si pas assez de place en bas, essaie automatiquement en haut
popover = UPopover(trigger=btn, mode='bottom')
```

### 3. Flèche pointer (Arrow)

Une flèche élégante pointe vers l'élément déclencheur, comme dans NuxtUI.

```python
# Avec flèche (par défaut)
popover = UPopover(trigger=btn, arrow=True)

# Sans flèche
popover = UPopover(trigger=btn, arrow=False)
```

**Caractéristiques de la flèche :**

- Se positionne automatiquement selon le mode
- S'adapte à la couleur et au variant du popover
- Reste toujours sur le bord de la carte (clamping)
- Rotation automatique selon la direction

### 4. Animations fluides

**Animations d'ouverture :**

- Fade in (opacité 0 → 1)
- Durée configurable

**Animations de fermeture :**

- Fade out (opacité 1 → 0)
- Plus rapide que l'ouverture (70% de la durée)

```python
# Animation rapide
popover = UPopover(trigger=btn, animation_duration=0.15)

# Animation lente
popover = UPopover(trigger=btn, animation_duration=0.4)
```

### 5. Styles et couleurs

Le popover hérite du système de couleurs et variants de UCard.

```python
# Différents styles
popover = UPopover(trigger=btn, color='blue', variant='elevated')
popover = UPopover(trigger=btn, color='purple', variant='filled')
popover = UPopover(trigger=btn, color='green', variant='outlined')
```

**Variants disponibles :**

- `elevated` - Avec ombre (par défaut)
- `filled` - Fond coloré
- `outlined` - Avec bordure

**18 couleurs disponibles :**
green, blue, red, purple, orange, cyan, pink, violet, indigo, teal, emerald, lime, amber, yellow, rose, stone, neutral, zinc

### 6. Offset configurable

L'espacement entre le trigger et le popover est maintenant configurable.

```python
# Offset par défaut (8dp)
popover = UPopover(trigger=btn, offset=8)

# Plus proche
popover = UPopover(trigger=btn, offset=4)

# Plus éloigné
popover = UPopover(trigger=btn, offset=16)
```

## 📝 API complète

### Propriétés

```python
UPopover(
    # Widget déclencheur (requis)
    trigger=ObjectProperty(None),

    # Placement
    mode=StringProperty('bottom'),  # top, bottom, left, right, top-start, etc.
    offset=NumericProperty(8),      # Espacement en dp

    # Style
    color=StringProperty('stone'),
    variant=StringProperty('elevated'),
    card_size=ListProperty([dp(200), dp(150)]),

    # Comportement
    arrow=BooleanProperty(True),
    open_on_hover=BooleanProperty(False),  # Future feature

    # Animation
    animation_duration=NumericProperty(0.2)
)
```

### Méthodes

```python
# Ouvrir le popover
popover.open()

# Fermer le popover
popover.dismiss()

# Repositionner (appelé automatiquement)
popover.reposition()
```

### Accès au contenu

```python
# Ajouter du contenu
popover.body.add_widget(mon_widget)

# Le body est un BoxLayout vertical avec padding et spacing
```

## 💡 Exemples d'utilisation

### Exemple 1 : Popover simple

```python
from kivyui.widgets import UButton, UPopover
from kivy.uix.label import Label

# Créer le bouton déclencheur
btn = UButton(text='Cliquez-moi', color='blue')

# Créer le popover
popover = UPopover(
    trigger=btn,
    mode='bottom',
    arrow=True,
    color='blue',
    variant='elevated'
)

# Ajouter du contenu
popover.body.add_widget(Label(text='Contenu du popover'))

# Lier l'ouverture au clic
btn.bind(on_release=popover.open)
```

### Exemple 2 : Menu d'actions

```python
from kivyui.widgets import UButton, UPopover
from kivy.uix.boxlayout import BoxLayout

btn = UButton(text='Actions', color='stone', variant='outline')

popover = UPopover(
    trigger=btn,
    mode='bottom-start',
    arrow=True,
    card_size=(dp(180), dp(150))
)

# Menu d'actions
menu = BoxLayout(orientation='vertical', spacing=dp(5))

actions = ['Éditer', 'Dupliquer', 'Supprimer']
for action in actions:
    action_btn = UButton(
        text=action,
        color='stone',
        variant='ghost',
        size_hint_y=None,
        height=dp(40)
    )
    action_btn.bind(on_release=lambda x, a=action: print(f'{a} cliqué'))
    menu.add_widget(action_btn)

popover.body.add_widget(menu)
btn.bind(on_release=popover.open)
```

### Exemple 3 : Formulaire dans popover

```python
from kivyui.widgets import UButton, UPopover, UTextInput

btn = UButton(text='Ajouter', color='green')

popover = UPopover(
    trigger=btn,
    mode='right',
    arrow=True,
    color='green',
    card_size=(dp(280), dp(200))
)

# Formulaire
form = BoxLayout(orientation='vertical', spacing=dp(10))

form.add_widget(Label(text='Nouveau contact', bold=True))
form.add_widget(UTextInput(hint_text='Nom', color='green'))
form.add_widget(UTextInput(hint_text='Email', color='green'))

# Boutons
buttons = BoxLayout(spacing=dp(8), size_hint_y=None, height=dp(40))
buttons.add_widget(UButton(text='Annuler', color='stone', variant='ghost'))
buttons.add_widget(UButton(text='Ajouter', color='green'))
form.add_widget(buttons)

popover.body.add_widget(form)
btn.bind(on_release=popover.open)
```

### Exemple 4 : Info tooltip

```python
from kivyui.widgets import UButton, UPopover
from kivy.uix.label import Label

btn = UButton(text='?', color='blue', variant='outline', size=(dp(40), dp(40)))

popover = UPopover(
    trigger=btn,
    mode='top',
    arrow=True,
    color='blue',
    variant='filled',
    card_size=(dp(250), dp(80))
)

info = Label(
    text='Ceci est une information utile\npour aider l\'utilisateur.',
    color=(1, 1, 1, 1),
    halign='center'
)
popover.body.add_widget(info)

btn.bind(on_release=popover.open)
```

## 🎨 Comparaison avec NuxtUI

| Fonctionnalité       | NuxtUI      | KivyUI UPopover |
| -------------------- | ----------- | --------------- |
| Modes de placement   | ✅ 12 modes | ✅ 12 modes     |
| Fallback automatique | ✅          | ✅              |
| Flèche pointer       | ✅          | ✅              |
| Animations           | ✅          | ✅              |
| Styles/couleurs      | ✅          | ✅              |
| Offset configurable  | ✅          | ✅              |
| Auto-dismiss         | ✅          | ✅              |
| Open on hover        | ✅          | 🚧 Prévu        |
| Portal/Teleport      | ✅          | ➖ N/A (Kivy)   |

## 🧪 Tests

Lancez le fichier de test pour voir toutes les fonctionnalités :

```bash
python test_popover_improved.py
```

Le test inclut :

- ✅ Tous les modes de placement
- ✅ Modes avancés (start/end)
- ✅ Différents styles et couleurs
- ✅ Avec et sans flèche
- ✅ Contenu interactif (formulaire)
- ✅ Fallback automatique

## 🔧 Détails techniques

### Architecture

```
UPopover (ModalView)
├── FloatLayout (container plein écran)
│   ├── Widget (arrow - flèche triangulaire)
│   └── UCard (contenu)
│       └── BoxLayout (body - contenu utilisateur)
```

### Calcul de position

1. **Calcul initial** : Position selon le mode demandé
2. **Vérification** : Le popover rentre-t-il dans la fenêtre ?
3. **Fallback** : Si non, essayer les modes alternatifs
4. **Clamping** : Ajuster pour rester dans les limites
5. **Arrow** : Positionner la flèche vers le trigger

### Animations

- Utilise `kivy.animation.Animation`
- Transition `out_cubic` pour l'ouverture (naturelle)
- Transition `in_cubic` pour la fermeture (rapide)
- Opacité du ModalView + opacité de la Card

### Flèche

- Widget avec canvas personnalisé
- Triangle dessiné avec `kivy.graphics.Triangle`
- Rotation avec `PushMatrix` / `Rotate` / `PopMatrix`
- Couleur adaptée au variant de la card

## 📊 Améliorations par rapport à l'ancienne version

| Aspect    | Avant      | Après                    |
| --------- | ---------- | ------------------------ |
| Modes     | 4          | 12                       |
| Fallback  | ❌         | ✅                       |
| Flèche    | ❌         | ✅                       |
| Animation | ❌         | ✅ Fade in/out           |
| Styles    | Fixe       | 18 couleurs × 3 variants |
| Offset    | Fixe (4dp) | Configurable             |
| Code      | ~70 lignes | ~280 lignes              |

## 🚀 Prochaines améliorations possibles

1. **Open on hover** - Ouvrir au survol
2. **Delay** - Délai avant ouverture/fermeture
3. **Transition personnalisée** - Autres types d'animations
4. **Max width/height** - Limites de taille
5. **Scroll** - Contenu scrollable automatique
6. **Keyboard navigation** - Navigation au clavier
7. **Focus trap** - Garder le focus dans le popover

## 📚 Ressources

- [NuxtUI Popover](https://ui.nuxt.com/components/popover)
- [Kivy ModalView](https://kivy.org/doc/stable/api-kivy.uix.modalview.html)
- [Kivy Animation](https://kivy.org/doc/stable/api-kivy.animation.html)

---

**Fait avec ❤️ pour KivyUI**
