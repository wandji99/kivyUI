# 🎨 Plan d'implémentation - Système d'icônes KivyUI

## 🎯 Objectif

Créer un système d'icônes moderne, léger et facile à utiliser pour KivyUI, basé sur **Lucide Icons**.

---

## 📦 Phase 1 : Préparation des ressources

### 1.1 Télécharger Lucide Icons

**Source :** https://lucide.dev/

**Fichiers nécessaires :**

- `lucide.ttf` - Font file (~150KB)
- `icons.json` - Mapping des noms d'icônes (depuis le repo GitHub)

**Commandes :**

```bash
# Télécharger la font
wget https://github.com/lucide-icons/lucide/releases/latest/download/lucide.ttf

# Télécharger le mapping (depuis le repo)
wget https://raw.githubusercontent.com/lucide-icons/lucide/main/packages/lucide-static/font/lucide.json
```

### 1.2 Structure des dossiers

```
kivyui/
├── icons/
│   ├── __init__.py              # API publique
│   ├── icon_font.py             # Gestion de la font
│   ├── icon_widget.py           # Widget Icon
│   ├── icon_names.py            # Constantes (généré)
│   └── icon_button.py           # Widget IconButton (optionnel)
├── data/
│   └── fonts/
│       ├── lucide.ttf           # Font Lucide
│       └── lucide_mapping.json  # Mapping nom → unicode
```

---

## 📝 Phase 2 : Implémentation du système de base

### 2.1 Gestion de la font (`icon_font.py`)

**Responsabilités :**

- Charger la font Lucide dans Kivy
- Gérer le mapping nom → caractère unicode
- Fournir une API pour obtenir les caractères

**Code minimal :**

```python
from kivy.core.text import LabelBase
from pathlib import Path
import json

class IconFont:
    """Gestionnaire de la font d'icônes Lucide"""

    FONT_NAME = 'LucideIcons'
    _font_loaded = False
    _icons_map = {}

    @classmethod
    def load(cls):
        """Charge la font et le mapping"""
        if cls._font_loaded:
            return

        # Charger la font
        font_path = Path(__file__).parent.parent / 'data' / 'fonts' / 'lucide.ttf'
        if not font_path.exists():
            raise FileNotFoundError(f"Font file not found: {font_path}")

        LabelBase.register(
            name=cls.FONT_NAME,
            fn_regular=str(font_path)
        )

        # Charger le mapping
        mapping_path = font_path.parent / 'lucide_mapping.json'
        if mapping_path.exists():
            with open(mapping_path, 'r', encoding='utf-8') as f:
                cls._icons_map = json.load(f)

        cls._font_loaded = True

    @classmethod
    def get(cls, name):
        """Obtient le caractère unicode pour une icône"""
        cls.load()

        # Normaliser le nom (enlever 'lucide-' si présent)
        name = name.replace('lucide-', '').replace('_', '-')

        # Chercher dans le mapping
        unicode_char = cls._icons_map.get(name)

        if unicode_char is None:
            print(f"Warning: Icon '{name}' not found")
            return '?'

        return unicode_char

    @classmethod
    def exists(cls, name):
        """Vérifie si une icône existe"""
        cls.load()
        name = name.replace('lucide-', '').replace('_', '-')
        return name in cls._icons_map

    @classmethod
    def list_icons(cls):
        """Liste toutes les icônes disponibles"""
        cls.load()
        return sorted(cls._icons_map.keys())

    @classmethod
    def search(cls, query):
        """Recherche des icônes par nom"""
        cls.load()
        query = query.lower()
        return [name for name in cls._icons_map.keys() if query in name.lower()]
```

### 2.2 Widget Icon (`icon_widget.py`)

**Responsabilités :**

- Widget Label spécialisé pour afficher des icônes
- Support de la taille, couleur, rotation
- API simple et intuitive

**Code minimal :**

