# UCheckbox V2 - Améliorations Inspirées de NuxtUI

## 🎯 Vue d'ensemble

Le widget UCheckbox a été amélioré en s'inspirant du composant Checkbox de NuxtUI pour offrir une expérience utilisateur moderne et cohérente.

## ✨ Nouvelles Fonctionnalités

### 1. Système de Variants

Inspiré de NuxtUI, 4 variants sont maintenant disponibles:

- **solid** (défaut): Fond coloré plein quand coché
- **outline**: Bordure colorée, fond transparent
- **soft**: Fond coloré semi-transparent
- **ghost**: Minimal, sans bordure

```python
UCheckbox(checked=True, variant='solid', color='primary')
UCheckbox(checked=True, variant='outline', color='success')
UCheckbox(checked=True, variant='soft', color='warning')
UCheckbox(checked=True, variant='ghost', color='error')
```

### 2. Ring/Focus Effects

Effet de "ring" au hover pour une meilleure indication visuelle:

- Ring coloré semi-transparent au survol
- Adapté à chaque variant
- Animation fluide

### 3. Système de Tailles Amélioré

Nouvelles tailles inspirées de NuxtUI:

- **xs**: 14px (très petit)
- **sm**: 16px (petit)
- **md**: 20px (moyen, défaut)
- **lg**: 24px (grand)
- **xl**: 28px (très grand)

```python
UCheckbox(size_variant='xs')
UCheckbox(size_variant='sm')
UCheckbox(size_variant='md')  # défaut
UCheckbox(size_variant='lg')
UCheckbox(size_variant='xl')
```

**Note**: Les anciennes valeurs `small`, `medium`, `large` sont toujours supportées pour la rétrocompatibilité.

### 4. Couleurs Sémantiques

Alias de couleurs pour une API plus intuitive:

- **primary** → blue
- **success** → green
- **warning** → orange
- **error** → red

```python
UCheckbox(color='primary')
UCheckbox(color='success')
UCheckbox(color='warning')
UCheckbox(color='error')
```

### 5. Help Text

Nouveau support pour le texte d'aide en italique:

```python
container, checkbox = create_checkbox_with_label(
    text="Enable notifications",
    description="Get notified when someone mentions you",
    help_text="You can change this later in settings",
    color='purple'
)
```

### 6. Callback on_change

Nouveau callback appelé à chaque changement d'état:

```python
def on_change(checkbox, checked):
    print(f"Checkbox {checkbox.value} is now {checked}")

UCheckbox(
    value="feature_a",
    on_change=on_change
)
```

### 7. Animations Améliorées

- Animation de scale en plus de l'opacity
- Effet "bounce" au check (t='out_back')
- Transitions plus fluides

## 🎨 Exemples d'Utilisation

### Exemple Basique avec Variants

```python
from kivyui.widgets.ucheckbox import UCheckbox

# Solid variant (défaut)
checkbox = UCheckbox(
    checked=True,
    variant='solid',
    color='primary',
    size_variant='md'
)

# Outline variant
checkbox = UCheckbox(
    checked=True,
    variant='outline',
    color='success'
)

# Soft variant
checkbox = UCheckbox(
    checked=True,
    variant='soft',
    color='warning'
)

# Ghost variant (minimal)
checkbox = UCheckbox(
    checked=True,
    variant='ghost',
    color='error'
)
```

### Exemple avec Label et Help Text

```python
from kivyui.widgets.ucheckbox import create_checkbox_with_label

container, checkbox = create_checkbox_with_label(
    text="Subscribe to newsletter",
    description="Receive weekly updates about new features",
    help_text="You can unsubscribe at any time",
    color='primary',
    variant='soft',
    on_change=lambda cb, checked: print(f"Subscribed: {checked}")
)
```

### Exemple avec État Indeterminate

```python
# Select all checkbox
select_all = UCheckbox(
    indeterminate=True,
    color='violet',
    variant='solid'
)

# Logique pour gérer l'état indeterminate
def update_select_all():
    checked_count = sum(1 for cb in checkboxes if cb.checked)
    if checked_count == 0:
        select_all.checked = False
        select_all.indeterminate = False
    elif checked_count == len(checkboxes):
        select_all.checked = True
        select_all.indeterminate = False
    else:
        select_all.indeterminate = True
```

### Exemple avec Groupe

