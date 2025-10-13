# 🚀 KivyUI - Démarrage rapide

Guide ultra-rapide pour démarrer avec KivyUI en 5 minutes.

## ⚡ Installation express

```bash
# Cloner le projet
git clone https://github.com/votre-repo/kivyui.git
cd kivyui

# Installer
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
pip install -e .

# Lancer la démo
python main.py
```

## 📚 Navigation de la documentation

```
📄 README.md                    → Vue d'ensemble du projet
📄 docs/INDEX.md                → 🌟 INDEX PRINCIPAL
📄 ORGANIZATION.md              → Structure du projet
📄 CONTRIBUTING.md              → Guide de contribution

📁 docs/guides/                 → Pour les utilisateurs
   ├── GETTING_STARTED.md       → Installation détaillée
   ├── DEMO.md                  → Guide de la démo
   └── COLORS.md                → Système de couleurs

📁 docs/dev/                    → Pour les développeurs
   ├── ARCHITECTURE.md          → Architecture du projet
   └── ADD_WIDGET.md            → Créer un nouveau widget

📁 docs/history/                → Historique du projet
   ├── widgets/                 → Évolution des widgets (39 fichiers)
   ├── icons/                   → Développement icônes (9 fichiers)
   └── sessions/                → Sessions de travail (2 fichiers)

📁 tests/                       → Tests (33 fichiers)
   └── README.md                → Guide des tests
```

## 💻 Premier widget en 30 secondes

```python
from kivy.app import App
from kivyui.widgets import UButton, UCard

class MyApp(App):
    def build(self):
        # Créer une carte
        card = UCard(variant='elevated', color='blue')

        # Ajouter un bouton
        button = UButton(
            text='Cliquez-moi !',
            color='green',
            variant='solid'
        )
        button.bind(on_release=lambda x: print('Cliqué !'))

        card.add_widget(button)
        return card

MyApp().run()
```

## 🎨 Widgets disponibles

### Contrôles

```python
from kivyui.widgets import (
    UButton,      # Boutons
    UTextInput,   # Champs texte
    USelect,      # Listes déroulantes
    UCheckbox,    # Cases à cocher
    UToggle,      # Interrupteurs
    USlider       # Curseurs
)
```

### Layout

```python
from kivyui.widgets import (
    UCard,        # Cartes
    UModal,       # Modales
    UTabs,        # Onglets
    UDrawer,      # Tiroirs
    USlideover    # Panneaux
)
```

### Feedback

```python
from kivyui.widgets import (
    UAlert,       # Alertes
    UBadge,       # Badges
    UToast,       # Notifications
    ULoading      # Chargement
)
```

### Navigation

```python
from kivyui.widgets import (
    UDropdown,    # Menus
    UPopover      # Popovers
)
```

### Données

```python
from kivyui.widgets import (
    UDataTable,   # Tableaux
    DatePicker    # Dates
)
```

## 🎨 Couleurs et variants

### 18 couleurs disponibles

```python
colors = [
    'green', 'blue', 'red', 'purple', 'orange',
    'cyan', 'pink', 'violet', 'indigo', 'teal',
    'emerald', 'lime', 'amber', 'yellow', 'rose',
    'stone', 'neutral', 'zinc'
]
```

### 4 variants de style

```python
# Fond plein
UButton(text='Solid', color='blue', variant='solid')

# Bordure uniquement
UButton(text='Outline', color='blue', variant='outline')

# Transparent
UButton(text='Ghost', color='blue', variant='ghost')

# Fond léger
UButton(text='Soft', color='blue', variant='soft')
```

## 📊 Exemple DataTable

```python
from kivyui.widgets import UDataTable

# Configuration
columns = [
    {'key': 'id', 'title': 'ID', 'width': 60},
    {'key': 'name', 'title': 'Nom', 'width': 150},
    {'key': 'email', 'title': 'Email', 'width': 200}
]

data = [
    {'id': 1, 'name': 'Alice', 'email': 'alice@example.com'},
    {'id': 2, 'name': 'Bob', 'email': 'bob@example.com'}
]

# Créer le tableau
table = UDataTable(
    columns=columns,
    data=data,
    selectable=True,
    sortable=True,
    paginated=True,
    rows_per_page=10
)
```