```python
from kivy.uix.label import Label
from kivy.properties import StringProperty, NumericProperty, ListProperty
from kivyui.icons.icon_font import IconFont

class Icon(Label):
    """
    Widget pour afficher une icône Lucide

    Usage:
        icon = Icon('home', size=24, color=(1, 1, 1, 1))
    """

    icon_name = StringProperty('')
    icon_size = NumericProperty(24)
    icon_color = ListProperty([1, 1, 1, 1])

    def __init__(self, icon_name='', **kwargs):
        # Extraire les propriétés spécifiques avant super().__init__
        if 'size' in kwargs and isinstance(kwargs['size'], (int, float)):
            self.icon_size = kwargs.pop('size')

        if 'color' in kwargs and isinstance(kwargs['color'], (list, tuple)):
            self.icon_color = kwargs.pop('color')

        super().__init__(**kwargs)

        # Configuration du Label
        self.font_name = IconFont.FONT_NAME
        self.font_size = self.icon_size
        self.color = self.icon_color
        self.size_hint = (None, None)
        self.size = (self.icon_size, self.icon_size)

        # Définir l'icône
        if icon_name:
            self.icon_name = icon_name

        # Bindings
        self.bind(icon_name=self._update_icon)
        self.bind(icon_size=self._update_size)
        self.bind(icon_color=self._update_color)

        # Initialiser
        self._update_icon()

    def _update_icon(self, *args):
        """Met à jour le texte de l'icône"""
        if self.icon_name:
            self.text = IconFont.get(self.icon_name)

    def _update_size(self, *args):
        """Met à jour la taille"""
        self.font_size = self.icon_size
        self.size = (self.icon_size, self.icon_size)

    def _update_color(self, *args):
        """Met à jour la couleur"""
        self.color = self.icon_color
```

### 2.3 API publique (`__init__.py`)

**Responsabilités :**

- Exporter les classes principales
- Fournir des helpers pratiques

**Code minimal :**

```python
"""
KivyUI Icons - Système d'icônes basé sur Lucide Icons

Usage:
    from kivyui.icons import Icon, icon

    # Widget Icon
    my_icon = Icon('home', size=24, color=(1, 1, 1, 1))

    # Helper pour obtenir le caractère
    home_char = icon('home')
"""

from kivyui.icons.icon_font import IconFont
from kivyui.icons.icon_widget import Icon

# Helper function
def icon(name):
    """
    Helper pour obtenir le caractère unicode d'une icône

    Args:
        name: Nom de l'icône (ex: 'home', 'user', 'settings')

    Returns:
        str: Caractère unicode de l'icône

    Example:
        label = Label(text=icon('home'), font_name='LucideIcons')
    """
    return IconFont.get(name)

# Exports
__all__ = ['Icon', 'icon', 'IconFont']
```

---

## 🔧 Phase 3 : Génération du mapping

### 3.1 Script de conversion (`scripts/generate_icon_mapping.py`)

**Objectif :** Convertir le fichier JSON de Lucide en format utilisable par KivyUI

```python
#!/usr/bin/env python3
"""
Script pour générer le mapping des icônes Lucide
Convertit le format Lucide en format KivyUI
"""

import json
from pathlib import Path

def generate_mapping():
    """Génère le fichier de mapping des icônes"""

    # Chemins
    script_dir = Path(__file__).parent
    lucide_json = script_dir.parent / 'kivyui' / 'data' / 'fonts' / 'lucide.json'
    output_json = script_dir.parent / 'kivyui' / 'data' / 'fonts' / 'lucide_mapping.json'

    if not lucide_json.exists():
        print(f"Error: {lucide_json} not found")
        print("Please download lucide.json from Lucide repository")
        return

    # Charger le JSON Lucide
    with open(lucide_json, 'r', encoding='utf-8') as f:
        lucide_data = json.load(f)

    # Convertir en mapping simple nom → unicode
    mapping = {}

    for icon_name, icon_data in lucide_data.items():
        # Lucide utilise des codes unicode en hex
        if 'unicode' in icon_data:
            unicode_hex = icon_data['unicode']
            # Convertir hex en caractère
            unicode_char = chr(int(unicode_hex, 16))
            mapping[icon_name] = unicode_char

    # Sauvegarder
    with open(output_json, 'w', encoding='utf-8') as f:
        json.dump(mapping, f, ensure_ascii=False, indent=2)

    print(f"✓ Generated mapping with {len(mapping)} icons")
    print(f"✓ Saved to: {output_json}")

    # Afficher quelques exemples
    print("\nExamples:")
    for name in list(mapping.keys())[:5]:
        print(f"  {name}: {mapping[name]}")

if __name__ == '__main__':
    generate_mapping()
```

### 3.2 Génération des constantes (`scripts/generate_icon_constants.py`)

**Objectif :** Créer des constantes Python pour l'autocomplétion IDE

