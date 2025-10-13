# 🏗️ Architecture KivyUI

Ce document décrit l'architecture et l'organisation du projet KivyUI.

## 📁 Structure du projet

```
kivyui/
├── kivyui/                 # Package principal
│   ├── __init__.py        # Exports publics
│   ├── widgets/           # Tous les widgets
│   ├── behaviors/         # Comportements réutilisables
│   ├── icons/            # Système d'icônes
│   └── data/             # Données (couleurs, fonts)
├── docs/                  # Documentation
│   ├── guides/           # Guides utilisateur
│   ├── widgets/          # Doc par widget
│   ├── history/          # Historique développement
│   └── dev/              # Doc développeurs
├── tests/                 # Tests
├── examples/              # Exemples d'utilisation
├── scripts/               # Scripts utilitaires
├── main.py               # Démo interactive
└── pyproject.toml        # Configuration du projet
```

## 🎯 Principes de conception

### 1. Modularité

Chaque widget est indépendant et peut être utilisé seul.

### 2. Cohérence

Tous les widgets partagent :

- Système de couleurs commun
- Variants de style similaires
- API cohérente

### 3. Extensibilité

Facile d'ajouter de nouveaux widgets ou comportements.

### 4. Performance

Optimisé pour des interfaces fluides.

## 🧩 Composants principaux

### 1. Widgets (`kivyui/widgets/`)

Chaque widget hérite de widgets Kivy de base et ajoute :

- Propriétés de style (color, variant)
- Animations
- Comportements interactifs

#### Structure type d'un widget

```python
from kivy.uix.button import Button
from kivy.properties import StringProperty, OptionProperty
from kivyui.data.colors import get_color

class UButton(Button):
    # Propriétés personnalisées
    color = StringProperty('blue')
    variant = OptionProperty('solid', options=['solid', 'outline', 'ghost', 'soft'])

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(color=self.update_style)
        self.bind(variant=self.update_style)
        self.update_style()

    def update_style(self, *args):
        # Appliquer les couleurs selon le variant
        pass
```

### 2. Behaviors (`kivyui/behaviors/`)

Comportements réutilisables qui peuvent être mixés avec n'importe quel widget.

#### HoverBehavior

```python
from kivyui.behaviors import HoverBehavior

class MyWidget(HoverBehavior, Widget):
    def on_enter(self):
        # Appelé quand la souris entre
        pass

    def on_leave(self):
        # Appelé quand la souris sort
        pass
```

### 3. Système de couleurs (`kivyui/data/colors.py`)

Gère toutes les couleurs du projet.

```python
COLORS = {
    'blue': {
        'fill': (0.2, 0.4, 0.8, 1),
        'font': (1, 1, 1, 1),
        'fill_hover': (0.3, 0.5, 0.9, 1),
        'outline_hover': (0.2, 0.4, 0.8, 1)
    },
    # ... autres couleurs
}

def get_color(color_name, variant='fill'):
    return COLORS.get(color_name, {}).get(variant, (0.5, 0.5, 0.5, 1))
```

### 4. Système d'icônes (`kivyui/icons/`)

#### IconFont (`icon_font.py`)

Gère le chargement et l'accès aux icon fonts.

#### IconWidget (`icon_widget.py`)

Widget pour afficher des icônes.

```python
from kivyui.icons import IconWidget

icon = IconWidget(icon='check', color='green', size=24)
```

## 🔄 Flux de données

### 1. Création d'un widget

```
Utilisateur crée widget
    ↓
__init__() appelé
    ↓
Propriétés initialisées
    ↓
Bindings créés (color, variant, etc.)
    ↓
update_style() appelé
    ↓
Canvas mis à jour
    ↓
Widget affiché
```

### 2. Changement de propriété

```
Propriété modifiée (ex: color='red')
    ↓
Callback déclenché (via bind)
    ↓
update_style() appelé
    ↓
Nouvelles couleurs calculées
    ↓
Canvas mis à jour
    ↓
Animation si nécessaire
    ↓
Widget re-rendu
```

### 3. Interaction utilisateur

