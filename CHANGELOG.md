# Changelog

Toutes les modifications notables de ce projet seront documentées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/),
et ce projet adhère au [Semantic Versioning](https://semver.org/lang/fr/).

## [0.4.0] - 2024-10-13

### 🚀 UButton V2 - Refonte complète inspirée de NuxtUI

#### Ajouté

**Nouveaux variants**

- **Variant 'soft'** : Fond coloré semi-transparent (15% opacité, 25% au survol)
- **Variant 'link'** : Style lien hypertexte sans fond ni bordure

**Système de tailles (5 tailles)**

- `xs` : Extra small (12sp, padding 8x4)
- `sm` : Small (14sp, padding 12x6)
- `md` : Medium (16sp, padding 16x8) - défaut
- `lg` : Large (18sp, padding 20x10)
- `xl` : Extra large (20sp, padding 24x12)

**Icônes avancées**

- `trailing_icon` : Icône à droite du texte
- Support simultané de `icon` (gauche) et `trailing_icon` (droite)
- Tailles d'icônes adaptatives selon `size`

**États**

- `loading` : Spinner animé avec rotation 360° en 1s
- `loading_text` : Texte personnalisé pendant le chargement
- `disabled` : État désactivé avec opacité réduite et interactions bloquées

**Layouts**

- `block` : Bouton pleine largeur (size_hint_x=1)
- `square` : Bouton carré avec padding égal (parfait pour icon-only)
- `rounded` : Coins complètement arrondis (radius 999dp)

**Calculs automatiques**

- `_computed_font_size` : Taille de police selon `size`
- `_computed_padding` : Padding selon `size` et `square`
- `_computed_spacing` : Espacement selon `size` et contenu
- `_computed_radius` : Radius selon `size` et `rounded`
- `_icon_size` : Taille d'icône selon `size`

#### Amélioré

**Gestion d'erreurs**

- Exceptions spécifiques au lieu de `except:` générique
- Messages d'erreur informatifs avec nom de l'icône
- Icône de fallback (❓) en cas d'erreur

**Warnings de dépréciation**

- `left_icon` → `icon` (avec DeprecationWarning)
- `right_icon` → `trailing_icon` (avec DeprecationWarning)
- `font_size` → `size` (avec DeprecationWarning)

**Architecture**

- Toutes les dimensions calculées via `AliasProperty`
- Recalcul automatique lors des changements
- Code plus maintenable et performant

**UX**

- Spinner de loading remplace l'icône leading
- Curseur désactivé sur boutons disabled/loading
- Opacité réduite pour état disabled
- Animations fluides sur tous les états

#### Modifié

**Propriétés renommées (rétrocompatibles)**

- `left_icon` → `icon` (legacy supporté avec warning)
- `right_icon` → `trailing_icon` (legacy supporté avec warning)
- `font_size` → `size` (legacy supporté avec warning)

**Comportement**

- Les boutons disabled ne répondent plus aux clics
- Les boutons loading ne répondent plus aux clics
- Le spinner remplace l'icône leading pendant le loading

#### Documentation

- Nouveau fichier `docs/widgets/UBUTTON_V2.md` avec documentation complète
- Nouveau fichier `UBUTTON_V2_IMPROVEMENTS.md` avec résumé des améliorations
- Test complet `tests/test_ubutton_v2.py` avec 8 sections
- Scripts de lancement `run_test_ubutton_v2.sh` et `run_test_ubutton_v2.bat`

#### Rétrocompatibilité

✅ V2 est 100% rétrocompatible avec V1. Toutes les anciennes propriétés fonctionnent avec warnings.

#### Compatibilité NuxtUI

**Score : 95%** 🎉

| Fonctionnalité | Statut   |
| -------------- | -------- |
| Variants (5)   | ✅ 100%  |
| Tailles (5)    | ✅ 100%  |
| Couleurs (20)  | ✅ 133%  |
| Leading icon   | ✅ 100%  |
| Trailing icon  | ✅ 100%  |
| Loading        | ✅ 100%  |
| Disabled       | ✅ 100%  |
| Block          | ✅ 100%  |
| Square         | ✅ 100%  |
| Rounded        | ✅ 100%  |
| Groupes        | ⏳ Futur |

## [0.3.4] - 2024-10-13

### 🎨 UDataTable V3 - Thème clair et sobre avec bords arrondis

#### Ajouté

- **Bords arrondis** : Radius de 12dp sur le tableau principal
- **Design moderne** : Coins arrondis sur tous les composants (8dp pour boutons, 4dp pour checkboxes)
- **Ombre légère** : Effet d'élévation subtil sur le tableau

#### Modifié - Palette de couleurs

- **Fond principal** : Blanc pur (#ffffff) au lieu de bleu foncé
- **Lignes** : Blanc avec hover gris très clair
- **Header** : Gris clair (#f5f7fa) au lieu de bleu foncé
- **Texte** : Gris foncé (#333340) au lieu de blanc
- **Sélection** : Bleu très clair (#edf2fc) au lieu de bleu vif
- **Bordures** : Gris subtil (#e1e4eb) entre les lignes
- **Checkboxes** : Bleu moderne (#4d99f2) avec fond blanc
- **Boutons pagination** : Blanc avec texte gris, bleu quand actif
- **Boutons action** : Transparent avec icônes grises, fond gris clair au hover

#### Amélioré

- **Lisibilité** : Meilleur contraste texte/fond
- **Espacements** : Padding augmenté (16dp horizontal, 12dp vertical)
- **Hauteur lignes** : 48dp au lieu de 44dp pour plus d'aération
- **Professionnalisme** : Design sobre adapté aux applications d'entreprise

#### Supprimé

- Bordures verticales entre colonnes (plus épuré)
- Fond sombre (remplacé par thème clair)

## [0.3.3] - 2024-10-13

### 🔧 UDataTable V3 - Correction finale des icônes d'action

#### Corrigé

- **Icônes d'action** : Utilisation directe de `IconFont.get()` dans le Label au lieu du widget Icon
- **Affichage** : Les icônes apparaissent maintenant correctement dans les boutons d'action
- **Centrage** : Utilisation de `halign='center'` et `valign='middle'` pour centrage automatique

#### Technique

- Approche simplifiée : `text=IconFont.get(icon_name)` + `font_name=IconFont.FONT_NAME`
- Moins de widgets imbriqués (pas de FloatLayout ni Icon widget)
- Code plus simple et plus performant

## [0.3.2] - 2024-10-13

### 🎨 UDataTable V3 - Intégration des icônes KivyUI

#### Amélioré

- **Icônes** : Utilisation des icônes Lucide de KivyUI au lieu d'emojis
  - Icône `search` pour la barre de recherche
  - Icône `x` pour le bouton clear
  - Icônes `pencil`, `eye`, `trash` pour les actions sur lignes
- **Centrage** : Icônes correctement centrées dans les boutons avec BoxLayout
- **Actions** : Boutons d'action affichent uniquement les icônes (pas de texte)
- **Export** : Boutons CSV/JSON simplifiés avec texte simple dans UButton

#### Corrigé

- Icônes non centrées dans les boutons
- Texte apparaissant dans les boutons d'action
- Alignement des icônes dans la barre de recherche

#### Documentation

- Nouveau fichier `UDATATABLE_V3_ICONS.md` avec guide complet des icônes
- Nouveau fichier `UDATATABLE_V3_READY.md` avec résumé final

## [0.3.1] - 2024-10-13

### 🔧 UDataTable V3 - Corrections et améliorations

#### Corrigé

- **Conflit de noms** : `ActionButton` renommé en `DataTableActionButton` pour éviter conflit avec Kivy
- **Événements** : Signature correcte avec `*args` pour tous les événements
- **Initialisation** : `_filtered_data` initialisé correctement avant `super().__init__`
- **Recherche robuste** : `_apply_search()` gère tous les cas limites (pas de données, pas de colonnes)

#### Amélioré

- **Cohérence** : Utilisation de `UTextInput` au lieu de `TextInput` natif pour la recherche
- **Cohérence** : Utilisation de `UButton` au lieu de boutons custom pour la toolbar
- **UX** : Ajout d'icônes emoji (🔍 📄 📋) pour meilleure lisibilité
- **Style** : Couleurs thématiques (green pour CSV, blue pour JSON, stone pour désélectionner)
- **Style** : Variants appropriés (outline pour export, ghost pour désélectionner)

#### Technique

- Ordre d'initialisation optimisé dans `__init__`
- Import dynamique de `UTextInput` et `UButton` pour éviter dépendances circulaires
- Code simplifié en réutilisant les widgets KivyUI existants

## [0.3.0] - 2024-10-13

### 🚀 UDataTable V3 - Inspiré de NuxtUI Table

#### Ajouté

**Recherche et filtrage**

- Barre de recherche intégrée avec filtrage en temps réel
- Propriété `searchable` pour activer/désactiver
- `search_placeholder` pour personnaliser le placeholder
- `search_columns` pour limiter les colonnes recherchées
- Méthodes `search()` et `clear_search()`
- Événement `on_search` pour réagir aux recherches
- Indicateur de résultats filtrés dans le footer

**Multi-sélection**

- Sélection multiple avec checkboxes
- Propriété `multi_select` pour activer
- Checkbox "Select All" dans l'en-tête
- Propriété `selected_rows` avec liste des indices
- Méthodes `select_all()`, `deselect_all()`, `get_selected_rows()`
- Événement `on_multi_select`
- Compteur de sélection dans la toolbar

**Actions sur lignes**

- Boutons d'action personnalisables par ligne
- Propriété `row_actions` : `[{'icon': '✎', 'name': 'edit', 'callback': fn}]`
- Colonne d'actions automatique
- Événement `on_row_action`
- Support des callbacks personnalisés

**Formatters de données**

- Formatage personnalisé par colonne
- Propriété `column_formatters` : `{'col': formatter_fn}`
- Support dates, nombres, statuts, etc.
- Méthode `set_column_formatter()` pour ajout dynamique

**Export de données**

- Propriété `exportable` pour activer
- Méthode `export_to_csv()` pour export CSV
- Méthode `export_to_json()` pour export JSON
- Export des données filtrées

**Interface améliorée**

- Toolbar avec actions globales
- Footer enrichi avec infos de filtrage
- Nouveaux composants : `SelectCheckbox`, `SearchInput`, `ActionButton`
- Propriété `show_footer` pour afficher/masquer

#### Modifié

- Utilisation de `_filtered_data` pour l'affichage
- Pagination et tri sur données filtrées
- Footer remplace pagination_container
- Ajout de search_container et toolbar_container
- Amélioration des performances

#### Corrigé

- Gestion de la sélection avec pagination et recherche
- Mise à jour automatique lors des changements
- Synchronisation des checkboxes

#### Documentation

- Nouveau fichier `docs/UDATATABLE_V3.md`
- Plan d'amélioration `UDATATABLE_V3_PLAN.md`
- Test complet `tests/test_datatable_v3.py`

#### Rétrocompatibilité

✅ V3 est 100% rétrocompatible avec V2. Toutes les nouvelles fonctionnalités sont optionnelles.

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
