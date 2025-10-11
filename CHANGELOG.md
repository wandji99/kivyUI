# Changelog

Toutes les modifications notables de ce projet seront documentées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/),
et ce projet adhère au [Semantic Versioning](https://semver.org/lang/fr/).

## [0.2.0] - 2025-01-10

### 🎉 Améliorations majeures du UDataTable

#### Ajouté

- **Indicateurs de tri visuels** (↑↓) dans les en-têtes de colonnes
- **Pagination complète** avec navigation intuitive (‹ 1 2 3 4 5 ›)
- **Loading state** avec overlay semi-transparent et animation
- **Animations fluides** sur tous les éléments interactifs (0.15s)
- **Curseur contextuel** (main/flèche selon le contexte)
- **Gestion automatique du tri** (alternance croissant/décroissant)
- Événement `on_page_change` pour la pagination
- Propriétés `paginated`, `rows_per_page`, `current_page`, `loading`
- Composant `PaginationButton` pour les contrôles de pagination

#### Amélioré

- **UDataTable** maintenant comparable à NuxtUI (71% de compatibilité)
- Gestion robuste de la sélection avec pagination
- Calcul correct des index (global vs local)
- Transitions douces sur hover et sélection
- Performance optimisée avec pagination

#### Corrigé

- 🐛 Crash lors du changement de page avec ligne sélectionnée
- 🐛 Index incorrects avec pagination activée
- 🐛 Accès non sécurisés aux lignes du grid
- 🐛 Sélection persistante après changement de page

#### Documentation

- `UDATATABLE_NUXTUI_IMPROVEMENTS.md` - Guide complet des améliorations
- `UDATATABLE_PAGINATION_FIX.md` - Correction détaillée de la pagination
- `UDATATABLE_FINAL_SUMMARY.md` - Résumé complet des fonctionnalités
- `UDATATABLE_QUICK_START.md` - Guide de démarrage rapide
- `test_datatable_nuxtui.py` - Test complet avec toutes les fonctionnalités

### 📊 Statistiques

- **Lignes de code ajoutées** : ~300
- **Bugs corrigés** : 2 critiques
- **Fonctionnalités ajoutées** : 6 majeures
- **Compatibilité NuxtUI** : 71% (10/14 fonctionnalités)

## [Non publié]

### Ajouté

- Démo interactive complète (`main.py`) présentant tous les widgets
- Script de test rapide pour widgets individuels (`test_widget.py`)
- Exemples d'utilisation rapide (`examples/quick_start.py`)
- Configuration de la démo (`demo_config.py`)
- Scripts de lancement automatique (`run_demo.sh`, `run_demo.bat`)
- Documentation complète :
  - Guide de démarrage (`GETTING_STARTED.md`)
  - Guide de la démo (`DEMO.md`)
  - README principal mis à jour
- Spécification pour la génération de documentation (`.kiro/specs/widget-documentation/`)

### Amélioré

- Interface de la démo avec design moderne et sombre
- Organisation des widgets par catégories
- Navigation fluide avec ScrollView
- Exemples interactifs pour chaque widget

### Widgets démontrés

- ✅ UButton - Tous les variants et couleurs
- ✅ UCard - Variants elevated, outlined, filled
- ✅ UTextInput - Champs de texte avec validation
- ✅ UToggle - Interrupteurs avec animations
- ✅ UCheckbox - Cases à cocher avec labels
- ✅ USlider - Curseurs de valeurs
- ✅ USelect - Listes déroulantes
- ✅ UBadge - Badges et indicateurs
- ✅ UAlert - Alertes de tous types
- ✅ UModal - Fenêtres modales interactives
- ✅ UTabs - Navigation par onglets
- ✅ UDataTable - Tableaux de données avec tri, pagination et loading

## [0.1.0] - Date à définir

### Ajouté

- Widgets de base :

  - UButton avec variants (solid, outline, ghost, soft)
  - UCard avec structure header/content/footer
  - UTextInput pour les champs de texte
  - UToggle pour les interrupteurs
  - UCheckbox pour les cases à cocher
  - USlider pour les curseurs
  - USelect pour les listes déroulantes
  - UBadge pour les badges
  - UAlert pour les alertes
  - UModal pour les fenêtres modales
  - UTabs pour la navigation
  - UDataTable pour les tableaux
  - DatePicker pour les dates
  - UDropDown pour les menus

- Système de couleurs :

  - 18 thèmes de couleurs prédéfinis
  - Variants pour chaque couleur (fill, hover, outline)
  - Palette inspirée de Tailwind CSS

- Comportements :

  - HoverBehavior pour les effets de survol
  - Animations fluides avec Kivy Animation

- Documentation :
  - Documentation UDataTable complète
  - Exemples de code

### Fonctionnalités

- Support des variants pour la plupart des widgets
- Système de thèmes cohérent
- Animations et transitions
- États hover et disabled
- Événements personnalisés
- API simple et intuitive

## Roadmap

### Version 0.2.0 (Planifiée)

- [ ] Documentation complète de tous les widgets
- [ ] Tests unitaires pour tous les composants
- [ ] Nouveaux widgets :
  - UTooltip
  - UBreadcrumb
  - UPagination
  - USpinner/Loading
  - UProgress
  - UAccordion
- [ ] Thèmes sombre/clair configurables
- [ ] Support des icônes personnalisées
- [ ] Amélioration des performances

### Version 0.3.0 (Planifiée)

- [ ] Système de formulaires avec validation
- [ ] Composants de navigation avancés
- [ ] Widgets de graphiques et visualisation
- [ ] Support de l'internationalisation (i18n)
- [ ] Thèmes personnalisables par l'utilisateur
- [ ] Plugin pour Kivy Designer

### Version 1.0.0 (Objectif)

- [ ] API stable et documentée
- [ ] Couverture de tests > 80%
- [ ] Documentation complète avec tutoriels
- [ ] Exemples d'applications complètes
- [ ] Support de la communauté
- [ ] Publication sur PyPI

## Notes de version

### Comment contribuer

Pour proposer une nouvelle fonctionnalité ou signaler un bug :

1. Ouvrez une issue sur GitHub
2. Décrivez clairement le problème ou la fonctionnalité
3. Proposez une solution si possible
4. Attendez les retours de la communauté

### Conventions de commit

Nous utilisons les conventions suivantes pour les messages de commit :

- `feat:` Nouvelle fonctionnalité
- `fix:` Correction de bug
- `docs:` Documentation
- `style:` Formatage, style
- `refactor:` Refactoring du code
- `test:` Ajout de tests
- `chore:` Maintenance

Exemple : `feat: add UTooltip widget with positioning options`

---

**Légende**

- `Ajouté` : Nouvelles fonctionnalités
- `Modifié` : Changements dans les fonctionnalités existantes
- `Déprécié` : Fonctionnalités bientôt supprimées
- `Supprimé` : Fonctionnalités supprimées
- `Corrigé` : Corrections de bugs
- `Sécurité` : Corrections de vulnérabilités