```
Événement souris/touch
    ↓
HoverBehavior détecte
    ↓
on_enter() ou on_leave()
    ↓
État hover mis à jour
    ↓
Couleurs hover appliquées
    ↓
Animation de transition
    ↓
Feedback visuel
```

## 🎨 Système de variants

Chaque widget supporte plusieurs variants qui changent son apparence :

### Variants de boutons

```python
# solid - Fond plein
background: color.fill
text: color.font

# outline - Bordure uniquement
background: transparent
border: color.fill
text: color.fill

# ghost - Transparent
background: transparent
text: color.fill
hover_background: color.fill (opacity 0.1)

# soft - Fond léger
background: color.fill (opacity 0.2)
text: color.fill
```

### Variants de cartes

```python
# elevated - Avec ombre
background: dark
shadow: yes

# outlined - Avec bordure
background: dark
border: color.fill

# filled - Fond coloré
background: color.fill
text: color.font
```

## 🔌 Système de plugins

### Ajouter un nouveau comportement

1. Créer le fichier dans `kivyui/behaviors/`
2. Hériter de `EventDispatcher` ou widget Kivy
3. Définir les événements personnalisés
4. Implémenter la logique

```python
from kivy.event import EventDispatcher

class MyBehavior(EventDispatcher):
    def __init__(self, **kwargs):
        self.register_event_type('on_custom_event')
        super().__init__(**kwargs)

    def on_custom_event(self):
        pass
```

### Ajouter un nouveau widget

Voir [ADD_WIDGET.md](ADD_WIDGET.md)

## 📊 Gestion des états

Les widgets KivyUI gèrent plusieurs états :

### États visuels

- Normal
- Hover (survol)
- Active (cliqué/sélectionné)
- Disabled (désactivé)
- Loading (chargement)

### États de données

- Empty (vide)
- Filled (rempli)
- Error (erreur)
- Valid (valide)

## 🎯 Performance

### Optimisations

1. **Canvas instructions** : Réutilisation des instructions canvas
2. **Bindings** : Minimiser les bindings inutiles
3. **Animations** : Utiliser Clock.schedule pour les animations
4. **Lazy loading** : Charger les ressources à la demande

### Bonnes pratiques

```python
# ✅ Bon - Binding unique
self.bind(color=self.update_style, variant=self.update_style)

# ❌ Mauvais - Bindings multiples
self.bind(color=self.update_style)
self.bind(variant=self.update_style)

# ✅ Bon - Mise à jour groupée
def update_style(self, *args):
    # Mettre à jour tout en une fois
    pass

# ❌ Mauvais - Mises à jour séparées
def update_color(self):
    pass
def update_variant(self):
    pass
```

## 🧪 Tests

### Structure des tests

```
tests/
├── test_button_modern.py      # Tests du bouton
├── test_card_improved.py      # Tests de la carte
└── test_all_widgets_icons.py  # Tests d'intégration
```

### Écrire un test

```python
from kivy.app import App
from kivyui.widgets import UButton

class TestApp(App):
    def build(self):
        return UButton(text='Test', color='blue')

if __name__ == '__main__':
    TestApp().run()
```

## 📚 Documentation

### Structure de la doc

```
docs/
├── INDEX.md              # Index principal
├── guides/              # Guides utilisateur
├── widgets/             # Doc par widget
├── dev/                 # Doc développeurs
└── history/             # Historique
```

### Documenter un widget

Chaque widget doit avoir :

1. Description
2. Propriétés
3. Exemples de code
4. Captures d'écran
5. Notes d'utilisation

## 🔄 Cycle de vie d'un widget

```
1. Création (__init__)
2. Configuration (propriétés)
3. Ajout au parent (add_widget)
4. Premier rendu (on_size, on_pos)
5. Interactions utilisateur
6. Mises à jour (propriétés changées)
7. Suppression (remove_widget)
```

## 🎯 Prochaines étapes

- [ ] Ajouter plus de widgets
- [ ] Améliorer les performances
- [ ] Ajouter des tests automatisés
- [ ] Créer un thème sombre/clair
- [ ] Ajouter l'accessibilité

---

Pour contribuer, consultez le [guide de contribution](../../CONTRIBUTING.md).