## 🎯 Exemples rapides

### Bouton avec callback

```python
button = UButton(text='Action', color='blue')
button.bind(on_release=lambda x: print('Action !'))
```

### Carte complète

```python
from kivyui.widgets import UCard, UCardHeader, UCardTitle, UCardContent

card = UCard(variant='elevated', color='green')

header = UCardHeader()
header.add_widget(UCardTitle(text='Titre'))
card.add_widget(header)

content = UCardContent()
content.add_widget(Label(text='Contenu'))
card.add_widget(content)
```

### Alerte

```python
from kivyui.widgets import create_success_alert

alert = create_success_alert(
    title='Succès !',
    description='Opération réussie',
    closable=True
)
```

### Modal

```python
from kivyui.widgets import UModal

modal = UModal(title='Mon Modal', closable=True)
modal.add_content(Label(text='Contenu du modal'))
modal.open()
```

### Toast

```python
from kivyui.widgets import toast

toast('Message de notification', color='green')
```

## 🔧 Créer un nouveau widget

```bash
# 1. Créer le fichier
touch kivyui/widgets/umywidget.py

# 2. Implémenter (voir docs/dev/ADD_WIDGET.md)

# 3. Ajouter à __init__.py
# 4. Créer la doc
# 5. Créer les tests
# 6. Ajouter à la démo
```

Voir le guide complet : [docs/dev/ADD_WIDGET.md](docs/dev/ADD_WIDGET.md)

## 🧪 Lancer les tests

```bash
# Test individuel
python tests/test_button_modern.py

# Test d'un widget
python tests/test_datatable_improved.py

# Démo interactive
python main.py
```

## 📚 Aller plus loin

### Documentation complète

- **[Index principal](docs/INDEX.md)** - Point d'entrée
- **[Architecture](docs/dev/ARCHITECTURE.md)** - Comprendre le projet
- **[Couleurs](docs/guides/COLORS.md)** - Système de couleurs
- **[Contribution](CONTRIBUTING.md)** - Contribuer

### Exemples

- `examples/quick_start.py` - Exemple de base
- `examples/icons_demo.py` - Démo des icônes
- `main.py` - Démo complète

### Historique

- `docs/history/widgets/` - Évolution des widgets
- `docs/history/icons/` - Développement des icônes
- `CHANGELOG.md` - Versions

## 🎯 Checklist premier projet

- [ ] Installation effectuée
- [ ] Démo lancée et explorée
- [ ] Premier widget créé
- [ ] Documentation lue
- [ ] Tests lancés
- [ ] Couleurs testées
- [ ] Variants explorés

## 💡 Astuces

### Déboguer un widget

```python
# Activer les logs
import logging
logging.basicConfig(level=logging.DEBUG)

# Afficher les propriétés
print(widget.color, widget.variant)
```

### Changer les couleurs dynamiquement

```python
button = UButton(text='Bouton', color='blue')

# Changer la couleur
button.color = 'green'  # Mise à jour automatique !
```

### Animations personnalisées

```python
from kivy.animation import Animation

# Animer une propriété
Animation(opacity=0, duration=0.3).start(widget)
```

## 🆘 Besoin d'aide ?

1. **Documentation** : [docs/INDEX.md](docs/INDEX.md)
2. **Exemples** : Dossier `examples/`
3. **Tests** : Dossier `tests/` pour voir comment utiliser les widgets
4. **Issues** : Ouvrir une issue sur GitHub
5. **Démo** : `python main.py` pour voir tous les widgets

## 🎉 Prêt à commencer !

```bash
# Lancer la démo
python main.py

# Créer votre première app
python examples/quick_start.py

# Explorer la documentation
cat docs/INDEX.md
```

---

**Bon développement avec KivyUI !** 🚀

Pour plus de détails, consultez la [documentation complète](docs/INDEX.md).
