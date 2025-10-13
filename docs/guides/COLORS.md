# 🎨 Système de couleurs KivyUI

KivyUI propose un système de couleurs complet inspiré de Tailwind CSS et NuxtUI.

## 📊 Palette de couleurs

### 18 thèmes disponibles

```python
colors = [
    'green', 'blue', 'red', 'purple', 'orange',
    'cyan', 'pink', 'violet', 'indigo', 'teal',
    'emerald', 'lime', 'amber', 'yellow', 'rose',
    'stone', 'neutral', 'zinc'
]
```

### Couleurs par catégorie

#### Couleurs primaires

- **blue** - Bleu principal
- **green** - Vert succès
- **red** - Rouge erreur
- **orange** - Orange avertissement

#### Couleurs secondaires

- **purple** - Violet
- **cyan** - Cyan
- **pink** - Rose
- **violet** - Violet foncé
- **indigo** - Indigo
- **teal** - Bleu-vert

#### Couleurs vives

- **emerald** - Émeraude
- **lime** - Citron vert
- **amber** - Ambre
- **yellow** - Jaune
- **rose** - Rose vif

#### Couleurs neutres

- **stone** - Pierre
- **neutral** - Neutre
- **zinc** - Zinc

## 🎯 Variants de couleur

Chaque couleur possède 4 variants :

### 1. `fill` - Couleur de remplissage

Utilisée pour le fond des widgets en mode solid/filled.

```python
button = UButton(text='Bouton', color='blue', variant='solid')
# Utilise blue.fill pour le fond
```

### 2. `font` - Couleur du texte

Couleur du texte qui contraste avec le fond.

```python
# Le texte sera automatiquement en blue.font
```

### 3. `fill_hover` - Couleur au survol

Couleur du fond lors du survol de la souris.

```python
# Au survol, le fond devient blue.fill_hover
```

### 4. `outline_hover` - Couleur de bordure au survol

Couleur de la bordure lors du survol.

```python
button = UButton(text='Bouton', color='blue', variant='outline')
# La bordure devient blue.outline_hover au survol
```

## 💡 Utilisation

### Dans les widgets

```python
from kivyui.widgets import UButton, UCard, UAlert

# Bouton bleu
button = UButton(text='Cliquez', color='blue')

# Carte verte
card = UCard(color='green', variant='elevated')

# Alerte rouge
alert = UAlert(title='Erreur', color='red')
```

### Variants de style

Les widgets supportent différents variants qui utilisent les couleurs différemment :

#### solid

```python
UButton(text='Solid', color='blue', variant='solid')
# Fond: blue.fill, Texte: blue.font
```

#### outline

```python
UButton(text='Outline', color='blue', variant='outline')
# Fond: transparent, Bordure: blue.fill, Texte: blue.fill
```

#### ghost

```python
UButton(text='Ghost', color='blue', variant='ghost')
# Fond: transparent, Texte: blue.fill
# Au survol: Fond: blue.fill (opacity 0.1)
```

#### soft

```python
UButton(text='Soft', color='blue', variant='soft')
# Fond: blue.fill (opacity 0.2), Texte: blue.fill
```

## 🎨 Personnalisation

### Accéder aux couleurs

```python
from kivyui.data.colors import get_color

# Obtenir une couleur spécifique
blue_fill = get_color('blue', 'fill')
blue_hover = get_color('blue', 'fill_hover')
```

### Définir des couleurs personnalisées

```python
from kivyui.data.colors import COLORS

# Ajouter une couleur personnalisée
COLORS['custom'] = {
    'fill': (0.2, 0.4, 0.8, 1),
    'font': (1, 1, 1, 1),
    'fill_hover': (0.3, 0.5, 0.9, 1),
    'outline_hover': (0.2, 0.4, 0.8, 1)
}

# Utiliser la couleur personnalisée
button = UButton(text='Custom', color='custom')
```

## 📋 Exemples par contexte

### Succès

```python
UButton(text='Valider', color='green')
UAlert(title='Succès', color='green')
```

### Information

```python
UButton(text='Info', color='blue')
UAlert(title='Information', color='blue')
```

### Avertissement

```python
UButton(text='Attention', color='orange')
UAlert(title='Avertissement', color='orange')
```

### Erreur

```python
UButton(text='Erreur', color='red')
UAlert(title='Erreur', color='red')
```

### Neutre

```python
UButton(text='Annuler', color='stone')
UCard(color='neutral')
```

## 🎯 Bonnes pratiques

1. **Cohérence** : Utilisez les mêmes couleurs pour les mêmes types d'actions
2. **Contraste** : Assurez-vous que le texte est lisible sur le fond
3. **Accessibilité** : Testez avec différents modes de vision
4. **Hiérarchie** : Utilisez les variants pour créer une hiérarchie visuelle

### Hiérarchie des boutons

```python
# Action principale
UButton(text='Confirmer', color='blue', variant='solid')

# Action secondaire
UButton(text='Annuler', color='stone', variant='outline')

# Action tertiaire
UButton(text='Plus d\'options', color='stone', variant='ghost')
```

## 📊 Tableau de référence

| Couleur       | Usage recommandé      | Contexte                 |
| ------------- | --------------------- | ------------------------ |
| green         | Succès, validation    | Actions positives        |
| blue          | Information, primaire | Actions principales      |
| red           | Erreur, danger        | Actions destructives     |
| orange        | Avertissement         | Actions à risque         |
| purple        | Spécial, premium      | Fonctionnalités avancées |
| stone/neutral | Neutre, secondaire    | Actions neutres          |

---

Pour plus d'exemples, consultez la [démo interactive](DEMO.md).
