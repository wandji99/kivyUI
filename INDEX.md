# 📚 KivyUI - Index principal

Bienvenue dans KivyUI ! Ce fichier vous guide vers toutes les ressources du projet.

## 🚀 Démarrage rapide

**Nouveau sur KivyUI ?** Commencez ici :

1. **[QUICK_START.md](QUICK_START.md)** ⚡ - Démarrage en 5 minutes
2. **[README.md](README.md)** - Vue d'ensemble du projet
3. **[docs/guides/GETTING_STARTED.md](docs/guides/GETTING_STARTED.md)** - Installation détaillée
4. **`python main.py`** - Lancer la démo interactive

## 📖 Documentation

### Pour les utilisateurs

| Document                                                         | Description                          |
| ---------------------------------------------------------------- | ------------------------------------ |
| [docs/INDEX.md](docs/INDEX.md)                                   | 🌟 Index complet de la documentation |
| [docs/guides/GETTING_STARTED.md](docs/guides/GETTING_STARTED.md) | Installation et premiers pas         |
| [docs/guides/DEMO.md](docs/guides/DEMO.md)                       | Guide de la démo interactive         |
| [docs/guides/COLORS.md](docs/guides/COLORS.md)                   | Système de couleurs (18 thèmes)      |
| [docs/icons.md](docs/icons.md)                                   | Système d'icônes                     |
| [docs/UDataTable.md](docs/UDataTable.md)                         | Documentation DataTable              |

### Pour les développeurs

| Document                                             | Description                |
| ---------------------------------------------------- | -------------------------- |
| [docs/dev/ARCHITECTURE.md](docs/dev/ARCHITECTURE.md) | Architecture du projet     |
| [docs/dev/ADD_WIDGET.md](docs/dev/ADD_WIDGET.md)     | Guide pour créer un widget |
| [CONTRIBUTING.md](CONTRIBUTING.md)                   | Guide de contribution      |
| [tests/README.md](tests/README.md)                   | Guide des tests            |
| [ORGANIZATION.md](ORGANIZATION.md)                   | Structure du projet        |

### Historique et évolution

| Document                                         | Description                           |
| ------------------------------------------------ | ------------------------------------- |
| [docs/history/README.md](docs/history/README.md) | Index de l'historique                 |
| [docs/history/widgets/](docs/history/widgets/)   | Évolution des widgets (39 fichiers)   |
| [docs/history/icons/](docs/history/icons/)       | Développement des icônes (9 fichiers) |
| [docs/history/sessions/](docs/history/sessions/) | Sessions de travail (2 fichiers)      |
| [CHANGELOG.md](CHANGELOG.md)                     | Historique des versions               |

## 🎨 Widgets disponibles

### Contrôles de formulaire (6)

- **UButton** - Boutons avec variants et icônes
- **UTextInput** - Champs de texte avec validation
- **USelect** - Listes déroulantes
- **UCheckbox** - Cases à cocher avec groupes
- **UToggle** - Interrupteurs animés
- **USlider** - Curseurs de valeurs

### Layout & Structure (5)

- **UCard** - Cartes avec header/content/footer
- **UModal** - Fenêtres modales
- **UTabs** - Navigation par onglets
- **UDrawer** - Tiroirs latéraux
- **USlideover** - Panneaux coulissants

### Feedback & Indicateurs (4)

- **UAlert** - Messages et alertes
- **UBadge** - Badges et indicateurs
- **UToast** - Notifications toast
- **ULoading** - Indicateurs de chargement

### Navigation (2)

- **UDropdown** - Menus déroulants
- **UPopover** - Popovers avec flèche

### Affichage de données (2)

- **UDataTable** - Tableaux avec tri, pagination, sélection
- **DatePicker** - Sélecteur de dates

## 🎯 Cas d'usage

### Je veux...

**...démarrer rapidement**
→ [QUICK_START.md](QUICK_START.md)

**...voir la démo**
→ `python main.py` ou [docs/guides/DEMO.md](docs/guides/DEMO.md)

**...installer le projet**
→ [docs/guides/GETTING_STARTED.md](docs/guides/GETTING_STARTED.md)

**...utiliser un widget**
→ [docs/INDEX.md](docs/INDEX.md) puis chercher le widget

**...comprendre les couleurs**
→ [docs/guides/COLORS.md](docs/guides/COLORS.md)

**...créer un nouveau widget**
→ [docs/dev/ADD_WIDGET.md](docs/dev/ADD_WIDGET.md)

**...comprendre l'architecture**
→ [docs/dev/ARCHITECTURE.md](docs/dev/ARCHITECTURE.md)

**...contribuer au projet**
→ [CONTRIBUTING.md](CONTRIBUTING.md)

**...lancer les tests**
→ [tests/README.md](tests/README.md)

**...voir l'historique**
→ [docs/history/README.md](docs/history/README.md)

## 📂 Structure du projet