```python
#!/usr/bin/env python3
"""
Script pour générer les constantes d'icônes
Permet l'autocomplétion dans l'IDE
"""

import json
from pathlib import Path

def generate_constants():
    """Génère le fichier icon_names.py avec les constantes"""

    # Chemins
    script_dir = Path(__file__).parent
    mapping_json = script_dir.parent / 'kivyui' / 'data' / 'fonts' / 'lucide_mapping.json'
    output_py = script_dir.parent / 'kivyui' / 'icons' / 'icon_names.py'

    if not mapping_json.exists():
        print(f"Error: {mapping_json} not found")
        print("Run generate_icon_mapping.py first")
        return

    # Charger le mapping
    with open(mapping_json, 'r', encoding='utf-8') as f:
        mapping = json.load(f)

    # Générer le code Python
    lines = [
        '"""',
        'Icon name constants for IDE autocompletion',
        'Auto-generated - Do not edit manually',
        '"""',
        '',
        'class Icons:',
        '    """Constants for all available Lucide icons"""',
        ''
    ]

    # Ajouter les constantes
    for icon_name in sorted(mapping.keys()):
        # Convertir kebab-case en UPPER_SNAKE_CASE
        const_name = icon_name.upper().replace('-', '_')
        lines.append(f"    {const_name} = '{icon_name}'")

    # Ajouter la liste complète
    lines.extend([
        '',
        '',
        '# List of all icon names',
        'ALL_ICONS = [',
    ])

    for icon_name in sorted(mapping.keys()):
        lines.append(f"    '{icon_name}',")

    lines.append(']')

    # Sauvegarder
    with open(output_py, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    print(f"✓ Generated constants for {len(mapping)} icons")
    print(f"✓ Saved to: {output_py}")

    # Afficher quelques exemples
    print("\nExamples:")
    for name in list(mapping.keys())[:5]:
        const_name = name.upper().replace('-', '_')
        print(f"  Icons.{const_name} = '{name}'")

if __name__ == '__main__':
    generate_constants()
```

---

## 🔌 Phase 4 : Intégration dans les widgets existants

### 4.1 UButton avec icônes

**Modifications dans `ubutton.py` :**

```python
from kivy.properties import StringProperty
from kivyui.icons import Icon

class UButton(HoverBehavior, ButtonBehavior, BoxLayout):
    # ... propriétés existantes ...

    # Nouvelle propriété
    icon = StringProperty('')
    icon_size = NumericProperty(20)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Ajouter l'icône si spécifiée
        if self.icon:
            self._add_icon()

    def _add_icon(self):
        """Ajoute l'icône au bouton"""
        icon_widget = Icon(
            self.icon,
            size=self.icon_size,
            color=self.text_color  # Même couleur que le texte
        )
        # Insérer avant le texte
        self.add_widget(icon_widget, index=len(self.children))
```

### 4.2 UTabs avec icônes

**Modifications dans `utabs.py` :**

```python
# Remplacer les emojis par des vraies icônes
from kivyui.icons import Icon

class UTab(HoverBehavior, ButtonBehavior, BoxLayout):
    icon = StringProperty('')  # Nom de l'icône Lucide

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        if self.icon:
            self._add_icon()

    def _add_icon(self):
        """Ajoute l'icône au tab"""
        icon_widget = Icon(
            self.icon,
            size=18,
            color=self.icon_color
        )
        self.add_widget(icon_widget, index=0)
```

### 4.3 Autres widgets

**Widgets à mettre à jour :**

- UAlert (icônes de type)
- UBadge (icônes optionnelles)
- UModal (icône de fermeture)
- UTextInput (icônes de validation)

---

## 📚 Phase 5 : Documentation et exemples

### 5.1 Documentation (`docs/icons.md`)

