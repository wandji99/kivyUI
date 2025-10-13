# ➕ Ajouter un nouveau widget à KivyUI

Guide complet pour créer et intégrer un nouveau widget dans KivyUI.

## 📋 Checklist

- [ ] Créer le fichier du widget
- [ ] Implémenter les propriétés de base
- [ ] Ajouter le support des couleurs et variants
- [ ] Implémenter les animations
- [ ] Ajouter à `__init__.py`
- [ ] Créer la documentation
- [ ] Créer des tests
- [ ] Ajouter à la démo
- [ ] Mettre à jour le CHANGELOG

## 🎯 Étape 1 : Créer le fichier du widget

Créez un nouveau fichier dans `kivyui/widgets/` :

```bash
touch kivyui/widgets/umywidget.py
```

## 📝 Étape 2 : Structure de base

```python
"""
UMyWidget - Description courte du widget
"""

from kivy.uix.boxlayout import BoxLayout  # ou autre widget de base
from kivy.properties import (
    StringProperty,
    OptionProperty,
    NumericProperty,
    BooleanProperty
)
from kivy.animation import Animation
from kivy.graphics import Color, RoundedRectangle

from kivyui.data.colors import get_color
from kivyui.behaviors.hoverbehavior import HoverBehavior


class UMyWidget(HoverBehavior, BoxLayout):
    """
    Widget personnalisé avec support des couleurs et variants KivyUI.

    Propriétés:
        color (str): Couleur du widget ('blue', 'green', etc.)
        variant (str): Variant de style ('solid', 'outline', 'ghost', 'soft')
        size_variant (str): Taille du widget ('small', 'medium', 'large')

    Exemple:
        >>> widget = UMyWidget(color='blue', variant='solid')
    """

    # Propriétés personnalisées
    color = StringProperty('blue')
    variant = OptionProperty('solid', options=['solid', 'outline', 'ghost', 'soft'])
    size_variant = OptionProperty('medium', options=['small', 'medium', 'large'])

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Configuration de base
        self.orientation = 'vertical'
        self.spacing = 10
        self.padding = [15, 10, 15, 10]

        # Bindings pour les mises à jour
        self.bind(
            color=self.update_style,
            variant=self.update_style,
            size_variant=self.update_size,
            size=self.update_canvas,
            pos=self.update_canvas
        )

        # Initialisation
        self.setup_canvas()
        self.update_size()
        self.update_style()

    def setup_canvas(self):
        """Configure les instructions canvas de base."""
        with self.canvas.before:
            self.bg_color = Color(rgba=(0.2, 0.4, 0.8, 1))
            self.bg_rect = RoundedRectangle(
                size=self.size,
                pos=self.pos,
                radius=[8]
            )

    def update_canvas(self, *args):
        """Met à jour la position et taille du canvas."""
        if hasattr(self, 'bg_rect'):
            self.bg_rect.size = self.size
            self.bg_rect.pos = self.pos

    def update_size(self, *args):
        """Met à jour les dimensions selon size_variant."""
        sizes = {
            'small': {'height': 30, 'padding': [10, 5, 10, 5]},
            'medium': {'height': 40, 'padding': [15, 10, 15, 10]},
            'large': {'height': 50, 'padding': [20, 15, 20, 15]}
        }

        size_config = sizes.get(self.size_variant, sizes['medium'])
        self.size_hint_y = None
        self.height = size_config['height']
        self.padding = size_config['padding']

    def update_style(self, *args):
        """Met à jour le style selon color et variant."""
        if not hasattr(self, 'bg_color'):
            return

        color_fill = get_color(self.color, 'fill')
        color_font = get_color(self.color, 'font')

        if self.variant == 'solid':
            self.bg_color.rgba = color_fill
            # Mettre à jour la couleur du texte si nécessaire

        elif self.variant == 'outline':
            self.bg_color.rgba = (0, 0, 0, 0)  # Transparent
            # Ajouter une bordure

        elif self.variant == 'ghost':
            self.bg_color.rgba = (0, 0, 0, 0)  # Transparent

        elif self.variant == 'soft':
            r, g, b, a = color_fill
            self.bg_color.rgba = (r, g, b, 0.2)  # Semi-transparent

    def on_enter(self):
        """Appelé quand la souris entre dans le widget."""
        color_hover = get_color(self.color, 'fill_hover')

        if self.variant == 'solid':
            Animation(
                bg_color=color_hover,
                duration=0.2,
                transition='out_cubic'
            ).start(self.bg_color)

    def on_leave(self):
        """Appelé quand la souris sort du widget."""
        self.update_style()


# Fonctions helper pour faciliter l'utilisation
def create_mywidget(text='', color='blue', variant='solid', **kwargs):
    """
    Crée un UMyWidget avec des paramètres simplifiés.

    Args:
        text (str): Texte du widget
        color (str): Couleur
        variant (str): Variant de style
        **kwargs: Autres paramètres

    Returns:
        UMyWidget: Instance du widget
    """
    return UMyWidget(color=color, variant=variant, **kwargs)
```

## 🎨 Étape 3 : Ajouter à l'export

Modifiez `kivyui/widgets/__init__.py` :

```python
from kivyui.widgets.umywidget import UMyWidget, create_mywidget

__all__ = [
    # ... autres widgets
    'UMyWidget',
    'create_mywidget',
]
```

## 📚 Étape 4 : Créer la documentation

Créez `docs/widgets/UMyWidget.md` :

