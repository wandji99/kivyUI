# 🎨 Améliorations du UTextInput - Inspiration NuxtUI

## 🎯 Objectif

Transformer le UTextInput en un composant moderne et complet, inspiré de NuxtUI Input, avec des états visuels clairs, des variants et une API riche.

## ✨ Améliorations apportées

### 1. Variants ✅

**Avant :** Un seul style

**Après :** Deux variants comme NuxtUI

- `outline` - Avec bordure (défaut)
- `none` - Sans bordure, fond légèrement coloré

```python
input1 = UTextInput(variant='outline', color='blue')
input2 = UTextInput(variant='none', color='green')
```

### 2. Tailles configurables ✅

**Avant :** Taille fixe

**Après :** 5 tailles comme NuxtUI

- `xs` - Extra small (32dp)
- `sm` - Small (36dp)
- `md` - Medium (40dp) - défaut
- `lg` - Large (44dp)
- `xl` - Extra large (48dp)

```python
input = UTextInput(size_variant='lg', hint_text='Grande taille')
```

### 3. États visuels ✅

**Avant :** Pas de feedback visuel

**Après :** États clairs et distincts

- **Normal** - Bordure grise
- **Hover** - Bordure plus claire
- **Focus** - Bordure colorée (2px)
- **Error** - Bordure rouge
- **Disabled** - Grisé et non interactif

```python
input_error = UTextInput(error=True, color='red')
input_disabled = UTextInput(disabled=True)
```

### 4. Icônes leading/trailing ✅

**Avant :** Une seule icône toujours affichée

**Après :** Icônes optionnelles avant et après

- `leading_icon` - Icône à gauche
- `trailing_icon` - Icône à droite
- Affichées seulement si définies

```python
# Icône de recherche à gauche
input1 = UTextInput(
    leading_icon='material-symbols--search-rounded.png',
    hint_text='Rechercher...'
)

# Icône de validation à droite
input2 = UTextInput(
    trailing_icon='material-symbols--check-circle-rounded.png'
)

# Les deux
input3 = UTextInput(
    leading_icon='material-symbols--person-rounded.png',
    trailing_icon='material-symbols--visibility-rounded.png'
)
```

### 5. Bouton clear (effacer) ✅

**Avant :** Pas de bouton pour effacer

**Après :** Bouton X automatique quand il y a du texte

```python
input = UTextInput(
    clearable=True,
    hint_text='Tapez du texte'
)
# → Bouton X apparaît automatiquement
```

### 6. Multiline configurable ✅

**Avant :** Hardcodé à `False`

**Après :** Propriété configurable

```python
textarea = UTextInput(
    multiline=True,
    input_height=100,
    hint_text='Texte multiligne...'
)
```

### 7. Mode password ✅

**Avant :** Pas de support

**Après :** Propriété `password`

```python
password_input = UTextInput(
    password=True,
    hint_text='Mot de passe',
    leading_icon='material-symbols--lock-rounded.png'
)
```

### 8. HoverBehavior ✅

**Avant :** Pas de réaction au survol

**Après :** Bordure plus claire au survol

```python
class UTextInput(HoverBehavior, BoxLayout):
    def _update_colors(self, *args):
        if self.hovered:
            self.border_color = [0.6, 0.6, 0.6, 1]
```

### 9. Fonction utilitaire avec label ✅

**Avant :** Pas de helper

**Après :** Fonction pour créer input avec label et messages

```python
container, input = create_input_with_label(
    label_text='Email',
    error_message='Format invalide',
    hint_message='exemple@email.com',
    hint_text='Entrez votre email',
    color='blue'
)
```

### 10. Méthode `clear()` ✅

**Avant :** Pas de méthode

**Après :** Méthode pour effacer le texte

```python
input.clear()  # Efface le texte
```

### 11. Événement `on_text_validate` ✅

**Avant :** Pas d'événement

**Après :** Événement pour la touche Enter

```python
input = UTextInput()
input.bind(on_text_validate=lambda x: print('Enter pressé'))
```

## 📊 Comparaison avec NuxtUI

### Fonctionnalités NuxtUI implémentées ✅

| Fonctionnalité                 | NuxtUI | KivyUI | Statut     |
| ------------------------------ | ------ | ------ | ---------- |
| Variants                       | ✅     | ✅     | Implémenté |
| Tailles                        | ✅     | ✅     | Implémenté |
| États (focus, error, disabled) | ✅     | ✅     | Implémenté |
| Leading icon                   | ✅     | ✅     | Implémenté |
| Trailing icon                  | ✅     | ✅     | Implémenté |
| Clearable                      | ✅     | ✅     | Implémenté |
| Password                       | ✅     | ✅     | Implémenté |
| Multiline                      | ✅     | ✅     | Implémenté |
| Label                          | ✅     | ✅     | Implémenté |
| Messages d'erreur              | ✅     | ✅     | Implémenté |
| Hover                          | ✅     | ✅     | Implémenté |

### Fonctionnalités NuxtUI à implémenter 🔄

| Fonctionnalité         | NuxtUI | KivyUI | Priorité |
| ---------------------- | ------ | ------ | -------- |
| Compteur de caractères | ✅     | ❌     | Moyenne  |
| Validation intégrée    | ✅     | ❌     | Moyenne  |
| Autocomplete           | ✅     | ❌     | Basse    |
| Loading state          | ✅     | ❌     | Basse    |