```python
from kivyui.widgets.ucheckbox import create_checkbox_group

items = [
    {"text": "JavaScript", "value": "js", "description": "The language of the web"},
    {"text": "Python", "value": "py", "description": "Simple and powerful"},
    {"text": "Rust", "value": "rust", "description": "Memory safe and fast"}
]

group, checkboxes = create_checkbox_group(
    items,
    color='cyan',
    variant='soft'
)

# Obtenir les valeurs cochées
selected = group.get_checked_values()
print(f"Selected: {selected}")
```

## 🔄 Comparaison Avant/Après

### Avant (V1)

```python
UCheckbox(
    checked=True,
    color='blue',
    size_variant='medium'
)
```

### Après (V2)

```python
UCheckbox(
    checked=True,
    color='primary',      # Alias sémantique
    variant='solid',      # Nouveau: variant system
    size_variant='md',    # Nouveau: système de tailles
    on_change=callback    # Nouveau: callback
)
```

## 📊 Propriétés Complètes

### Propriétés Principales

- `checked` (bool): État coché
- `indeterminate` (bool): État indéterminé
- `color` (str): Couleur ('primary', 'success', 'warning', 'error', ou couleur custom)
- `variant` (str): Variant ('solid', 'outline', 'soft', 'ghost')
- `size_variant` (str): Taille ('xs', 'sm', 'md', 'lg', 'xl')
- `disabled` (bool): État désactivé
- `value` (str): Valeur associée

### Propriétés d'Icônes

- `check_icon` (str): Icône pour l'état coché (défaut: 'check')
- `indeterminate_icon` (str): Icône pour l'état indéterminé (défaut: 'minus')

### Propriétés de Validation

- `required` (bool): Champ requis
- `error_message` (str): Message d'erreur

### Callbacks

- `on_change` (callable): Appelé à chaque changement d'état

## 🎯 Comportements

### États

1. **Unchecked**: État par défaut, non coché
2. **Checked**: État coché
3. **Indeterminate**: État indéterminé (pour "select all")
4. **Disabled**: État désactivé

### Interactions

- **Click**: Toggle l'état checked
- **Hover**: Affiche le ring effect et change le curseur
- **Indeterminate → Checked**: Un click passe de indeterminate à checked
- **Checked → Unchecked**: Un click passe de checked à unchecked

### Animations

- **Check**: Scale + fade in avec effet bounce
- **Uncheck**: Scale + fade out
- **Hover**: Ring effect avec transition fluide

## 🧪 Tests

Exécuter les tests:

```bash
# Test complet V2
uv run tests/test_ucheckbox_v2.py

# Test original (toujours compatible)
uv run tests/test_checkbox_improved.py
```

## 📝 Notes de Migration

### Rétrocompatibilité

Toutes les anciennes APIs sont maintenues:

- `size_variant='small'` → automatiquement converti en `'sm'`
- `size_variant='medium'` → automatiquement converti en `'md'`
- `size_variant='large'` → automatiquement converti en `'lg'`

### Changements Recommandés

1. Utiliser les nouveaux variants pour plus de flexibilité
2. Utiliser les couleurs sémantiques (primary, success, etc.)
3. Utiliser le nouveau système de tailles (xs, sm, md, lg, xl)
4. Ajouter des help_text pour améliorer l'UX
5. Utiliser on_change pour les callbacks

## 🎨 Design System

Le widget suit maintenant les principes de design de NuxtUI:

- Variants cohérents avec les autres widgets
- Ring effects pour le focus
- Animations fluides et naturelles
- Couleurs sémantiques
- Système de tailles unifié

## ✅ Checklist des Améliorations

- [x] Système de variants (solid, outline, soft, ghost)
- [x] Ring/focus effects
- [x] Nouveau système de tailles (xs, sm, md, lg, xl)
- [x] Couleurs sémantiques (primary, success, warning, error)
- [x] Support help_text
- [x] Callback on_change
- [x] Animations améliorées avec scale
- [x] Rétrocompatibilité complète
- [x] Tests complets
- [x] Documentation

## 🚀 Prochaines Étapes

Possibles améliorations futures:

- [ ] Support pour les icônes custom dans les labels
- [ ] Animations de groupe (wave effect)
- [ ] Support pour les tooltips
- [ ] Mode "switch" alternatif
- [ ] Accessibilité ARIA améliorée
