# 🔧 UDataTable V4 - Fix barre de recherche

## 🐛 Problème

Le texte saisi dans la barre de recherche était invisible.

## 🔍 Cause

UTextInput utilise une couleur de texte claire par défaut qui n'est pas visible sur le fond blanc de la barre de recherche.

## ✅ Solution

Forcer la couleur du texte à gris foncé pour assurer la visibilité :

```python
# Champ de recherche
search_input = UTextInput(
    hint_text=self.search_placeholder,
    text=self.search_query,
    color='blue',
    size_hint_y=None,
    height=dp(40)
)

# Forcer la couleur du texte à noir pour visibilité
search_input.foreground_color = [0.2, 0.2, 0.2, 1]  # Gris foncé
```

## 📝 Fichier modifié

- `kivyui/widgets/datatable/table.py` (ligne ~470)

## ✅ Résultat

Le texte est maintenant visible en gris foncé sur fond blanc.

## 🧪 Test

```bash
./run_test_v4.sh
```

Puis taper du texte dans la barre de recherche - le texte devrait être visible.

---

**Date** : 15 octobre 2024  
**Version** : V4 (0.6.1)  
**Statut** : ✅ Corrigé
