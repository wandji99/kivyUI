# 🎨 UTabs - Améliorations inspirées de NuxtUI

## Résumé des améliorations

Le widget UTabs a été considérablement amélioré pour offrir une expérience moderne et fluide, inspirée du composant Tabs de NuxtUI.

## ✨ Nouvelles fonctionnalités

### 1. Trois variants visuels

**Line (défaut)** - Ligne colorée sous le tab actif

```python
tabs = UTabs(variant='line', color='blue')
```

**Pill** - Fond arrondi pour le tab actif

```python
tabs = UTabs(variant='pill', color='green')
```

**Card** - Tabs comme des cartes avec bordure

```python
tabs = UTabs(variant='card', color='purple')
```

### 2. Animations fluides

Les transitions entre tabs sont maintenant animées avec fade in/out.

```python
tabs = UTabs(animation_duration=0.3)  # Durée configurable
tabs.set_active_tab('profile', animate=True)
```

**Caractéristiques :**

- Fade out du contenu actuel (40% de la durée)
- Fade in du nouveau contenu (60% de la durée)
- Transition `in_cubic` / `out_cubic` pour un effet naturel
- Désactivable avec `animate=False`

### 3. Indicateur animé (variant line)

Pour le variant `line`, l'indicateur sous le tab actif s'anime :

- Largeur animée de 0 à 80% de la largeur du tab
- Effet hover avec indicateur à 50% d'opacité
- Animation `out_cubic` de 0.2s

### 4. Icônes avec emojis/unicode

Support natif des emojis et caractères unicode comme icônes.

```python
tabs.add_tab(
    'inbox',
    'Inbox',
    content,
    icon='📧'  # Emoji
)

tabs.add_tab(
    'settings',
    'Settings',
    content,
    icon='⚙️'  # Emoji
)

tabs.add_tab(
    'check',
    'Done',
    content,
    icon='✓'  # Caractère unicode
)
```

**Avantages :**

- Pas besoin de fichiers d'icônes
- Support universel
- Rendu natif
- Facile à utiliser

### 5. Badges personnalisables

Les badges sont maintenant entièrement personnalisables.

```python
tabs.add_tab(
    'notifications',
    'Notifications',
    content,
    badge_text='12',
    badge_color='red'  # Couleur du badge
)

# Changer le badge dynamiquement
tabs.set_tab_badge('notifications', '15')
```

**Couleurs disponibles :**
Toutes les 18 couleurs du système KivyUI (green, blue, red, purple, orange, cyan, pink, violet, indigo, teal, emerald, lime, amber, yellow, rose, stone, neutral, zinc)

**Caractéristiques :**

- Taille automatique selon le contenu
- Forme arrondie (pill)
- Contraste optimal (texte blanc sur fond coloré)

### 6. Tabs scrollables

Pour gérer un grand nombre de tabs, activez le mode scrollable.

```python
tabs = UTabs(scrollable=True)

# Ajouter beaucoup de tabs
for i in range(1, 20):
    tabs.add_tab(f'tab{i}', f'Tab {i}', content)
```

**Fonctionnement :**

- ScrollView horizontal automatique
- Barre de scroll masquée
- Scroll fluide au doigt ou à la souris

### 7. Tabs fermables (optionnel)

Les tabs peuvent avoir un bouton de fermeture.

```python
tabs.add_tab(
    'temp',
    'Temporaire',
    content,
    closable=True  # Affiche un × au survol
)
```

**Comportement :**

- Bouton × visible au survol
- Suppression avec animation
- Événement `on_tab_close` déclenché

### 8. Système d'événements

Trois nouveaux événements pour réagir aux changements.

```python
tabs = UTabs()

# Changement de tab
tabs.bind(on_tab_change=lambda instance, old, new:
    print(f'Changed from {old} to {new}'))

# Tab ajouté
tabs.bind(on_tab_add=lambda instance, tab_id:
    print(f'Added: {tab_id}'))

# Tab fermé
tabs.bind(on_tab_close=lambda instance, tab_id:
    print(f'Closed: {tab_id}'))
```

### 9. Gestion dynamique améliorée

API complète pour gérer les tabs dynamiquement.

