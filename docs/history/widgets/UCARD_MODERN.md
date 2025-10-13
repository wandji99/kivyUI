# UCard - Modernisation Complète (NuxtUI Style)

## 🎯 Nouvelles Fonctionnalités

### 1. **Nouveau Variant: Soft** 🎨

```python
UCard(variant="soft", color="blue")
```

- Fond très léger (10% opacity)
- Bordure subtile
- Parfait pour un look moderne

### 2. **Cards Cliquables** 🖱️

```python
UCard(
    clickable=True,
    on_click=lambda card: print("Card cliquée!")
)
```

- Effet hover automatique
- Callback on_click
- Animation subtile

### 3. **Cards Sélectionnables** ✅

```python
UCard(
    selectable=True,
    selected=False,
    on_select=lambda card, selected: print(f"Selected: {selected}")
)
```

- Toggle selection au clic
- Highlight visuel quand selected
- Callback on_select

### 4. **Image de Couverture** 🖼️

```python
UCard(
    image="path/to/image.jpg",
    image_height=200
)
```

- Image en haut de la card
- Hauteur personnalisable

### 5. **Header Enrichi** 🎭

```python
UCard(
    title="Titre",
    description="Description",
    icon="star",  # Icône Lucide
    avatar="path/to/avatar.png",  # Ou avatar
    badge="Nouveau",  # Badge
    badge_color="green"
)
```

- Icône ou avatar
- Titre et description
- Badge optionnel

### 6. **Dividers** ➖

```python
UCard(
    header_divider=True,
    footer_divider=True
)
```

- Séparateurs entre sections
- Style subtil

### 7. **Loading State** ⏳

```python
card = UCard(loading=True)
# ... chargement ...
card.loading = False
```

- Overlay de chargement
- Désactive les interactions

### 8. **Disabled State** 🚫

```python
UCard(disabled=True)
```

- Désactive les interactions
- Pas d'effet hover

### 9. **Padding Flexible** 📏

```python
UCard(card_padding="none")  # none, small, medium, large
```

- Contrôle fin du padding
- "none" pour images pleine largeur

### 10. **API Simplifiée** 🔧

```python
card = UCard(title="Ma Card")
card.add_content(mon_widget)
card.add_footer(bouton)
```

- Méthodes helper
- Construction facile

## 📋 API Complète

### Propriétés de Base

| Propriété      | Type  | Défaut     | Description                             |
| -------------- | ----- | ---------- | --------------------------------------- |
| `color`        | str   | "stone"    | Couleur du système                      |
| `variant`      | str   | "elevated" | Style: elevated, outlined, filled, soft |
| `radius`       | float | 10         | Rayon des coins                         |
| `card_padding` | str   | "medium"   | Padding: none, small, medium, large     |

### Image

| Propriété      | Type  | Défaut | Description                     |
| -------------- | ----- | ------ | ------------------------------- |
| `image`        | str   | ""     | Source de l'image de couverture |
| `image_height` | float | 200    | Hauteur de l'image              |

### Header

| Propriété     | Type | Défaut | Description        |
| ------------- | ---- | ------ | ------------------ |
| `title`       | str  | ""     | Titre de la card   |
| `description` | str  | ""     | Description        |
| `icon`        | str  | ""     | Icône Lucide       |
| `avatar`      | str  | ""     | Source de l'avatar |
| `badge`       | str  | ""     | Texte du badge     |
| `badge_color` | str  | ""     | Couleur du badge   |

### Interactivité

| Propriété    | Type | Défaut | Description         |
| ------------ | ---- | ------ | ------------------- |
| `clickable`  | bool | False  | Card cliquable      |
| `selectable` | bool | False  | Card sélectionnable |
| `selected`   | bool | False  | État sélectionné    |
| `disabled`   | bool | False  | Card désactivée     |
| `loading`    | bool | False  | État de chargement  |

### Dividers

| Propriété        | Type | Défaut | Description             |
| ---------------- | ---- | ------ | ----------------------- |
| `header_divider` | bool | False  | Divider après le header |
| `footer_divider` | bool | False  | Divider avant le footer |

### Callbacks

| Propriété   | Type     | Description                           |
| ----------- | -------- | ------------------------------------- |
| `on_click`  | callable | Appelé au clic (si clickable)         |
| `on_select` | callable | Appelé à la sélection (si selectable) |

### Méthodes

- `add_content(widget)` - Ajoute un widget au contenu
- `add_footer(widget)` - Ajoute un widget au footer

## 🎨 Exemples d'Utilisation

### Card Simple

