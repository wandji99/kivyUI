# UCard V2 - Complete ✅

## Résumé des améliorations

Le UCard a été amélioré pour utiliser le système de couleurs V2 et offrir une meilleure expérience utilisateur avec des animations fluides et un design moderne.

## Améliorations apportées

### 1. Système de couleurs V2 ✅

- Utilisation de `get_color_for_variant()` pour des couleurs cohérentes
- Support complet des variants : elevated, outlined, soft, filled
- Couleurs harmonisées avec le reste de KivyUI

### 2. Icônes Lucide intégrées ✅

- Meilleure gestion des icônes avec fallback
- Support des 1635+ icônes Lucide
- Gestion d'erreur améliorée

### 3. Loading avec spinner ✅

- Overlay animé avec ULoading au centre
- Animations d'apparition/disparition fluides
- Désactivation automatique des interactions pendant le loading

### 4. Effets hover améliorés ✅

- Animation plus fluide avec courbe `out_cubic`
- Effet de "lift" pour le variant elevated
- Transitions douces

### 5. Padding avec tokens ✅

- Utilisation de `dp()` pour un scaling responsive
- Tokens : none, small (8dp), medium (16dp), large (24dp)
- Application cohérente sur header, content, footer

### 6. Animations fluides ✅

- Transitions douces pour tous les états
- Durées optimisées (0.15-0.2s)
- Courbes d'animation naturelles

## Structure du composant

```
UCard (BoxLayout + HoverBehavior + ButtonBehavior)
  ├─ UCardImage (optionnel)
  ├─ UCardHeader (optionnel)
  │   ├─ UCardHeaderIcon/Avatar
  │   ├─ UCardHeaderContent
  │   │   ├─ UCardTitle
  │   │   └─ UCardDescription
  │   └─ UCardBadge
  ├─ UCardDivider (optionnel)
  ├─ UCardContent (principal)
  ├─ UCardDivider (optionnel)
  ├─ UCardFooter (optionnel)
  └─ UCardLoadingOverlay (si loading)
      └─ ULoading (spinner)
```

## Utilisation

### Card basique

```python
from kivyui.widgets.ucard import UCard

card = UCard(
    color='primary',
    variant='elevated',
    title='Titre de la card',
    description='Description de la card',
    icon='layers'
)
```

### Card avec contenu personnalisé

```python
card = UCard(
    color='blue',
    variant='soft',
    title='Ma Card',
    icon='file-text'
)

# Ajouter du contenu
from kivy.uix.label import Label
content = Label(text='Contenu personnalisé')
card.add_content(content)
```

### Card avec footer

```python
from kivyui.widgets.ubutton import UButton

card = UCard(
    color='green',
    variant='outlined',
    title='Card avec actions'
)

# Ajouter des boutons au footer
footer_box = BoxLayout(spacing=dp(8))
btn1 = UButton(text='Action 1', color='green', variant='solid')
btn2 = UButton(text='Action 2', color='green', variant='ghost')
footer_box.add_widget(btn1)
footer_box.add_widget(btn2)

card.add_footer(footer_box)
```

### Card interactive

```python
# Clickable
card = UCard(
    color='purple',
    variant='elevated',
    title='Clickable Card',
    clickable=True,
    on_click=lambda card: print('Card clicked!')
)

# Selectable
card = UCard(
    color='orange',
    variant='outlined',
    title='Selectable Card',
    selectable=True,
    on_select=lambda card, selected: print(f'Selected: {selected}')
)

# Both
card = UCard(
    color='pink',
    variant='soft',
    title='Interactive Card',
    clickable=True,
    selectable=True,
    on_click=lambda card: print('Clicked!'),
    on_select=lambda card, selected: print(f'Selected: {selected}')
)
```

### Card avec loading

```python
card = UCard(
    color='cyan',
    variant='elevated',
    title='Loading Card',
    loading=True  # Affiche le spinner
)

# Toggle loading
card.loading = False  # Cache le spinner
```

### Card avec badge

```python
card = UCard(
    color='blue',
    variant='soft',
    title='Nouvelle fonctionnalité',
    description='Découvrez cette nouveauté',
    icon='star',
    badge='NEW',
    badge_color='red'  # Couleur personnalisée du badge
)
```

### Card avec image

```python
card = UCard(
    color='stone',
    variant='elevated',
    title='Card avec image',
    image='path/to/image.jpg',
    image_height=200
)
```

### Card avec avatar

```python
card = UCard(
    color='blue',
    variant='soft',
    title='John Doe',
    description='Développeur',
    avatar='path/to/avatar.jpg'
)
```

## Propriétés

### Apparence

| Propriété      | Type  | Défaut     | Description                             |
| -------------- | ----- | ---------- | --------------------------------------- |
| `color`        | str   | "stone"    | Couleur du thème                        |
| `variant`      | str   | "elevated" | Style: elevated, outlined, soft, filled |
| `radius`       | float | 10         | Rayon des coins                         |
| `card_padding` | str   | "medium"   | Padding: none, small, medium, large     |
| `border_width` | float | 1          | Largeur de la bordure                   |

### Contenu

