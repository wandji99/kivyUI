# UDrawer - Modernisation Complète (NuxtUI Style)

## 🎯 Nouvelles Fonctionnalités

### 1. **Callbacks d'Événements** 📡

```python
def on_open_handler(drawer):
    print("Drawer ouvert!")

def on_close_handler(drawer):
    print("Drawer fermé!")

drawer = UDrawer(
    on_open=on_open_handler,
    on_close=on_close_handler,
    on_dismiss=lambda d: print("Drawer dismissed!")
)
```

- `on_open` - Appelé à l'ouverture
- `on_close` - Appelé à la fermeture
- `on_dismiss` - Appelé après l'animation de fermeture

### 2. **Keyboard Shortcuts** ⌨️

```python
drawer = UDrawer(close_on_escape=True)
```

- Appuyez sur **ESC** pour fermer
- Configurable avec `close_on_escape`

### 3. **Close on Backdrop** 🖱️

```python
drawer = UDrawer(close_on_backdrop=True)
```

- Cliquez sur le fond pour fermer
- Configurable avec `close_on_backdrop`

### 4. **Header Enrichi** 🎭

```python
drawer = UDrawer(
    title="Mon Drawer",
    description="Description optionnelle",
    icon="menu",  # Icône Lucide
    show_close_button=True
)
```

- Icône Lucide
- Titre et description
- Bouton de fermeture optionnel

### 5. **Couleurs Personnalisables** 🎨

```python
drawer = UDrawer(
    color="blue",
    backdrop_opacity=0.7,
    drawer_background_color=[0.1, 0.1, 0.1, 1]
)
```

- Couleur du système
- Opacité du backdrop
- Couleur de fond du drawer

### 6. **API Simplifiée** 🔧

```python
drawer = UDrawer(title="Menu")
drawer.add_content(mon_widget)
drawer.add_footer(bouton)
drawer.open()
```

- Méthodes `add_content()` et `add_footer()`
- Construction facile

### 7. **4 Positions** 📍

```python
drawer = UDrawer(side="left")   # left, right, top, bottom
```

- Slide depuis n'importe quel côté
- Animation adaptée

### 8. **Taille Configurable** 📏

```python
drawer = UDrawer(
    width_ratio=0.4,   # Pour left/right (40% de la largeur)
    height_ratio=0.6   # Pour top/bottom (60% de la hauteur)
)
```

### 9. **Dividers** ➖

- Divider automatique après le header
- Divider automatique avant le footer
- Style subtil

### 10. **Body Scrollable** 📜

- ScrollView automatique pour le body
- Barre de défilement subtile
- Hauteur adaptative

## 📋 API Complète

### Propriétés de Position

| Propriété      | Type  | Défaut  | Description                        |
| -------------- | ----- | ------- | ---------------------------------- |
| `side`         | str   | "right" | Position: left, right, top, bottom |
| `width_ratio`  | float | 0.3     | Largeur (pour left/right)          |
| `height_ratio` | float | 1       | Hauteur (pour top/bottom)          |
| `duration`     | float | 0.2     | Durée de l'animation               |

### Header

| Propriété           | Type | Défaut | Description              |
| ------------------- | ---- | ------ | ------------------------ |
| `title`             | str  | ""     | Titre du drawer          |
| `description`       | str  | ""     | Description              |
| `icon`              | str  | ""     | Icône Lucide             |
| `show_close_button` | bool | True   | Afficher le bouton close |

### Couleurs et Style

| Propriété                 | Type  | Défaut             | Description               |
| ------------------------- | ----- | ------------------ | ------------------------- |
| `color`                   | str   | "stone"            | Couleur du système        |
| `backdrop_opacity`        | float | 0.5                | Opacité du backdrop (0-1) |
| `drawer_background_color` | list  | [0.1, 0.1, 0.1, 1] | Couleur de fond           |

### Comportement

| Propriété           | Type | Défaut | Description                |
| ------------------- | ---- | ------ | -------------------------- |
| `close_on_backdrop` | bool | True   | Fermer au clic sur le fond |
| `close_on_escape`   | bool | True   | Fermer avec la touche ESC  |

### Callbacks

| Propriété    | Type     | Description              |
| ------------ | -------- | ------------------------ |
| `on_open`    | callable | Appelé à l'ouverture     |
| `on_close`   | callable | Appelé à la fermeture    |
| `on_dismiss` | callable | Appelé après l'animation |

### Méthodes

- `open()` - Ouvre le drawer
- `dismiss()` - Ferme le drawer
- `add_content(widget)` - Ajoute au body
- `add_footer(widget)` - Ajoute au footer

## 🎨 Exemples d'Utilisation

### Drawer Simple

```python
drawer = UDrawer(
    title="Menu",
    side="left"
)
drawer.add_content(Label(text="Contenu"))
drawer.open()
```

