# 🔧 Correction de la sélection du UDataTable

## 🐛 Problème identifié

**Symptôme :** Quand on sélectionne une ligne dans le DataTable, la couleur de sélection (bleue) apparaît en-dessous et n'est pas visible. Les cellules cachent le fond de la ligne.

**Cause :** Les cellules (`DataTableCell`) avaient leur propre `canvas.before` qui dessinait un fond par-dessus le fond de la ligne. L'ordre de dessin dans Kivy est :

1. `canvas.before` du parent (ligne)
2. `canvas.before` des enfants (cellules) ← **Ceci cachait la sélection**
3. Contenu des widgets
4. `canvas.after` des enfants
5. `canvas.after` du parent

## ✅ Solution appliquée

### 1. Suppression du fond des cellules

**Avant :**

```python
<DataTableCell>:
    canvas.before:
        Color:
            rgba: root.cell_color
        Rectangle:
            size: self.size
            pos: self.pos
```

**Après :**

```python
<DataTableCell>:
    # Pas de canvas.before - le fond vient de la ligne
    canvas.after:
        Color:
            rgba: rgba('#1e293b')
        Line:
            points: [self.right, self.y, self.right, self.top]
            width: 1
```

**Résultat :** Les cellules sont maintenant transparentes et laissent voir le fond de la ligne (sélection, hover, striped).

### 2. Ajout de séparateurs visuels

Pour maintenir la séparation visuelle entre les cellules, on dessine une ligne verticale à droite de chaque cellule dans `canvas.after` :

```python
canvas.after:
    Color:
        rgba: rgba('#1e293b')
    Line:
        points: [self.right, self.y, self.right, self.top]
        width: 1
```

**Avantage :** Les séparateurs sont dessinés APRÈS le fond, donc ils restent visibles.

### 3. Suppression du spacing

```python
<DataTableRow>:
    spacing: 0  # Au lieu de dp(1)
```

**Raison :** Le spacing créait des espaces entre les cellules qui montraient le fond de manière inégale.

## 🎨 Ordre de dessin final

```
1. canvas.before de DataTableRow (fond coloré selon état)
   ├─ Normal: #0f172a
   ├─ Hover: #1a1f2e (gris clair)
   ├─ Selected: #1e40af (bleu) ← Maintenant visible !
   └─ Striped: #0f172a avec alpha

2. Contenu des DataTableCell (texte transparent)

3. canvas.after des DataTableCell (séparateurs verticaux)
```

## 🧪 Test de la correction

```bash
python test_datatable_improved.py
```

**Vérifications :**

- ✅ La sélection est maintenant visible (fond bleu)
- ✅ Le hover fonctionne (fond gris clair)
- ✅ Les lignes alternées sont visibles
- ✅ Les séparateurs entre cellules sont présents
- ✅ Le texte reste lisible

## 📊 Comparaison visuelle

### Avant (❌ Problème)

```
┌─────────────────────────────────┐
│ [Cellule grise] [Cellule grise] │ ← Fond des cellules cache tout
│ [Cellule grise] [Cellule grise] │
│ [Cellule grise] [Cellule grise] │ ← Sélection bleue cachée dessous
└─────────────────────────────────┘
```

### Après (✅ Corrigé)

```
┌─────────────────────────────────┐
│ Texte │ Texte │ Texte │ Texte   │ ← Fond de ligne normal
│ Texte │ Texte │ Texte │ Texte   │ ← Fond de ligne hover (gris)
│ Texte │ Texte │ Texte │ Texte   │ ← Fond de ligne sélection (bleu) ✓
└─────────────────────────────────┘
```

## 💡 Leçons apprises

### 1. Ordre de dessin dans Kivy

Kivy dessine les widgets dans cet ordre :

1. `canvas.before` du parent
2. `canvas.before` des enfants (de gauche à droite)
3. Contenu des widgets
4. `canvas.after` des enfants
5. `canvas.after` du parent

**Règle :** Si vous voulez qu'un fond soit visible, ne le dessinez pas dans `canvas.before` des enfants.

### 2. Transparence vs Fond

Deux approches pour les cellules :

- **Approche 1 (❌)** : Chaque cellule a son fond → Cache le fond du parent
- **Approche 2 (✅)** : Cellules transparentes → Laisse voir le fond du parent

### 3. Séparateurs visuels

Pour ajouter des séparateurs sans cacher le fond :

- Utiliser `canvas.after` pour dessiner par-dessus
- Ou utiliser des `Line` au lieu de `Rectangle`

## 🚀 Impact sur les autres widgets

Cette correction n'affecte que `UDataTable` :

- ✅ Pas de régression sur les autres widgets
- ✅ API reste identique
- ✅ Comportement amélioré

## 📝 Code modifié

### Fichier : `kivyui/widgets/udatatable.py`

**Modifications :**

1. Suppression de `canvas.before` dans `<DataTableCell>`
2. Ajout de `canvas.after` avec séparateurs dans `<DataTableCell>`
3. Suppression de `cell_color` dans `DataTableCell` class
4. Changement de `spacing: dp(1)` à `spacing: 0` dans `<DataTableRow>`

**Lignes modifiées :** ~10 lignes
**Impact :** Correction visuelle majeure

## 🎯 Résultat final

Le UDataTable affiche maintenant correctement :

- ✅ **Sélection visible** - Fond bleu clair pour la ligne sélectionnée
- ✅ **Hover visible** - Fond gris clair au survol
- ✅ **Striped visible** - Lignes alternées avec transparence
- ✅ **Séparateurs** - Lignes verticales entre les cellules
- ✅ **Texte lisible** - Contraste maintenu

---

**Correction appliquée le :** 9 janvier 2025  
**Version :** 0.1.1  
**Statut :** ✅ Testé et fonctionnel  
**Type :** Bug fix - Affichage visuel