```markdown
# 🎨 Système d'icônes KivyUI

## Introduction

KivyUI utilise **Lucide Icons**, une bibliothèque moderne de 1000+ icônes.

## Installation

Les icônes sont incluses avec KivyUI, aucune installation supplémentaire nécessaire.

## Usage de base

### Widget Icon

\`\`\`python
from kivyui.icons import Icon

# Simple

icon = Icon('home')

# Avec options

icon = Icon('user', size=32, color=(0.2, 0.6, 1, 1))
\`\`\`

### Helper function

\`\`\`python
from kivyui.icons import icon
from kivy.uix.label import Label

# Obtenir le caractère unicode

home_char = icon('home')

# Utiliser dans un Label

label = Label(text=icon('home'), font_name='LucideIcons')
\`\`\`

### Avec constantes (autocomplétion)

\`\`\`python
from kivyui.icons import Icon
from kivyui.icons.icon_names import Icons

# Autocomplétion IDE

icon = Icon(Icons.HOME)
icon = Icon(Icons.USER)
icon = Icon(Icons.SETTINGS)
\`\`\`

## Intégration dans les widgets

### UButton

\`\`\`python
from kivyui.widgets import UButton

button = UButton(
text='Home',
icon='home',
color='blue'
)
\`\`\`

### UTabs

\`\`\`python
from kivyui.widgets import UTabs

tabs = UTabs()
tabs.add_tab('home', 'Home', content, icon='home')
tabs.add_tab('user', 'Profile', content, icon='user')
\`\`\`

## Icônes disponibles

Plus de 1000 icônes disponibles. Voir la liste complète sur [lucide.dev](https://lucide.dev/icons/)

### Catégories populaires

**Navigation:**

- home, menu, arrow-left, arrow-right, chevron-down, etc.

**Actions:**

- plus, minus, edit, trash, save, download, upload, etc.

**UI:**

- check, x, alert-circle, info, help-circle, etc.

**Utilisateur:**

- user, users, user-plus, user-check, etc.

**Fichiers:**

- file, folder, file-text, image, etc.

## Recherche d'icônes

\`\`\`python
from kivyui.icons import IconFont

# Lister toutes les icônes

all_icons = IconFont.list_icons()

# Rechercher

user_icons = IconFont.search('user')

# ['user', 'user-check', 'user-plus', 'user-x', 'users']

\`\`\`

## Personnalisation

### Taille

\`\`\`python
icon = Icon('home', size=16) # Petit
icon = Icon('home', size=24) # Normal
icon = Icon('home', size=32) # Grand
icon = Icon('home', size=48) # Très grand
\`\`\`

### Couleur

\`\`\`python

# RGBA

icon = Icon('home', color=(1, 0, 0, 1)) # Rouge

# Avec le système de couleurs KivyUI

from kivyui.data.colors import colors
icon = Icon('home', color=colors['blue']['fill'])
\`\`\`
```

### 5.2 Exemple complet (`examples/icons_demo.py`)

```python
"""
Démo du système d'icônes KivyUI
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.icons import Icon, IconFont
from kivyui.icons.icon_names import Icons
from kivyui.widgets import UButton, UCard

class IconsDemoApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))

        # Header
        layout.add_widget(Label(
            text='🎨 KivyUI Icons Demo',
            size_hint_y=None,
            height=dp(50),
            font_size='24sp',
            bold=True
        ))

        # Section 1: Icônes de base
        layout.add_widget(self.create_basic_icons_section())

        # Section 2: Icônes dans les widgets
        layout.add_widget(self.create_widgets_section())

        # Section 3: Recherche
        layout.add_widget(self.create_search_section())

        return layout

    def create_basic_icons_section(self):
        """Section avec des icônes de base"""
        card = UCard(variant='elevated')
        content = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(10))

        content.add_widget(Label(
            text='Icônes de base',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True
        ))

        # Grille d'icônes
        grid = GridLayout(cols=8, spacing=dp(15), size_hint_y=None)
        grid.bind(minimum_height=grid.setter('height'))

        icon_names = [
            'home', 'user', 'settings', 'search', 'bell',
            'mail', 'heart', 'star', 'check', 'x',
            'plus', 'minus', 'edit', 'trash', 'download'
        ]

        for name in icon_names:
            icon = Icon(name, size=32, color=(1, 1, 1, 1))
            grid.add_widget(icon)

        content.add_widget(grid)
        card.add_widget(content)

        return card

    def create_widgets_section(self):
        """Section avec des widgets utilisant des icônes"""
        card = UCard(variant='elevated')
        content = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(10))

        content.add_widget(Label(
            text='Icônes dans les widgets',
            size_hint_y=None,
            height=dp(30),
            font_size='18sp',
            bold=True
        ))

        # Boutons avec icônes
        buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))

        buttons.add_widget(UButton(text='Home', icon='home', color='blue'))
        buttons.add_widget(UButton(text='Profile', icon='user', color='green'))
        buttons.add_widget(UButton(text='Settings', icon='settings', color='purple'))

        content.add_widget(buttons)
        card.add_widget(content)

        return card

    def create_search_section(self):
        """Section de recherche d'icônes"""
        card = UCard(variant='elevated')
        content = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(10))

        content.add_widget(Label(
            text=f'Total: {len(IconFont.list_icons())} icônes disponibles',
            size_hint_y=None,
            height=dp(30),
            font_size='14sp'
        ))

        card.add_widget(content)
        return card

if __name__ == '__main__':
    IconsDemoApp().run()
```

---

## ✅ Phase 6 : Tests

### 6.1 Tests unitaires (`tests/test_icons.py`)