```markdown
# UMyWidget

Description détaillée du widget.

## Propriétés

### color

- Type: `StringProperty`
- Défaut: `'blue'`
- Description: Couleur du widget

### variant

- Type: `OptionProperty`
- Options: `'solid'`, `'outline'`, `'ghost'`, `'soft'`
- Défaut: `'solid'`
- Description: Variant de style

## Exemples

### Exemple basique

\`\`\`python
from kivyui.widgets import UMyWidget

widget = UMyWidget(color='blue', variant='solid')
\`\`\`

### Avec tous les paramètres

\`\`\`python
widget = UMyWidget(
color='green',
variant='outline',
size_variant='large'
)
\`\`\`

## Variants

### solid

Fond plein avec la couleur sélectionnée.

### outline

Bordure colorée avec fond transparent.

### ghost

Transparent avec effet au survol.

### soft

Fond semi-transparent.

## Couleurs supportées

Toutes les 18 couleurs KivyUI sont supportées.

## Notes

- Le widget supporte HoverBehavior
- Animations fluides incluses
- Responsive selon size_variant
```

## 🧪 Étape 5 : Créer les tests

Créez `tests/test_mywidget.py` :

```python
"""
Test pour UMyWidget
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivyui.widgets import UMyWidget


class TestMyWidgetApp(App):
    def build(self):
        layout = BoxLayout(
            orientation='vertical',
            padding=20,
            spacing=15
        )

        # Test des variants
        for variant in ['solid', 'outline', 'ghost', 'soft']:
            widget = UMyWidget(
                color='blue',
                variant=variant,
                size_hint_x=None,
                width=200
            )
            layout.add_widget(widget)

        # Test des couleurs
        for color in ['green', 'red', 'purple', 'orange']:
            widget = UMyWidget(
                color=color,
                variant='solid',
                size_hint_x=None,
                width=200
            )
            layout.add_widget(widget)

        return layout


if __name__ == '__main__':
    TestMyWidgetApp().run()
```

## 🎮 Étape 6 : Ajouter à la démo

Modifiez `main.py` pour ajouter une section :

```python
def build_mywidget_section(self):
    """Section pour UMyWidget"""
    section = self.create_section()
    section.add_widget(self.create_title("UMyWidget - Mon nouveau widget"))

    section.add_widget(self.create_subtitle("Variants"))

    variants_box = BoxLayout(size_hint_y=None, height=50, spacing=10)
    for variant in ['solid', 'outline', 'ghost', 'soft']:
        widget = UMyWidget(
            color='blue',
            variant=variant,
            size_hint_x=None,
            width=150
        )
        variants_box.add_widget(widget)

    section.add_widget(variants_box)
    self.main_content.add_widget(section)
```

Et appelez-la dans `build()` :

```python
def build(self):
    # ... autres sections
    self.build_mywidget_section()
    # ...
```

## 📝 Étape 7 : Mettre à jour le CHANGELOG

Ajoutez dans `CHANGELOG.md` :

```markdown
## [Version] - Date

### Added

- **UMyWidget** : Nouveau widget pour [description]
  - Support des 18 couleurs
  - 4 variants (solid, outline, ghost, soft)
  - 3 tailles (small, medium, large)
  - Animations au survol
```

## ✅ Checklist finale

Avant de considérer le widget terminé :

- [ ] Le widget fonctionne avec toutes les couleurs
- [ ] Tous les variants sont implémentés
- [ ] Les animations sont fluides
- [ ] HoverBehavior fonctionne correctement
- [ ] La documentation est complète
- [ ] Les tests passent
- [ ] Le widget est dans la démo
- [ ] Le CHANGELOG est à jour
- [ ] Le code est commenté
- [ ] Les propriétés sont documentées

## 🎯 Bonnes pratiques

### 1. Nommage

- Préfixe `U` pour tous les widgets KivyUI
- CamelCase pour les classes
- snake_case pour les propriétés

### 2. Propriétés

- Toujours utiliser les Property de Kivy
- Binder les propriétés aux méthodes de mise à jour
- Valeurs par défaut sensées

### 3. Performance

- Minimiser les bindings
- Grouper les mises à jour
- Utiliser Animation pour les transitions

### 4. Cohérence

- Suivre le style des autres widgets
- Utiliser le système de couleurs existant
- Respecter les conventions de nommage

### 5. Documentation

- Docstrings pour toutes les méthodes publiques
- Exemples de code
- Notes d'utilisation

## 🐛 Débogage

### Problèmes courants

**Le widget ne s'affiche pas**

- Vérifier `size_hint` et `size`
- Vérifier que `setup_canvas()` est appelé
- Vérifier les couleurs (alpha > 0)

**Les couleurs ne changent pas**

- Vérifier les bindings
- Vérifier que `update_style()` est appelé
- Vérifier `get_color()` retourne les bonnes valeurs

**Les animations ne fonctionnent pas**

- Vérifier que HoverBehavior est bien hérité
- Vérifier `on_enter()` et `on_leave()`
- Vérifier les durées d'animation

## 📚 Ressources

- [Documentation Kivy](https://kivy.org/doc/stable/)
- [Kivy Properties](https://kivy.org/doc/stable/api-kivy.properties.html)
- [Kivy Animation](https://kivy.org/doc/stable/api-kivy.animation.html)
- [Architecture KivyUI](ARCHITECTURE.md)

---

Besoin d'aide ? Consultez les widgets existants comme exemples !