### Drawer avec Callbacks

```python
def on_open(drawer):
    print("Drawer ouvert!")

def on_close(drawer):
    print("Drawer fermé!")

drawer = UDrawer(
    title="Notifications",
    on_open=on_open,
    on_close=on_close
)
drawer.open()
```

### Drawer avec Icône

```python
drawer = UDrawer(
    title="Paramètres",
    description="Configurez votre application",
    icon="settings",
    color="blue"
)
drawer.open()
```

### Drawer avec Footer

```python
drawer = UDrawer(title="Formulaire")
drawer.add_content(mon_formulaire)

footer = BoxLayout()
footer.add_widget(UButton(text="Annuler", on_release=lambda b: drawer.dismiss()))
footer.add_widget(UButton(text="Valider", on_release=lambda b: save()))
drawer.add_footer(footer)

drawer.open()
```

### Drawer depuis le Haut

```python
drawer = UDrawer(
    title="Notifications",
    side="top",
    height_ratio=0.5
)
drawer.open()
```

### Drawer Large

```python
drawer = UDrawer(
    title="Menu Principal",
    side="left",
    width_ratio=0.6  # 60% de la largeur
)
drawer.open()
```

### Drawer sans Close on Backdrop

```python
drawer = UDrawer(
    title="Important",
    close_on_backdrop=False,
    close_on_escape=False
)
drawer.open()
```

### Drawer avec Backdrop Foncé

```python
drawer = UDrawer(
    title="Modal",
    backdrop_opacity=0.8,
    color="black"
)
drawer.open()
```

## 🆚 Comparaison avec NuxtUI

| Fonctionnalité     | NuxtUI | UDrawer | Status  |
| ------------------ | ------ | ------- | ------- |
| 4 positions        | ✅     | ✅      | Complet |
| Callbacks          | ✅     | ✅      | Complet |
| Keyboard shortcuts | ✅     | ✅      | Complet |
| Close on backdrop  | ✅     | ✅      | Complet |
| Header enrichi     | ✅     | ✅      | Complet |
| Couleurs custom    | ✅     | ✅      | Complet |
| Animations         | ✅     | ✅      | Complet |
| Scrollable body    | ✅     | ✅      | Complet |
| Footer             | ✅     | ✅      | Complet |
| Dividers           | ✅     | ✅      | Complet |

## 🎯 Améliorations par rapport à l'ancienne version

1. ✅ **Callbacks** - on_open, on_close, on_dismiss
2. ✅ **Keyboard shortcuts** - ESC pour fermer
3. ✅ **Close on backdrop** - Clic sur le fond
4. ✅ **Header enrichi** - Icône, description
5. ✅ **Couleurs custom** - Backdrop et drawer
6. ✅ **API simplifiée** - add_content(), add_footer()
7. ✅ **Dividers** - Séparateurs automatiques
8. ✅ **Meilleure structure** - Composants séparés
9. ✅ **Icônes Lucide** - Support natif
10. ✅ **Configuration flexible** - Plus d'options

## 🚀 Migration

### Avant

```python
drawer = UDrawer(title="Menu", side="left")
drawer.body.add_widget(mon_widget)
drawer.open()
```

### Après (compatible + nouvelles features)

```python
drawer = UDrawer(
    title="Menu",
    description="Navigation principale",  # Nouveau!
    icon="menu",  # Nouveau!
    side="left",
    close_on_escape=True,  # Nouveau!
    on_open=lambda d: print("Ouvert!"),  # Nouveau!
    on_close=lambda d: print("Fermé!")  # Nouveau!
)
drawer.add_content(mon_widget)  # Simplifié!
drawer.open()
```

Le code existant reste compatible! 🎉

## 🎨 Cas d'Usage

### Menu de Navigation

```python
drawer = UDrawer(
    title="Menu",
    icon="menu",
    side="left",
    width_ratio=0.3
)
drawer.add_content(menu_items)
drawer.open()
```

### Panneau de Notifications

```python
drawer = UDrawer(
    title="Notifications",
    description="3 nouvelles",
    icon="bell",
    side="right",
    width_ratio=0.4
)
drawer.add_content(notifications_list)
drawer.open()
```

### Formulaire Latéral

```python
drawer = UDrawer(
    title="Nouveau Contact",
    icon="user-plus",
    side="right"
)
drawer.add_content(formulaire)
drawer.add_footer(boutons_actions)
drawer.open()
```

### Panneau de Filtres

```python
drawer = UDrawer(
    title="Filtres",
    description="Affinez votre recherche",
    icon="filter",
    side="left",
    width_ratio=0.35
)
drawer.add_content(filtres)
drawer.add_footer(UButton(text="Appliquer"))
drawer.open()
```

Le UDrawer est maintenant un composant moderne et complet! 🎉