```python
card = UCard(
    title="Ma Card",
    description="Une description"
)
card.add_content(Label(text="Contenu"))
```

### Card avec Image

```python
card = UCard(
    image="photo.jpg",
    title="Photo",
    description="Belle photo"
)
```

### Card Cliquable

```python
def on_card_click(card):
    print("Card cliquée!")

card = UCard(
    title="Cliquez-moi",
    clickable=True,
    on_click=on_card_click
)
```

### Card Sélectionnable

```python
def on_card_select(card, selected):
    print(f"Card {'sélectionnée' if selected else 'désélectionnée'}")

card = UCard(
    title="Sélectionnez-moi",
    selectable=True,
    on_select=on_card_select
)
```

### Card avec Icône

```python
card = UCard(
    icon="star",
    title="Favoris",
    description="Vos éléments favoris",
    color="yellow"
)
```

### Card avec Avatar

```python
card = UCard(
    avatar="user.png",
    title="John Doe",
    description="Développeur",
    badge="Pro",
    badge_color="purple"
)
```

### Card avec Dividers

```python
card = UCard(
    title="Avec Dividers",
    header_divider=True,
    footer_divider=True
)
card.add_content(Label(text="Contenu"))
card.add_footer(UButton(text="Action"))
```

### Card Soft (Moderne)

```python
card = UCard(
    variant="soft",
    color="blue",
    title="Card Moderne",
    description="Style soft et élégant"
)
```

### Card avec Loading

```python
card = UCard(
    title="Chargement...",
    loading=True
)

# Plus tard
card.loading = False
```

### Card Produit E-commerce

```python
card = UCard(
    image="product.jpg",
    title="Nike Air Max",
    description="$129.99",
    badge="Nouveau",
    badge_color="green",
    clickable=True,
    on_click=lambda c: view_product()
)
card.add_footer(UButton(text="Ajouter au panier"))
```

### Card Profil Utilisateur

```python
card = UCard(
    avatar="user.png",
    title="John Doe",
    description="@johndoe",
    badge="Vérifié",
    badge_color="blue",
    selectable=True
)
card.add_content(Label(text="Bio: Développeur passionné"))
card.add_footer(BoxLayout(
    children=[
        UButton(text="Suivre"),
        UButton(text="Message")
    ]
))
```

### Card Article Blog

```python
card = UCard(
    image="article.jpg",
    image_height=250,
    title="Comment apprendre Kivy",
    description="Par John Doe • 5 min de lecture",
    icon="book-open",
    clickable=True,
    header_divider=True
)
card.add_content(Label(
    text="Kivy est un framework Python...",
    text_size=(None, None)
))
```

## 🆚 Comparaison avec NuxtUI

| Fonctionnalité | NuxtUI | UCard | Status  |
| -------------- | ------ | ----- | ------- |
| Variants (4)   | ✅     | ✅    | Complet |
| Clickable      | ✅     | ✅    | Complet |
| Selectable     | ✅     | ✅    | Complet |
| Image          | ✅     | ✅    | Complet |
| Header enrichi | ✅     | ✅    | Complet |
| Dividers       | ✅     | ✅    | Complet |
| Loading        | ✅     | ✅    | Complet |
| Disabled       | ✅     | ✅    | Complet |
| Callbacks      | ✅     | ✅    | Complet |
| Hover effects  | ✅     | ✅    | Complet |

## 🎯 Améliorations par rapport à l'ancienne version

1. ✅ **Variant soft** - Nouveau style moderne
2. ✅ **Clickable** - Cards cliquables avec hover
3. ✅ **Selectable** - Sélection avec highlight
4. ✅ **Image de couverture** - Support natif
5. ✅ **Header enrichi** - Icône, avatar, badge
6. ✅ **Dividers** - Séparateurs entre sections
7. ✅ **Loading state** - Overlay de chargement
8. ✅ **Disabled state** - Désactivation
9. ✅ **Callbacks** - on_click, on_select
10. ✅ **API simplifiée** - Méthodes helper

## 🚀 Migration

### Avant

```python
card = UCard(color="blue", variant="elevated")
# Ajout manuel des composants
header = UCardHeader()
# ...
card.add_widget(header)
```

### Après (compatible + nouvelles features)

```python
card = UCard(
    color="blue",
    variant="soft",  # Nouveau!
    title="Titre",  # Simplifié!
    description="Description",
    icon="star",  # Nouveau!
    clickable=True,  # Nouveau!
    on_click=lambda c: print("Click!")  # Nouveau!
)
card.add_content(mon_widget)  # Simplifié!
```

Le code existant reste compatible! 🎉
