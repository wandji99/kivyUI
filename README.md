# 🎨 KivyUI - Bibliothèque de widgets modernes pour Kivy, inspiré du travail de El3phanten

Une bibliothèque complète de widgets modernes pour Kivy, inspirée de NuxtUI.

## ✨ Fonctionnalités

- 🎯 **17+ widgets modernes** : Boutons, cartes, modals, toggles, badges, alertes, tableaux, etc.
- 🎨 **18 thèmes de couleurs** : Palette complète avec variants
- 🔄 **Animations fluides** : Transitions et effets hover
- 📱 **Design responsive** : Adapté à différentes tailles d'écran
- 🛠️ **API simple** : Facile à utiliser et à personnaliser
- � **\*Tableaux avancés** : Tri automatique, pagination, loading state
- 📚 **Documentation complète** : Exemples et guides détaillés

## 🚀 Installation

```bash
# Cloner le repository
git clone https://github.com/votre-repo/kivyui.git
cd kivyui

# Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# ou
.venv\Scripts\activate  # Windows

# Installer les dépendances
pip install -e .
```

> 💡 **Démarrage ultra-rapide** : Consultez [QUICK_START.md](QUICK_START.md) pour être opérationnel en 5 minutes !

## 🎮 Démo interactive

Lancez la démo pour voir tous les widgets en action :

```bash
# Linux/Mac
./run_demo.sh

# Windows
run_demo.bat

# Ou directement
python main.py
```

La démo présente tous les widgets avec leurs variants, couleurs et fonctionnalités.

## 📦 Widgets disponibles

### Contrôles de formulaire

- **UButton** - Boutons avec variants et icônes
- **UTextInput** - Champs de texte avec validation
- **USelect** - Listes déroulantes
- **UCheckbox** - Cases à cocher avec groupes
- **USlider** - Curseurs de valeurs
- **UToggle** - Interrupteurs animés

### Layout et structure

- **UCard** - Cartes avec header/content/footer
- **UModal** - Fenêtres modales
- **UTabs** - Navigation par onglets

### Feedback et indicateurs

- **UAlert** - Messages et notifications
- **UBadge** - Badges et indicateurs

### Affichage de données

- **UDataTable** - Tableaux de données interactifs avec tri, pagination et loading
- **DatePicker** - Sélecteur de dates

### Navigation

- **UDropDown** - Menus déroulants

## 💻 Usage rapide

### Exemple 1 : Bouton et carte

```python
from kivy.app import App
from kivyui.widgets import UButton, UCard

class MyApp(App):
    def build(self):
        # Créer un bouton
        button = UButton(
            text='Cliquez-moi',
            color='blue',
            variant='solid'
        )
        button.bind(on_release=self.on_button_click)

        # Créer une carte
        card = UCard(variant='elevated', color='green')
        card.add_widget(button)

        return card

    def on_button_click(self, instance):
        print('Bouton cliqué!')

MyApp().run()
```

### Exemple 2 : Tableau de données

```python
from kivyui.widgets import UDataTable

# Configuration
columns = [
    {'key': 'id', 'title': 'ID', 'width': 60, 'align': 'center'},
    {'key': 'name', 'title': 'Nom', 'width': 150},
    {'key': 'email', 'title': 'Email', 'width': 200}
]

data = [
    {'id': 1, 'name': 'Alice', 'email': 'alice@example.com'},
    {'id': 2, 'name': 'Bob', 'email': 'bob@example.com'}
]

# Créer le tableau avec pagination
table = UDataTable(
    columns=columns,
    data=data,
    selectable=True,
    sortable=True,
    paginated=True,
    rows_per_page=10
)
```

## 🎨 Système de couleurs

18 thèmes disponibles :

```python
colors = [
    'green', 'blue', 'red', 'purple', 'orange',
    'cyan', 'pink', 'violet', 'indigo', 'teal',
    'emerald', 'lime', 'amber', 'yellow', 'rose',
    'stone', 'neutral', 'zinc'
]
```

Chaque couleur a 4 variants :

- `fill` - Couleur de remplissage
- `font` - Couleur du texte
- `fill_hover` - Couleur au survol
- `outline_hover` - Couleur de bordure au survol

## 📖 Documentation

Documentation complète disponible dans le dossier `docs/` :

- **[📚 Index de la documentation](docs/INDEX.md)** - Point d'entrée principal
- [🚀 Guide de démarrage](docs/guides/GETTING_STARTED.md) - Installation et premiers pas
- [🎮 Guide de la démo](docs/guides/DEMO.md) - Démo interactive
- [🎨 Système de couleurs](docs/guides/COLORS.md) - Palette et variants
- [📦 Documentation des widgets](docs/widgets/) - Guide par widget
- [🏗️ Architecture](docs/dev/ARCHITECTURE.md) - Structure du projet
- [📜 Historique](docs/history/) - Évolution du projet

## 🛠️ Développement

### Structure du projet

```
kivyui/
├── kivyui/
│   ├── widgets/        # Tous les widgets
│   ├── behaviors/      # Comportements réutilisables
│   └── data/          # Couleurs et ressources
├── docs/              # Documentation
├── examples/          # Exemples d'utilisation
├── main.py           # Démo interactive
└── tests/            # Tests unitaires
```

### Ajouter un nouveau widget

1. Créer le fichier dans `kivyui/widgets/`
2. Implémenter le widget avec les propriétés Kivy
3. Ajouter l'export dans `kivyui/widgets/__init__.py`
4. Créer la documentation dans `docs/widgets/`
5. Ajouter un exemple dans la démo

## 🧪 Tests

```bash
# Lancer les tests
pytest

# Avec couverture
pytest --cov=kivyui
```

## 🤝 Contribution

Les contributions sont les bienvenues ! Pour contribuer :

1. Fork le projet
2. Créer une branche (`git checkout -b feature/amazing-widget`)
3. Commit vos changements (`git commit -m 'Add amazing widget'`)
4. Push vers la branche (`git push origin feature/amazing-widget`)
5. Ouvrir une Pull Request

## 📝 Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

## 🙏 Remerciements

- Inspiré par [NuxtUI](https://ui.nuxt.com/)
- Construit avec [Kivy](https://kivy.org/)
- Palette de couleurs basée sur [Tailwind CSS](https://tailwindcss.com/)

## 📧 Contact

Pour toute question ou suggestion, n'hésitez pas à ouvrir une issue sur GitHub.

---

**Fait avec ❤️ pour la communauté Kivy**
