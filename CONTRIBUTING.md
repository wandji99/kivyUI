# 🤝 Contribuer à KivyUI

Merci de votre intérêt pour contribuer à KivyUI ! Ce guide vous aidera à démarrer.

## 📋 Table des matières

- [Code de conduite](#code-de-conduite)
- [Comment contribuer](#comment-contribuer)
- [Structure du projet](#structure-du-projet)
- [Développement](#développement)
- [Tests](#tests)
- [Documentation](#documentation)
- [Style de code](#style-de-code)
- [Processus de Pull Request](#processus-de-pull-request)

## 📜 Code de conduite

En participant à ce projet, vous acceptez de respecter notre code de conduite :

- Soyez respectueux et inclusif
- Acceptez les critiques constructives
- Concentrez-vous sur ce qui est meilleur pour la communauté
- Faites preuve d'empathie envers les autres membres

## 🎯 Comment contribuer

### Signaler un bug

1. Vérifiez que le bug n'a pas déjà été signalé dans les [Issues](https://github.com/votre-repo/kivyui/issues)
2. Créez une nouvelle issue avec le template "Bug Report"
3. Incluez :
   - Description claire du problème
   - Étapes pour reproduire
   - Comportement attendu vs actuel
   - Version de Python et Kivy
   - Captures d'écran si pertinent

### Proposer une fonctionnalité

1. Vérifiez que la fonctionnalité n'est pas déjà proposée
2. Créez une issue avec le template "Feature Request"
3. Décrivez :
   - Le problème que ça résout
   - La solution proposée
   - Des alternatives considérées
   - Des exemples d'utilisation

### Contribuer du code

1. **Fork** le repository
2. **Clone** votre fork
3. **Créez une branche** pour votre fonctionnalité
4. **Développez** votre contribution
5. **Testez** votre code
6. **Documentez** vos changements
7. **Commit** avec des messages clairs
8. **Push** vers votre fork
9. **Créez une Pull Request**

## 📁 Structure du projet

Consultez [ORGANIZATION.md](ORGANIZATION.md) pour la structure complète.

```
kivyui/
├── kivyui/          # Code source
│   ├── widgets/     # Widgets
│   ├── behaviors/   # Comportements
│   ├── icons/       # Système d'icônes
│   └── data/        # Ressources
├── docs/            # Documentation
├── tests/           # Tests
├── examples/        # Exemples
└── scripts/         # Utilitaires
```

## 🛠️ Développement

### Installation pour le développement

```bash
# Cloner votre fork
git clone https://github.com/votre-username/kivyui.git
cd kivyui

# Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# ou
.venv\Scripts\activate  # Windows

# Installer en mode développement
pip install -e .

# Installer les dépendances de développement
pip install black pytest pytest-cov
```

### Créer une branche

```bash
# Créer et basculer sur une nouvelle branche
git checkout -b feature/nom-de-la-fonctionnalite

# Ou pour un bug fix
git checkout -b fix/nom-du-bug
```

### Ajouter un nouveau widget

Consultez le guide détaillé : [docs/dev/ADD_WIDGET.md](docs/dev/ADD_WIDGET.md)

Checklist rapide :

- [ ] Créer `kivyui/widgets/uwidget.py`
- [ ] Implémenter les propriétés (color, variant, size_variant)
- [ ] Ajouter HoverBehavior si pertinent
- [ ] Exporter dans `kivyui/widgets/__init__.py`
- [ ] Créer `docs/widgets/UWidget.md`
- [ ] Créer `tests/test_widget.py`
- [ ] Ajouter à la démo dans `main.py`
- [ ] Mettre à jour `CHANGELOG.md`

### Modifier un widget existant

1. Consultez l'historique dans `docs/history/widgets/`
2. Modifiez le fichier du widget
3. Mettez à jour la documentation
4. Ajoutez/modifiez les tests
5. Testez visuellement avec la démo

## 🧪 Tests

### Lancer les tests

```bash
# Test individuel
python tests/test_button_modern.py

# Tous les tests (si pytest configuré)
pytest tests/

# Avec couverture
pytest --cov=kivyui tests/
```

### Créer un test

```python
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivyui.widgets import UWidget

class TestWidgetApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        # Test des variants
        for variant in ['solid', 'outline', 'ghost', 'soft']:
            widget = UWidget(
                color='blue',
                variant=variant,
                size_hint_x=None,
                width=200
            )
            layout.add_widget(widget)

        return layout

if __name__ == '__main__':
    TestWidgetApp().run()
```

### Tester visuellement

```bash
# Lancer la démo
python main.py

# Ou avec les scripts
./run_demo.sh      # Linux/Mac
run_demo.bat       # Windows
```

## 📚 Documentation

### Documenter un widget

Créez `docs/widgets/UWidget.md` :

```markdown
# UWidget

Description du widget.

## Propriétés

### color

- Type: `StringProperty`
- Défaut: `'blue'`
- Description: Couleur du widget

## Exemples

\`\`\`python
from kivyui.widgets import UWidget

widget = UWidget(color='blue', variant='solid')
\`\`\`

## Notes

Points importants à noter.
```

### Mettre à jour le CHANGELOG

Ajoutez vos changements dans `CHANGELOG.md` :

```markdown
## [Unreleased]

### Added

- **UWidget** : Nouveau widget pour [description]

### Changed

- **UButton** : Amélioration de [fonctionnalité]

### Fixed

- **UCard** : Correction de [bug]
```

## 🎨 Style de code

### Python

Nous utilisons **Black** pour le formatage :

```bash
# Formater le code
black kivyui/

# Vérifier sans modifier
black --check kivyui/
```

### Conventions

#### Nommage

```python
# Classes : PascalCase avec préfixe U
class UButton(Button):
    pass

# Fonctions/méthodes : snake_case
def update_style(self):
    pass

# Propriétés : snake_case
color = StringProperty('blue')
variant = OptionProperty('solid')

# Constantes : UPPER_SNAKE_CASE
DEFAULT_COLOR = 'blue'
```

#### Docstrings

```python
def create_widget(text, color='blue', variant='solid'):
    """
    Crée un widget avec les paramètres spécifiés.

    Args:
        text (str): Texte du widget
        color (str): Couleur ('blue', 'green', etc.)
        variant (str): Variant de style

    Returns:
        UWidget: Instance du widget créé

    Example:
        >>> widget = create_widget('Hello', color='green')
    """
    pass
```

#### Imports

```python
# Standard library
import os
import sys

# Third party
from kivy.app import App
from kivy.uix.button import Button
from kivy.properties import StringProperty

# Local
from kivyui.data.colors import get_color
from kivyui.behaviors import HoverBehavior
```

### Bonnes pratiques

#### ✅ À faire

```python
# Utiliser les Property de Kivy
color = StringProperty('blue')

# Binder les propriétés
self.bind(color=self.update_style)

# Grouper les mises à jour
def update_style(self, *args):
    # Tout mettre à jour en une fois
    pass

# Documenter les méthodes publiques
def public_method(self):
    """Documentation claire."""
    pass
```

#### ❌ À éviter

```python
# Attributs Python normaux pour les propriétés réactives
self.color = 'blue'  # Utiliser StringProperty à la place

# Bindings multiples séparés
self.bind(color=self.update_color)
self.bind(variant=self.update_variant)
# Préférer : self.bind(color=self.update_style, variant=self.update_style)

# Méthodes sans documentation
def complex_method(self):
    # Code complexe sans explication
    pass
```

## 🔄 Processus de Pull Request

### Avant de soumettre

- [ ] Le code fonctionne et a été testé
- [ ] Les tests passent
- [ ] Le code est formaté avec Black
- [ ] La documentation est à jour
- [ ] Le CHANGELOG est mis à jour
- [ ] Les commits sont clairs et atomiques

### Créer la Pull Request

1. **Push** votre branche vers votre fork
2. Allez sur le repository original
3. Cliquez sur "New Pull Request"
4. Sélectionnez votre branche
5. Remplissez le template :
   - Description des changements
   - Type de changement (feature, fix, docs, etc.)
   - Checklist complétée
   - Captures d'écran si pertinent

### Template de PR

```markdown
## Description

Brève description des changements.

## Type de changement

- [ ] Bug fix
- [ ] Nouvelle fonctionnalité
- [ ] Breaking change
- [ ] Documentation

## Checklist

- [ ] Code testé
- [ ] Tests passent
- [ ] Documentation mise à jour
- [ ] CHANGELOG mis à jour
- [ ] Code formaté avec Black

## Captures d'écran

Si applicable, ajoutez des captures d'écran.
```

### Revue de code

- Soyez patient, les revues prennent du temps
- Répondez aux commentaires de manière constructive
- Effectuez les changements demandés
- Remerciez les reviewers pour leur temps

### Après le merge

- Supprimez votre branche
- Mettez à jour votre fork
- Célébrez votre contribution ! 🎉

## 🎯 Domaines de contribution

### Code

- Nouveaux widgets
- Améliorations de widgets existants
- Corrections de bugs
- Optimisations de performance

### Documentation

- Guides d'utilisation
- Exemples de code
- Tutoriels
- Traductions

### Tests

- Nouveaux tests
- Amélioration de la couverture
- Tests d'intégration

### Design

- Nouvelles couleurs/thèmes
- Améliorations visuelles
- Animations
- Accessibilité

## 📧 Questions ?

- Ouvrez une [Discussion](https://github.com/votre-repo/kivyui/discussions)
- Consultez la [documentation](docs/INDEX.md)
- Rejoignez notre communauté

## 🙏 Remerciements

Merci à tous les contributeurs qui font vivre ce projet !

---

**Bonne contribution !** 🚀
