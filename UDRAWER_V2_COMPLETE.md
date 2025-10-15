# UDrawer v2 - Complete Implementation

## Vue d'ensemble

Le widget **UDrawer** a été modernisé pour s'aligner avec le design system de NuxtUI et les autres widgets v2 de KivyUI. Il offre maintenant une expérience utilisateur améliorée avec un système de couleurs cohérent, des animations fluides et une API simplifiée.

## Améliorations principales

### 1. Système de couleurs v2

- ✅ Utilisation de `get_color_for_variant()` et `get_color()`
- ✅ Support des thèmes light/dark via la propriété `ui`
- ✅ Couleurs cohérentes pour header, body, footer et dividers
- ✅ Backdrop overlay avec opacité adaptative

### 2. Intégration des icônes modernes

- ✅ Utilisation du widget `Icon` pour les icônes Lucide
- ✅ Remplacement de l'ancien système try/except
- ✅ Support natif des icônes dans le header

### 3. API simplifiée et moderne

- ✅ Propriétés renommées pour plus de clarté :
  - `close_on_backdrop` → `close_on_overlay`
  - `backdrop_opacity` → intégré dans `overlay`
  - `width_ratio` → `width` (en dp)
  - `height_ratio` → `height` (en dp)
- ✅ Nouvelle propriété `ui` pour le mode light/dark
- ✅ Nouvelle propriété `transition` pour le type d'animation
- ✅ Type `OptionProperty` pour les valeurs contraintes

### 4. Animations améliorées

- ✅ Fonction `_animate_in()` et `_animate_out()` séparées
- ✅ Support de plusieurs types de transitions (ease-in, ease-out, ease-in-out, linear)
- ✅ Durée d'animation configurable
- ✅ Animations plus fluides avec `AliasProperty`

### 5. Layout et structure

- ✅ Utilisation de `AliasProperty` pour les calculs dynamiques
- ✅ ScrollView amélioré avec meilleure apparence
- ✅ Padding et spacing cohérents (20dp/16dp)
- ✅ Support amélioré du footer avec méthode `add_footer(*widgets)`

### 6. Intégration UButton v2

- ✅ Bouton de fermeture utilise le nouveau UButton
- ✅ Support des variantes (ghost, outline, etc.)
- ✅ Icônes Lucide dans les boutons

## Propriétés

### Position et taille

```python
side = OptionProperty("right", options=["left", "right", "top", "bottom"])
width = NumericProperty(320)  # Pour left/right en dp
height = NumericProperty(400)  # Pour top/bottom en dp
```

### Header

```python
title = StringProperty("")
description = StringProperty("")
icon = StringProperty("")  # Nom d'icône Lucide
show_close_button = BooleanProperty(True)
```

### Style et couleurs

```python
color = StringProperty("primary")
ui = OptionProperty("light", options=["light", "dark"])
```

### Comportement

```python
overlay = BooleanProperty(True)  # Afficher le backdrop
close_on_overlay = BooleanProperty(True)
close_on_escape = BooleanProperty(True)
```

### Animation

```python
transition = OptionProperty("ease-out", options=["ease-in", "ease-out", "ease-in-out", "linear"])
duration = NumericProperty(0.25)
```

### Callbacks

```python
on_open_callback = ObjectProperty(None, allownone=True)
on_close_callback = ObjectProperty(None, allownone=True)
on_dismiss_callback = ObjectProperty(None, allownone=True)
```

## Exemples d'utilisation

### Drawer basique

```python
from kivyui.widgets.udrawer import UDrawer

drawer = UDrawer(
    side="right",
    title="Settings",
    description="Configure your preferences",
    icon="settings",
    width=320
)

# Ajouter du contenu
content = Label(text="Your content here")
drawer.add_content(content)

drawer.open()
```

### Drawer avec footer

```python
drawer = UDrawer(
    side="right",
    title="Confirm Action",
    icon="alert-circle",
    width=360
)

# Contenu
content = Label(text="Are you sure you want to proceed?")
drawer.add_content(content)

# Boutons footer
cancel_btn = UButton(
    text="Cancel",
    variant="outline",
    on_release=lambda x: drawer.dismiss()
)
confirm_btn = UButton(
    text="Confirm",
    icon="check",
    color="green",
    on_release=lambda x: on_confirm(drawer)
)

drawer.add_footer(cancel_btn, confirm_btn)
drawer.open()
```

### Drawer dark theme

```python
drawer = UDrawer(
    side="left",
    title="Navigation",
    icon="menu",
    ui="dark",
    width=280
)
```

### Drawer sans overlay

