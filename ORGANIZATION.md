# 📂 Organisation du projet KivyUI

Ce document décrit l'organisation complète du projet après restructuration.

## 🎯 Résumé de l'organisation

✅ **Documentation organisée** : 57 fichiers MD structurés  
✅ **Tests centralisés** : 33 fichiers de test dans `/tests/`  
✅ **Historique archivé** : 48 fichiers dans `/docs/history/`  
✅ **Guides accessibles** : Documentation utilisateur dans `/docs/guides/`

## 📁 Structure complète

```
kivyui/
├── 📄 README.md                    # Documentation principale
├── 📄 CHANGELOG.md                 # Historique des versions
├── 📄 ORGANIZATION.md              # Ce fichier
├── 📄 pyproject.toml               # Configuration du projet
├── 📄 main.py                      # Démo interactive
├── 📄 demo_config.py               # Configuration de la démo
│
├── 📦 kivyui/                      # Package principal
│   ├── __init__.py
│   ├── widgets/                    # 17+ widgets
│   │   ├── ubutton.py
│   │   ├── ucard.py
│   │   ├── udatatable.py
│   │   ├── utextinput.py
│   │   ├── uselect.py
│   │   ├── ucheckbox.py
│   │   ├── utoggle.py
│   │   ├── uslider.py
│   │   ├── ualert.py
│   │   ├── ubadge.py
│   │   ├── umodal.py
│   │   ├── utabs.py
│   │   ├── udrawer.py
│   │   ├── uslideover.py
│   │   ├── udropdown.py
│   │   ├── upopover.py
│   │   ├── utoast.py
│   │   ├── uloading.py
│   │   └── datepicker.py
│   │
│   ├── behaviors/                  # Comportements réutilisables
│   │   ├── __init__.py
│   │   └── hoverbehavior.py
│   │
│   ├── icons/                      # Système d'icônes
│   │   ├── __init__.py
│   │   ├── icon_font.py
│   │   └── icon_widget.py
│   │
│   └── data/                       # Ressources
│       ├── __init__.py
│       ├── colors.py               # Palette de 18 couleurs
│       ├── fonts/                  # Icon fonts
│       └── icons/                  # Ressources icônes
│
├── 📚 docs/                        # Documentation complète
│   ├── 📄 INDEX.md                 # ⭐ Point d'entrée principal
│   ├── 📄 README.md                # Vue d'ensemble
│   ├── 📄 icons.md                 # Doc système d'icônes
│   ├── 📄 UDataTable.md            # Doc détaillée DataTable
│   │
│   ├── 📖 guides/                  # Guides utilisateur
│   │   ├── GETTING_STARTED.md      # Installation et démarrage
│   │   ├── DEMO.md                 # Guide de la démo
│   │   └── COLORS.md               # Système de couleurs
│   │
│   ├── 🏗️ dev/                     # Documentation développeurs
│   │   ├── ARCHITECTURE.md         # Architecture du projet
│   │   └── ADD_WIDGET.md           # Guide création widget
│   │
│   ├── 📦 widgets/                 # Doc par widget
│   │   └── (à compléter)
│   │
│   ├── 📜 history/                 # Historique développement
│   │   ├── README.md               # Index de l'historique
│   │   │
│   │   ├── widgets/                # 39 fichiers d'historique
│   │   │   ├── UALERT_*.md         # Évolution UAlert
│   │   │   ├── UCARD_*.md          # Évolution UCard
│   │   │   ├── UDATATABLE_*.md     # Évolution UDataTable (12 fichiers)
│   │   │   ├── UDRAWER_*.md        # Évolution UDrawer
│   │   │   ├── UDROPDOWN_*.md      # Évolution UDropdown
│   │   │   ├── ULOADING_*.md       # Évolution ULoading
│   │   │   ├── UPOPOVER_*.md       # Évolution UPopover
│   │   │   ├── USELECT_*.md        # Évolution USelect
│   │   │   ├── UTABS_*.md          # Évolution UTabs
│   │   │   ├── UTEXTINPUT_*.md     # Évolution UTextInput
│   │   │   ├── UTOAST_*.md         # Évolution UToast
│   │   │   ├── UTOGGLE_*.md        # Évolution UToggle
│   │   │   ├── UCHECKBOX_*.md      # Évolution UCheckbox
│   │   │   └── DATEPICKER_*.md     # Évolution DatePicker
│   │   │
│   │   ├── icons/                  # 9 fichiers historique icônes
│   │   │   ├── ICONS_IMPLEMENTATION_PLAN.md
│   │   │   ├── ICONS_PHASE4_COMPLETE.md
│   │   │   ├── ICONS_PHASE5_COMPLETE.md
│   │   │   ├── ICONS_PROJECT_COMPLETE.md
│   │   │   ├── ICONS_INTEGRATION_COMPLETE.md
│   │   │   ├── ICONS_STATUS.md
│   │   │   ├── ICONS_README_UPDATE.md
│   │   │   ├── ICONS_EDIT_REFERENCE.md
│   │   │   └── ICONS_EDIT_FIX.md
│   │   │
│   │   ├── sessions/               # Résumés de sessions
│   │   │   ├── SESSION_SUMMARY.md
│   │   │   └── SESSION_FINALE.md
│   │   │
│   │   ├── FILES_CREATED.md
│   │   └── IMPLEMENTATION_SUMMARY.md
│   │
│   ├── 📊 analysis_results/        # Résultats d'analyse
│   │   └── analysis_summary.md
│   │
│   ├── 💡 examples/                # Exemples de code
│   │
│   ├── 🎨 assets/                  # Ressources visuelles
│   │   ├── diagrams/
│   │   └── screenshots/
│   │
│   ├── widget_scanner.py           # Outil d'analyse
│   ├── widget_analyzer.py          # Analyseur de widgets
│   └── widget_models.py            # Modèles de données
│
├── 🧪 tests/                       # Tests (33 fichiers)
│   ├── README.md                   # Guide des tests
│   ├── test_*_modern.py            # Tests versions modernes
│   ├── test_*_improved.py          # Tests améliorations
│   ├── test_*_quick.py             # Tests rapides
│   ├── test_*_debug.py             # Tests de débogage
│   ├── test_all_widgets_icons.py   # Tests d'intégration
│   └── test_widget.py              # Test générique
│
├── 📝 examples/                    # Exemples d'utilisation
│   ├── quick_start.py              # Démarrage rapide
│   └── icons_demo.py               # Démo des icônes
│
├── 🔧 scripts/                     # Scripts utilitaires
│   ├── generate_icon_constants.py
│   ├── generate_full_mapping.py
│   ├── extract_font_mapping.py
│   └── generate_icon_mapping.py
│
├── 🚀 run_demo.sh                  # Lancement démo (Linux/Mac)
└── 🚀 run_demo.bat                 # Lancement démo (Windows)
```