## 🧪 Tests

### Test des améliorations

```bash
python test_textinput_improved.py
```

**Vérifications :**

- ✅ Variants (outline, none)
- ✅ Tailles (xs, sm, md, lg, xl)
- ✅ Icônes (leading, trailing, both)
- ✅ Bouton clear (apparaît avec texte)
- ✅ États (normal, hover, focus, error, disabled)
- ✅ Password (texte masqué)
- ✅ Multiline (textarea)
- ✅ Label et messages
- ✅ Méthode clear()

## 💡 Exemples d'utilisation

### Exemple 1 : Input simple

```python
from kivyui.widgets import UTextInput

input = UTextInput(
    hint_text='Entrez votre nom',
    color='blue',
    variant='outline'
)
```

### Exemple 2 : Recherche avec icône

```python
search = UTextInput(
    hint_text='Rechercher...',
    leading_icon='material-symbols--search-rounded.png',
    clearable=True,
    color='sky'
)
```

### Exemple 3 : Email avec validation

```python
email_input = UTextInput(
    hint_text='exemple@email.com',
    leading_icon='material-symbols--mail-rounded.png',
    error=False,  # Passer à True si invalide
    color='blue'
)

def validate_email(instance, text):
    if '@' not in text:
        email_input.error = True
    else:
        email_input.error = False

email_input.bind(text=validate_email)
```

### Exemple 4 : Mot de passe

```python
password = UTextInput(
    hint_text='Mot de passe',
    password=True,
    leading_icon='material-symbols--lock-rounded.png',
    color='red'
)
```

### Exemple 5 : Textarea

```python
textarea = UTextInput(
    hint_text='Votre message...',
    multiline=True,
    input_height=120,
    color='green'
)
```

### Exemple 6 : Formulaire complet

```python
from kivyui.widgets import create_input_with_label

# Nom
name_container, name_input = create_input_with_label(
    label_text='Nom complet',
    hint_message='Prénom et nom',
    hint_text='John Doe',
    color='blue'
)

# Email
email_container, email_input = create_input_with_label(
    label_text='Email',
    error_message='',  # Rempli dynamiquement
    hint_text='exemple@email.com',
    leading_icon='material-symbols--mail-rounded.png',
    color='blue'
)

# Mot de passe
pwd_container, pwd_input = create_input_with_label(
    label_text='Mot de passe',
    hint_message='Au moins 8 caractères',
    hint_text='••••••••',
    password=True,
    leading_icon='material-symbols--lock-rounded.png',
    color='blue'
)
```

## 🎨 Codes couleur par état

```python
# Normal
background: transparent (outline) ou #0d0d0d (none)
border: #808080
text: #ffffff

# Hover
background: #0d0d0d
border: #999999
text: #ffffff

# Focus
background: #0d0d0d
border: couleur du thème (2px)
text: #ffffff

# Error
background: #0d0d0d
border: #ef4444 (rouge)
text: #ffffff

# Disabled
background: #1a1a1a (50% opacity)
border: #4d4d4d
text: #808080
```

## 🚀 Prochaines améliorations

### Priorité moyenne

1. **Compteur de caractères**

   ```python
   input = UTextInput(
       max_length=100,
       show_counter=True
   )
   # → "45/100" affiché
   ```

2. **Validation intégrée**
   ```python
   input = UTextInput(
       validation='email',  # ou 'url', 'phone', etc.
       auto_validate=True
   )
   ```

### Priorité basse

3. **Autocomplete**

   ```python
   input = UTextInput(
       autocomplete=['Option 1', 'Option 2'],
       hint_text='Tapez pour suggestions'
   )
   ```

4. **Loading state**
   ```python
   input = UTextInput(
       loading=True,  # Spinner à droite
       hint_text='Chargement...'
   )
   ```

## 📝 Notes de migration

Si vous utilisez déjà UTextInput, **attention aux breaking changes** :

### ⚠️ Breaking changes

1. **Icône par défaut supprimée**

   - Avant : `icon='material-symbols--search-rounded.png'` (toujours affiché)
   - Après : `leading_icon=''` (pas d'icône par défaut)
   - **Migration :** Ajoutez `leading_icon='...'` si vous voulez une icône

2. **Propriété `icon` renommée**

   - Avant : `icon='...'`
   - Après : `leading_icon='...'`
   - **Migration :** Remplacez `icon` par `leading_icon`

3. **Multiline maintenant configurable**
   - Avant : Toujours `False`
   - Après : Propriété `multiline`
   - **Migration :** Aucune si vous n'utilisiez pas multiline

### ✅ Rétrocompatible

- `text` - Fonctionne comme avant
- `hint_text` - Fonctionne comme avant
- `color` - Fonctionne comme avant
- Binding sur `text` - Fonctionne comme avant

## 🎯 Résultat

Le UTextInput est maintenant un composant moderne et complet, très proche de NuxtUI Input avec :

- ✅ États visuels clairs et distincts
- ✅ Variants et tailles configurables
- ✅ Icônes flexibles (leading/trailing)
- ✅ Bouton clear automatique
- ✅ Support password et multiline
- ✅ Labels et messages d'erreur
- ✅ API riche et flexible

---

**Améliorations appliquées le :** 9 janvier 2025  
**Version :** 0.2.0  
**Statut :** ✅ Testé et fonctionnel  
**Type :** Major update - Breaking changes  
**Inspiration :** NuxtUI Input Component