```
kivyui/
├── 📄 README.md                    ← Vue d'ensemble
├── 📄 INDEX.md                     ← Ce fichier
├── 📄 QUICK_START.md               ← Démarrage rapide
├── 📄 CHANGELOG.md                 ← Versions
├── 📄 ORGANIZATION.md              ← Structure
├── 📄 CONTRIBUTING.md              ← Contribution
│
├── 📚 docs/                        ← Documentation complète
│   ├── INDEX.md                    ← Index principal
│   ├── guides/                     ← Guides utilisateur
│   ├── dev/                        ← Doc développeurs
│   └── history/                    ← Historique
│
├── 🧪 tests/                       ← Tests (33 fichiers)
├── 📦 kivyui/                      ← Package (17+ widgets)
├── 📝 examples/                    ← Exemples
├── 🔧 scripts/                     ← Utilitaires
└── 🚀 main.py                      ← Démo
```

Voir [ORGANIZATION.md](ORGANIZATION.md) pour plus de détails.

## 🎨 Système de couleurs

18 couleurs disponibles avec 4 variants chacune :

```python
colors = [
    'green', 'blue', 'red', 'purple', 'orange',
    'cyan', 'pink', 'violet', 'indigo', 'teal',
    'emerald', 'lime', 'amber', 'yellow', 'rose',
    'stone', 'neutral', 'zinc'
]

variants = ['solid', 'outline', 'ghost', 'soft']
```

Voir [docs/guides/COLORS.md](docs/guides/COLORS.md) pour plus de détails.

## 💻 Exemples rapides

### Bouton simple

```python
from kivyui.widgets import UButton

button = UButton(text='Cliquez-moi', color='blue', variant='solid')
```

### Carte avec contenu

```python
from kivyui.widgets import UCard, UCardHeader, UCardTitle

card = UCard(variant='elevated', color='green')
header = UCardHeader()
header.add_widget(UCardTitle(text='Ma carte'))
card.add_widget(header)
```

### Tableau de données

```python
from kivyui.widgets import UDataTable

table = UDataTable(
    columns=[
        {'key': 'id', 'title': 'ID', 'width': 60},
        {'key': 'name', 'title': 'Nom', 'width': 150}
    ],
    data=[
        {'id': 1, 'name': 'Alice'},
        {'id': 2, 'name': 'Bob'}
    ],
    sortable=True,
    paginated=True
)
```

Voir [QUICK_START.md](QUICK_START.md) pour plus d'exemples.

## 🧪 Tests

```bash
# Test individuel
python tests/test_button_modern.py

# Lancer la démo
python main.py
```

Voir [tests/README.md](tests/README.md) pour plus d'informations.

## 🤝 Contribution

Nous accueillons les contributions ! Consultez :

1. [CONTRIBUTING.md](CONTRIBUTING.md) - Guide complet
2. [docs/dev/ADD_WIDGET.md](docs/dev/ADD_WIDGET.md) - Créer un widget
3. [docs/dev/ARCHITECTURE.md](docs/dev/ARCHITECTURE.md) - Architecture

## 📊 Statistiques du projet

- **Widgets** : 17+
- **Couleurs** : 18 thèmes
- **Tests** : 33 fichiers
- **Documentation** : 60+ fichiers
- **Exemples** : 2 fichiers
- **Scripts** : 4 utilitaires

## 🔗 Liens rapides

| Lien                               | Description            |
| ---------------------------------- | ---------------------- |
| [README.md](README.md)             | Vue d'ensemble         |
| [QUICK_START.md](QUICK_START.md)   | Démarrage rapide       |
| [docs/INDEX.md](docs/INDEX.md)     | Documentation complète |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Contribuer             |
| [CHANGELOG.md](CHANGELOG.md)       | Versions               |
| [ORGANIZATION.md](ORGANIZATION.md) | Structure              |

## 📝 Fichiers de référence

### Documentation de l'organisation

- [ORGANIZATION.md](ORGANIZATION.md) - Structure complète du projet
- [DOCUMENTATION_SUMMARY.md](DOCUMENTATION_SUMMARY.md) - Résumé de l'organisation
- [REORGANIZATION_COMPLETE.md](REORGANIZATION_COMPLETE.md) - Détails de la réorganisation

### Guides de démarrage

- [QUICK_START.md](QUICK_START.md) - Démarrage en 5 minutes
- [docs/guides/GETTING_STARTED.md](docs/guides/GETTING_STARTED.md) - Installation complète

### Documentation technique

- [docs/dev/ARCHITECTURE.md](docs/dev/ARCHITECTURE.md) - Architecture
- [docs/dev/ADD_WIDGET.md](docs/dev/ADD_WIDGET.md) - Créer un widget

## 🆘 Besoin d'aide ?

1. **Documentation** : Consultez [docs/INDEX.md](docs/INDEX.md)
2. **Exemples** : Voir le dossier `examples/`
3. **Tests** : Regardez `tests/` pour voir comment utiliser les widgets
4. **Démo** : Lancez `python main.py`
5. **Issues** : Ouvrez une issue sur GitHub

## 🎉 Prêt à commencer !

```bash
# Installation rapide
git clone https://github.com/votre-repo/kivyui.git
cd kivyui
python -m venv .venv
source .venv/bin/activate
pip install -e .

# Lancer la démo
python main.py
```

---

**Bon développement avec KivyUI !** 🚀

Pour plus de détails, consultez la [documentation complète](docs/INDEX.md).
