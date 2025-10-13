# Icônes d'Édition - Référence Rapide

## ⚠️ Important

L'icône **`edit`** n'existe pas dans Lucide Icons!

Utilisez plutôt:

- `pen` - Stylo simple
- `pencil` - Crayon simple

## 📝 Icônes d'Édition Disponibles

### Icônes Principales

| Nom             | Code                 | Usage                       |
| --------------- | -------------------- | --------------------------- |
| **pen**         | `icon='pen'`         | Édition générale, écriture  |
| **pencil**      | `icon='pencil'`      | Édition, dessin, annotation |
| **pen-line**    | `icon='pen-line'`    | Édition de texte            |
| **pencil-line** | `icon='pencil-line'` | Édition de texte            |
| **pen-tool**    | `icon='pen-tool'`    | Outil de dessin vectoriel   |

### Icônes Désactivées

| Nom            | Code                | Usage              |
| -------------- | ------------------- | ------------------ |
| **pen-off**    | `icon='pen-off'`    | Édition désactivée |
| **pencil-off** | `icon='pencil-off'` | Édition désactivée |

### Icônes Spécialisées

| Nom              | Code                  | Usage          |
| ---------------- | --------------------- | -------------- |
| **pencil-ruler** | `icon='pencil-ruler'` | Design, mesure |

## 🎯 Exemples d'Utilisation

### Bouton d'Édition

```python
# ❌ INCORRECT - 'edit' n'existe pas
UButton(text='Edit', icon='edit')

# ✅ CORRECT - Utilisez 'pen' ou 'pencil'
UButton(text='Edit', icon='pen')
UButton(text='Edit', icon='pencil')
```

### Drawer de Formulaire

```python
# ❌ INCORRECT
UDrawer(title="Formulaire", icon="edit")

# ✅ CORRECT
UDrawer(title="Formulaire", icon="pen")
```

### Card d'Édition

```python
# ❌ INCORRECT
UCard(title="Modifier", icon="edit")

# ✅ CORRECT
UCard(title="Modifier", icon="pen")
```

### Alert d'Édition

```python
# ❌ INCORRECT
UAlert(title="Mode édition", icon="edit")

# ✅ CORRECT
UAlert(title="Mode édition", icon="pen")
```

## 🔍 Comment Trouver une Icône

Si vous cherchez une icône qui n'existe pas, voici comment trouver des alternatives:

### 1. Chercher dans le mapping

```bash
grep -i "mot_clé" kivyui/kivyui/data/fonts/lucide_mapping.json
```

### 2. Icônes similaires à 'edit'

- `pen` - Stylo (recommandé pour édition)
- `pencil` - Crayon (recommandé pour édition)
- `pen-line` - Stylo avec ligne
- `pen-tool` - Outil de dessin
- `file-edit` - Édition de fichier (si disponible)
- `square-pen` - Stylo dans un carré (si disponible)

### 3. Autres icônes d'action

- `save` - Sauvegarder
- `trash` - Supprimer
- `copy` - Copier
- `clipboard` - Presse-papier
- `scissors` - Couper

## 📚 Ressources

- [Lucide Icons](https://lucide.dev/) - Site officiel
- `kivyui/kivyui/data/fonts/lucide_mapping.json` - Mapping complet
- `docs/icons.md` - Documentation des icônes

## 🐛 Dépannage

### L'icône n'apparaît pas

1. **Vérifiez le nom de l'icône**

   ```python
   # Vérifiez dans lucide_mapping.json
   grep '"pen"' kivyui/kivyui/data/fonts/lucide_mapping.json
   ```

2. **Utilisez le bon nom**

   ```python
   # ❌ Mauvais
   icon='edit'

   # ✅ Bon
   icon='pen'
   ```

3. **Vérifiez que la police est chargée**
   ```python
   from kivyui.icons import IconFont
   IconFont.load()
   ```

## ✅ Corrections Appliquées

Les fichiers suivants ont été corrigés:

- ✅ `test_drawer_quick.py` - `icon='edit'` → `icon='pen'`
- ✅ `test_drawer_modern.py` - `icon='edit'` → `icon='pen'`
- ✅ `test_all_widgets_icons.py` - `icon='edit'` → `icon='pen'`

## 🎨 Recommandations

Pour l'édition, nous recommandons:

1. **`pen`** - Pour l'édition générale (plus moderne)
2. **`pencil`** - Pour l'édition de texte/dessin (plus traditionnel)
3. **`pen-line`** - Pour l'édition de texte spécifiquement

Choisissez selon le contexte de votre application!