## 📊 Statistiques

### Documentation

- **Total** : 57 fichiers Markdown
- **Guides** : 3 fichiers
- **Dev** : 2 fichiers
- **Historique widgets** : 39 fichiers
- **Historique icônes** : 9 fichiers
- **Sessions** : 2 fichiers

### Code

- **Widgets** : 17+ fichiers
- **Tests** : 33 fichiers
- **Scripts** : 4 fichiers
- **Exemples** : 2 fichiers

### Widgets disponibles

- **Contrôles** : 6 widgets (Button, TextInput, Select, Checkbox, Toggle, Slider)
- **Layout** : 4 widgets (Card, Modal, Tabs, Drawer)
- **Feedback** : 4 widgets (Alert, Badge, Toast, Loading)
- **Navigation** : 3 widgets (Dropdown, Popover, Slideover)
- **Données** : 2 widgets (DataTable, DatePicker)

## 🎯 Points d'entrée

### Pour les utilisateurs

1. **[README.md](README.md)** - Vue d'ensemble du projet
2. **[docs/INDEX.md](docs/INDEX.md)** - Index de la documentation
3. **[docs/guides/GETTING_STARTED.md](docs/guides/GETTING_STARTED.md)** - Démarrage rapide
4. **[main.py](main.py)** - Démo interactive

### Pour les développeurs

1. **[docs/dev/ARCHITECTURE.md](docs/dev/ARCHITECTURE.md)** - Architecture
2. **[docs/dev/ADD_WIDGET.md](docs/dev/ADD_WIDGET.md)** - Créer un widget
3. **[tests/README.md](tests/README.md)** - Guide des tests
4. **[docs/history/README.md](docs/history/README.md)** - Historique

### Pour comprendre l'évolution