```python
# Ajouter
tab, panel = tabs.add_tab('new', 'Nouveau', content)

# Supprimer
tabs.remove_tab('old')

# Activer
tabs.set_active_tab('profile')

# Obtenir le tab actif
current = tabs.get_active_tab()

# Obtenir le contenu
panel = tabs.get_tab_content('profile')

# Modifier le badge
tabs.set_tab_badge('inbox', '5')

# Désactiver/activer
tabs.set_tab_disabled('settings', True)
```

### 10. Bordure de contenu optionnelle

```python
tabs = UTabs(show_content_border=False)  # Pas de bordure
```

## 📝 API complète

### Propriétés de UTabs

```python
UTabs(
    # Style
    variant='line',              # 'line', 'pill', 'card'
    color='blue',                # Couleur du thème
    show_content_border=True,    # Bordure autour du contenu

    # Comportement
    scrollable=False,            # Tabs scrollables
    animation_duration=0.3,      # Durée des animations (secondes)

    # État
    active_tab='',               # Tab actif (lecture seule)
)
```

### Méthodes

```python
# Ajouter un tab
tab, panel = tabs.add_tab(
    tab_id='profile',
    text='Profil',
    content_widget=widget,
    icon='👤',
    badge_text='',
    badge_color='red',
    disabled=False,
    closable=False
)

# Supprimer un tab
tabs.remove_tab('profile', dispatch_event=True)

# Activer un tab
tabs.set_active_tab('profile', animate=True)

# Obtenir le tab actif
current_id = tabs.get_active_tab()

# Obtenir le contenu d'un tab
panel = tabs.get_tab_content('profile')

# Modifier le badge
tabs.set_tab_badge('inbox', '12')

# Désactiver/activer un tab
tabs.set_tab_disabled('settings', True)
```

### Événements

```python
# Changement de tab
def on_tab_change(self, old_tab, new_tab):
    pass

# Tab ajouté
def on_tab_add(self, tab_id):
    pass

# Tab fermé
def on_tab_close(self, tab_id):
    pass
```

## 💡 Exemples d'utilisation

### Exemple 1 : Tabs simples avec variant line

```python
from kivyui.widgets import UTabs
from kivy.uix.label import Label

tabs = UTabs(variant='line', color='blue')

tabs.add_tab('home', 'Accueil', Label(text='Bienvenue'))
tabs.add_tab('profile', 'Profil', Label(text='Votre profil'))
tabs.add_tab('settings', 'Paramètres', Label(text='Paramètres'))
```

### Exemple 2 : Tabs avec icônes et badges

```python
tabs = UTabs(variant='pill', color='green')

tabs.add_tab(
    'inbox',
    'Messages',
    content,
    icon='📧',
    badge_text='12',
    badge_color='red'
)

tabs.add_tab(
    'notifications',
    'Notifications',
    content,
    icon='🔔',
    badge_text='3',
    badge_color='blue'
)

tabs.add_tab(
    'tasks',
    'Tâches',
    content,
    icon='✓'
)
```

### Exemple 3 : Tabs scrollables

```python
tabs = UTabs(
    variant='line',
    color='purple',
    scrollable=True
)

# Ajouter beaucoup de tabs
for i in range(1, 20):
    tabs.add_tab(
        f'tab{i}',
        f'Tab {i}',
        Label(text=f'Contenu {i}')
    )
```

### Exemple 4 : Tabs dynamiques avec événements

```python
tabs = UTabs(variant='card', color='orange')

# Événements
tabs.bind(on_tab_change=lambda instance, old, new:
    print(f'Tab changed: {old} → {new}'))

tabs.bind(on_tab_add=lambda instance, tab_id:
    print(f'Tab added: {tab_id}'))

tabs.bind(on_tab_close=lambda instance, tab_id:
    print(f'Tab closed: {tab_id}'))

# Ajouter des tabs
tabs.add_tab('tab1', 'Tab 1', content)
tabs.add_tab('tab2', 'Tab 2', content, closable=True)

# Supprimer dynamiquement
tabs.remove_tab('tab2')
```

### Exemple 5 : Helper function

```python
from kivyui.widgets import create_simple_tabs

tabs = create_simple_tabs([
    {'text': 'Accueil', 'content': home_widget, 'icon': '🏠'},
    {'text': 'Profil', 'content': profile_widget, 'icon': '👤'},
    {'text': 'Paramètres', 'content': settings_widget, 'icon': '⚙️'}
], variant='pill', color='blue')
```