```python
import unittest
from kivyui.icons import Icon, icon, IconFont

class TestIconSystem(unittest.TestCase):

    def test_icon_font_loading(self):
        """Test que la font se charge correctement"""
        IconFont.load()
        self.assertTrue(IconFont._font_loaded)

    def test_icon_exists(self):
        """Test que les icônes communes existent"""
        common_icons = ['home', 'user', 'settings', 'search']
        for name in common_icons:
            self.assertTrue(IconFont.exists(name))

    def test_icon_get(self):
        """Test que icon() retourne un caractère"""
        char = icon('home')
        self.assertIsInstance(char, str)
        self.assertNotEqual(char, '?')

    def test_icon_widget(self):
        """Test que le widget Icon se crée correctement"""
        icon_widget = Icon('home', size=24)
        self.assertEqual(icon_widget.icon_name, 'home')
        self.assertEqual(icon_widget.icon_size, 24)

    def test_icon_search(self):
        """Test la recherche d'icônes"""
        results = IconFont.search('user')
        self.assertGreater(len(results), 0)
        self.assertTrue(any('user' in name for name in results))

if __name__ == '__main__':
    unittest.main()
```

---

## 📦 Phase 7 : Distribution

### 7.1 Mise à jour de `pyproject.toml`

```toml
[project]
name = "kivyui"
version = "0.2.0"  # Bump version
description = "Modern UI library for Kivy with icon support"
readme = "README.md"
requires-python = ">=3.13"
dependencies = [
    "kivy>=2.3.1",
    "python-dateutil>=2.9.0.post0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
]

# Include font files in package
[tool.setuptools.package-data]
kivyui = [
    "data/fonts/*.ttf",
    "data/fonts/*.json",
]
```

### 7.2 Mise à jour du README

```markdown
## ✨ Fonctionnalités

- 🎯 **17+ widgets modernes**
- 🎨 **18 thèmes de couleurs**
- 🔄 **Animations fluides**
- 📱 **Design responsive**
- **🎨 1000+ icônes Lucide** ← NOUVEAU
- 🛠️ **API simple**
```

---

## 📊 Checklist complète

### Préparation

- [ ] Télécharger `lucide.ttf`
- [ ] Télécharger `lucide.json`
- [ ] Créer la structure de dossiers

### Implémentation

- [ ] Créer `icon_font.py`
- [ ] Créer `icon_widget.py`
- [ ] Créer `__init__.py`
- [ ] Créer les scripts de génération
- [ ] Générer le mapping
- [ ] Générer les constantes

### Intégration

- [ ] Intégrer dans UButton
- [ ] Intégrer dans UTabs
- [ ] Intégrer dans UAlert
- [ ] Intégrer dans autres widgets

### Documentation

- [ ] Créer `docs/icons.md`
- [ ] Créer `examples/icons_demo.py`
- [ ] Mettre à jour le README
- [ ] Créer un guide de migration

### Tests

- [ ] Créer les tests unitaires
- [ ] Tester sur différentes plateformes
- [ ] Tester les performances

### Distribution

- [ ] Mettre à jour `pyproject.toml`
- [ ] Vérifier que les fonts sont incluses
- [ ] Tester l'installation
- [ ] Publier la nouvelle version

---

## 🎯 Résultat attendu

Après l'implémentation, les utilisateurs pourront :

```python
# Simple
from kivyui.icons import Icon
icon = Icon('home', size=24, color=(1, 1, 1, 1))

# Avec constantes
from kivyui.icons.icon_names import Icons
icon = Icon(Icons.HOME)

# Dans les widgets
button = UButton(text='Home', icon='home', color='blue')
tabs.add_tab('home', 'Home', content, icon='home')

# Helper
from kivyui.icons import icon
label = Label(text=icon('home'), font_name='LucideIcons')
```

---

## 📈 Estimation du temps

- **Phase 1 (Préparation):** 30 min
- **Phase 2 (Implémentation base):** 2-3 heures
- **Phase 3 (Génération mapping):** 1 heure
- **Phase 4 (Intégration widgets):** 2-3 heures
- **Phase 5 (Documentation):** 2 heures
- **Phase 6 (Tests):** 1-2 heures
- **Phase 7 (Distribution):** 1 heure

**Total estimé:** 10-13 heures

---

## 🚀 Prochaines étapes

1. Télécharger les ressources Lucide
2. Créer la structure de dossiers
3. Implémenter `icon_font.py`
4. Tester le chargement de la font
5. Implémenter `icon_widget.py`
6. Créer un exemple simple
7. Continuer selon le plan

---

**Prêt à commencer l'implémentation ?** 🎨