1. **[docs/history/widgets/](docs/history/widgets/)** - Évolution des widgets
2. **[docs/history/icons/](docs/history/icons/)** - Développement des icônes
3. **[docs/history/sessions/](docs/history/sessions/)** - Sessions de travail
4. **[CHANGELOG.md](CHANGELOG.md)** - Versions

## 🔍 Navigation rapide

### Je veux...

**...démarrer avec KivyUI**
→ [docs/guides/GETTING_STARTED.md](docs/guides/GETTING_STARTED.md)

**...voir la démo**
→ `python main.py` ou [docs/guides/DEMO.md](docs/guides/DEMO.md)

**...utiliser un widget**
→ [docs/widgets/](docs/widgets/) ou [docs/UDataTable.md](docs/UDataTable.md)

**...comprendre les couleurs**
→ [docs/guides/COLORS.md](docs/guides/COLORS.md)

**...créer un nouveau widget**
→ [docs/dev/ADD_WIDGET.md](docs/dev/ADD_WIDGET.md)

**...comprendre l'architecture**
→ [docs/dev/ARCHITECTURE.md](docs/dev/ARCHITECTURE.md)

**...voir l'historique d'un widget**
→ [docs/history/widgets/](docs/history/widgets/)

**...lancer les tests**
→ [tests/README.md](tests/README.md)

**...utiliser les icônes**
→ [docs/icons.md](docs/icons.md)

## 📝 Conventions

### Nommage des fichiers

**Documentation historique :**

- `WIDGET_MODERN.md` - Version moderne
- `WIDGET_IMPROVEMENTS.md` - Améliorations
- `WIDGET_FIX.md` - Corrections
- `WIDGET_COMPLETE.md` - Complétion
- `WIDGET_VISUAL_GUIDE.md` - Guide visuel

**Tests :**

- `test_widget_modern.py` - Test version moderne
- `test_widget_improved.py` - Test améliorations
- `test_widget_quick.py` - Test rapide
- `test_widget_debug.py` - Test débogage

**Widgets :**

- `uwidget.py` - Préfixe `u` pour tous les widgets KivyUI

## 🎨 Widgets par catégorie

### Contrôles de formulaire

```
kivyui/widgets/ubutton.py       → UButton
kivyui/widgets/utextinput.py    → UTextInput
kivyui/widgets/uselect.py       ��� USelect
kivyui/widgets/ucheckbox.py     → UCheckbox
kivyui/widgets/utoggle.py       → UToggle
kivyui/widgets/uslider.py       → USlider
```

### Layout & Structure

```
kivyui/widgets/ucard.py         → UCard
kivyui/widgets/umodal.py        → UModal
kivyui/widgets/utabs.py         → UTabs
kivyui/widgets/udrawer.py       → UDrawer
kivyui/widgets/uslideover.py    → USlideover
```

### Feedback & Indicateurs

```
kivyui/widgets/ualert.py        → UAlert
kivyui/widgets/ubadge.py        → UBadge
kivyui/widgets/utoast.py        → UToast
kivyui/widgets/uloading.py      → ULoading
```

### Navigation

```
kivyui/widgets/udropdown.py     → UDropdown
kivyui/widgets/upopover.py      → UPopover
```

### Affichage de données

```
kivyui/widgets/udatatable.py    → UDataTable
kivyui/widgets/datepicker.py    → DatePicker
```

## 🚀 Prochaines étapes

### Documentation à compléter

- [ ] Créer docs individuelles pour chaque widget dans `docs/widgets/`
- [ ] Ajouter plus d'exemples dans `docs/examples/`
- [ ] Créer un guide de contribution `CONTRIBUTING.md`
- [ ] Ajouter des captures d'écran dans `docs/assets/screenshots/`

### Améliorations

- [ ] Convertir les tests en suite pytest
- [ ] Ajouter CI/CD avec GitHub Actions
- [ ] Publier sur PyPI
- [ ] Créer un site de documentation avec MkDocs

## 📧 Maintenance

Cette organisation a été mise en place le **13 octobre 2024**.

Pour toute question sur l'organisation :

- Consultez [docs/INDEX.md](docs/INDEX.md)
- Voir [docs/dev/ARCHITECTURE.md](docs/dev/ARCHITECTURE.md)
- Ouvrir une issue sur GitHub

---

**Organisation maintenue par** : Équipe KivyUI  
**Dernière mise à jour** : 13 octobre 2024