```python
drawer = UDrawer(
    side="right",
    title="Quick Actions",
    overlay=False,  # Pas de backdrop
    close_on_overlay=False
)
```

### Drawer avec callbacks

```python
def on_drawer_open(drawer):
    print("Drawer opened!")

def on_drawer_close(drawer):
    print("Drawer closing...")

drawer = UDrawer(
    title="My Drawer",
    on_open=on_drawer_open,
    on_close=on_drawer_close
)
```

### Drawer avec contenu riche

```python
drawer = UDrawer(
    side="right",
    title="Dashboard",
    description="Overview",
    icon="layout-dashboard",
    width=400,
    ui="dark"
)

# Contenu avec plusieurs widgets
content = BoxLayout(orientation='vertical', spacing=dp(16))

# Cards
for item in items:
    card = UCard(title=item.title, description=item.desc)
    content.add_widget(card)

drawer.add_content(content)
drawer.open()
```

## Différences avec v1

| Propriété v1              | Propriété v2       | Notes                      |
| ------------------------- | ------------------ | -------------------------- |
| `close_on_backdrop`       | `close_on_overlay` | Nom plus clair             |
| `backdrop_opacity`        | `overlay` (bool)   | Simplifié                  |
| `width_ratio` (0-1)       | `width` (dp)       | Plus intuitif              |
| `height_ratio` (0-1)      | `height` (dp)      | Plus intuitif              |
| `drawer_background_color` | `ui` property      | Géré automatiquement       |
| N/A                       | `transition`       | Nouveau : type d'animation |
| N/A                       | `ui`               | Nouveau : light/dark theme |

## Compatibilité

### Breaking changes

- `width_ratio` et `height_ratio` remplacés par `width` et `height` en dp
- `close_on_backdrop` renommé en `close_on_overlay`
- `backdrop_opacity` remplacé par `overlay` (boolean)
- `drawer_background_color` supprimé (géré par `ui`)

### Migration v1 → v2

```python
# v1
drawer = UDrawer(
    side="right",
    width_ratio=0.3,  # 30% de la largeur
    backdrop_opacity=0.5,
    close_on_backdrop=True,
    drawer_background_color=[0.1, 0.1, 0.1, 1]
)

# v2
drawer = UDrawer(
    side="right",
    width=320,  # 320dp
    overlay=True,
    close_on_overlay=True,
    ui="dark"
)
```

## Tests

Un fichier de test complet est disponible : `tests/test_udrawer_v2.py`

### Lancer les tests

```bash
python tests/test_udrawer_v2.py
```

### Tests inclus

- ✅ Drawers dans les 4 positions (left, right, top, bottom)
- ✅ Thèmes light et dark
- ✅ Différentes tailles (small, medium, large)
- ✅ Avec et sans overlay
- ✅ Avec et sans bouton de fermeture
- ✅ Avec footer et boutons d'action
- ✅ Contenu riche avec cards et boutons

## Architecture technique

### Classes principales

#### UDrawer (ModalView)

Widget principal qui gère l'affichage et les animations

#### UDrawerHeader (BoxLayout)

Header avec icône, titre, description et bouton de fermeture

#### UDrawerBody (BoxLayout)

Zone de contenu scrollable

#### UDrawerFooter (BoxLayout)

Footer optionnel pour les boutons d'action

### Computed properties (AliasProperty)

- `_drawer_bg_color` : Couleur de fond selon le thème
- `_backdrop_color` : Couleur du backdrop selon le thème
- `_drawer_size` : Taille calculée selon la position
- `_initial_pos_hint` : Position initiale pour l'animation

### Méthodes d'animation

- `_animate_in()` : Animation d'ouverture
- `_animate_out()` : Animation de fermeture
- `_get_transition_type()` : Type de transition
- `_get_final_position()` : Position finale

## Prochaines améliorations possibles

1. **Gestures** : Support du swipe pour fermer
2. **Resize** : Permettre le redimensionnement par drag
3. **Nested drawers** : Support de drawers imbriqués
4. **Persistent** : Mode drawer persistant (non-modal)
5. **Mini variant** : Version mini/collapsed du drawer
6. **Custom header** : Support de header personnalisé
7. **Sections** : Support de sections dans le body
8. **Search** : Barre de recherche intégrée

## Conclusion

Le UDrawer v2 est maintenant aligné avec les standards modernes de KivyUI :

- ✅ Système de couleurs v2
- ✅ Icônes Lucide via Icon widget
- ✅ API cohérente avec UButton, UCard, etc.
- ✅ Animations fluides et configurables
- ✅ Support light/dark theme
- ✅ Documentation complète
- ✅ Tests exhaustifs

Le widget est prêt pour la production ! 🎉