## 🎨 Comparaison des variants

### Line

- ✅ Minimaliste et épuré
- ✅ Indicateur animé sous le tab
- ✅ Parfait pour les interfaces professionnelles
- ✅ Moins d'espace utilisé

### Pill

- ✅ Moderne et friendly
- ✅ Fond arrondi pour le tab actif
- ✅ Bon contraste visuel
- ✅ Idéal pour les applications grand public

### Card

- ✅ Séparation claire des sections
- ✅ Effet de profondeur
- ✅ Bordures visibles
- ✅ Parfait pour les dashboards

## 🔧 Détails techniques

### Architecture

```
UTabs (BoxLayout vertical)
├── UTabsHeader ou UTabsScrollableHeader
│   └── UTab × N (boutons de navigation)
└── UTabContent
    └── UTabPanel (contenu actif)
```

### Animations

**Changement de tab :**

1. Fade out du panel actuel (0.12s avec `in_cubic`)
2. Changement du contenu
3. Fade in du nouveau panel (0.18s avec `out_cubic`)

**Indicateur (variant line) :**

- Animation de la largeur avec `out_cubic` (0.2s)
- Largeur cible : 80% du tab pour l'état actif
- Largeur cible : 50% du tab pour l'état hover

### Gestion des couleurs

Chaque variant applique les couleurs différemment :

**Line :**

- Tab actif : texte blanc, indicateur coloré
- Tab hover : texte gris clair, indicateur semi-transparent
- Tab normal : texte gris

**Pill :**

- Tab actif : fond coloré semi-transparent, texte coloré
- Tab hover : fond gris foncé
- Tab normal : fond transparent

**Card :**

- Tab actif : fond gris foncé, bordure colorée
- Tab hover : fond gris, bordure grise
- Tab normal : fond gris clair, bordure grise

## 📊 Comparaison avec NuxtUI

| Fonctionnalité            | NuxtUI | KivyUI UTabs       |
| ------------------------- | ------ | ------------------ |
| Variants (line/pill/card) | ✅     | ✅                 |
| Animations                | ✅     | ✅                 |
| Icônes                    | ✅     | ✅ (emoji/unicode) |
| Badges                    | ✅     | ✅                 |
| Tabs scrollables          | ✅     | ✅                 |
| Tabs fermables            | ✅     | ✅                 |
| Événements                | ✅     | ✅                 |
| Désactivation             | ✅     | ✅                 |
| Orientation verticale     | ✅     | ❌                 |
| Lazy loading              | ✅     | ❌                 |
| Drag & drop               | ✅     | ❌                 |
| Keyboard navigation       | ✅     | ❌                 |

## 🧪 Tests

Lancez le fichier de test pour voir toutes les fonctionnalités :

```bash
python test_tabs_improved.py
```

Le test inclut :

- ✅ Variant line avec animations
- ✅ Variant pill
- ✅ Variant card
- ✅ Icônes et badges
- ✅ Tabs scrollables
- ✅ Ajout/suppression dynamique
- ✅ Événements

## 🚀 Prochaines améliorations possibles

1. **Orientation verticale** - Tabs sur le côté
2. **Lazy loading** - Créer le contenu à la demande
3. **Drag & drop** - Réorganiser les tabs
4. **Keyboard navigation** - Tab/Shift+Tab, flèches
5. **Transitions personnalisées** - Slide, scale, etc.
6. **Groupes de tabs** - Séparer visuellement des groupes
7. **Tabs épinglés** - Tabs qui restent toujours visibles
8. **Historique** - Naviguer dans l'historique des tabs
9. **Raccourcis clavier** - Ctrl+1, Ctrl+2, etc.
10. **Thèmes** - Dark/light mode

## 📚 Ressources

- [NuxtUI Tabs](https://ui.nuxt.com/components/tabs)
- [Kivy BoxLayout](https://kivy.org/doc/stable/api-kivy.uix.boxlayout.html)
- [Kivy Animation](https://kivy.org/doc/stable/api-kivy.animation.html)

---

**Fait avec ❤️ pour KivyUI**