| Propriété      | Type  | Défaut | Description         |
| -------------- | ----- | ------ | ------------------- |
| `title`        | str   | ""     | Titre de la card    |
| `description`  | str   | ""     | Description         |
| `icon`         | str   | ""     | Icône Lucide        |
| `avatar`       | str   | ""     | Source de l'avatar  |
| `badge`        | str   | ""     | Texte du badge      |
| `badge_color`  | str   | ""     | Couleur du badge    |
| `image`        | str   | ""     | Image de couverture |
| `image_height` | float | 200    | Hauteur de l'image  |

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

| Propriété   | Type     | Description                 |
| ----------- | -------- | --------------------------- |
| `on_click`  | callable | Appelé lors du clic         |
| `on_select` | callable | Appelé lors de la sélection |

## Méthodes

| Méthode               | Paramètres | Description                 |
| --------------------- | ---------- | --------------------------- |
| `add_content(widget)` | widget     | Ajoute un widget au contenu |
| `add_footer(widget)`  | widget     | Ajoute un widget au footer  |

## Variants

### Elevated

- Fond sombre avec élévation
- Bordure subtile
- Effet de "lift" au hover
- Idéal pour les cards principales

### Outlined

- Fond transparent
- Bordure colorée
- Minimaliste et élégant
- Idéal pour les cards secondaires

### Soft

- Fond coloré subtil
- Bordure légère
- Doux et moderne
- Idéal pour les notifications

### Filled

- Fond coloré
- Bordure subtile
- Accentué et visible
- Idéal pour les highlights

## Exemples d'utilisation

### Dashboard avec cards

```python
from kivy.uix.gridlayout import GridLayout

dashboard = GridLayout(cols=3, spacing=dp(16), padding=dp(16))

# Stats cards
stats = [
    ('users', 'Utilisateurs', '1,234', 'blue'),
    ('shopping-cart', 'Ventes', '5,678', 'green'),
    ('trending-up', 'Revenus', '$12,345', 'purple'),
]

for icon, title, value, color in stats:
    card = UCard(
        color=color,
        variant='soft',
        title=title,
        icon=icon,
        badge=value,
        badge_color=color
    )
    dashboard.add_widget(card)
```

### Liste de produits

```python
products = [
    {'name': 'Produit 1', 'price': '29.99€', 'image': 'product1.jpg'},
    {'name': 'Produit 2', 'price': '39.99€', 'image': 'product2.jpg'},
]

for product in products:
    card = UCard(
        color='stone',
        variant='elevated',
        title=product['name'],
        image=product['image'],
        badge=product['price'],
        badge_color='green',
        clickable=True,
        on_click=lambda c, p=product: show_product_details(p)
    )

    # Ajouter bouton d'achat
    buy_btn = UButton(
        text='Acheter',
        color='green',
        variant='solid',
        size_variant='sm'
    )
    card.add_footer(buy_btn)
```

### Profil utilisateur

```python
card = UCard(
    color='blue',
    variant='elevated',
    title='John Doe',
    description='Développeur Full Stack',
    avatar='avatar.jpg',
    badge='PRO',
    badge_color='gold'
)

# Informations
info = BoxLayout(orientation='vertical', spacing=dp(8))
info.add_widget(Label(text='📧 john@example.com'))
info.add_widget(Label(text='📍 Paris, France'))
card.add_content(info)

# Actions
actions = BoxLayout(spacing=dp(8))
actions.add_widget(UButton(text='Message', color='blue', variant='solid'))
actions.add_widget(UButton(text='Suivre', color='blue', variant='outline'))
card.add_footer(actions)
```

## Comparaison V1 vs V2

| Fonctionnalité      | V1              | V2                    |
| ------------------- | --------------- | --------------------- |
| Système de couleurs | Ancien          | ✅ V2                 |
| Icônes              | Try/except      | ✅ Intégré            |
| Loading             | Overlay basique | ✅ Avec spinner       |
| Hover               | Opacity simple  | ✅ Animations fluides |
| Padding             | Hardcodé        | ✅ Tokens (dp)        |
| Animations          | Basiques        | ✅ Courbes naturelles |
| Couleurs            | Inconsistantes  | ✅ Harmonisées        |

## Tests

Fichier de test : `tests/test_ucard_v2.py`

Le test démontre :

- ✅ 4 variants avec couleurs V2
- ✅ Différentes couleurs
- ✅ Interactivité (click, select, hover)
- ✅ Loading state avec spinner
- ✅ Structure complète (header, content, footer)
- ✅ Badges personnalisés

## Compatibilité

Les améliorations sont **100% rétrocompatibles**. L'ancien code continue de fonctionner sans modification tout en bénéficiant automatiquement :

- Des nouvelles couleurs V2
- Des animations améliorées
- Du padding responsive
- Des icônes Lucide

## Prochaines améliorations possibles

1. **Slots nommés** : Comme NuxtUI pour plus de flexibilité
2. **Actions intégrées** : Boutons d'action dans le header
3. **Collapse/Expand** : Card pliable
4. **Drag & Drop** : Réorganisation des cards
5. **Skeleton loading** : Placeholder pendant le chargement
6. **Animations d'entrée** : Fade in, slide in, etc.
7. **Responsive** : Adaptation automatique à la taille d'écran

## Conclusion

Le UCard V2 est maintenant un composant moderne, flexible et robuste qui s'intègre parfaitement avec le reste de KivyUI. Il offre une expérience utilisateur fluide et intuitive avec des animations naturelles et un design cohérent.

✅ **Status : COMPLETE**
