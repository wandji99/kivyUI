# UAlert - Améliorations Modernes (NuxtUI Style)

## 🎯 Nouvelles Fonctionnalités

### 1. **Variants Améliorés** 🎨

- `solid` - Fond plein avec texte blanc
- `outline` - Bordure colorée, fond transparent
- `soft` - Fond coloré léger avec bordure subtile (défaut)
- `subtle` - Fond très léger, bordure subtile

### 2. **Actions Personnalisées** 🔘

```python
actions = [
    {"label": "Confirmer", "callback": lambda alert: print("Confirmé!")},
    {"label": "Annuler", "callback": lambda alert: alert.dismiss()}
]

alert = UAlert(
    title="Action requise",
    description="Voulez-vous continuer?",
    actions=actions
)
```

### 3. **Callbacks d'Événements** 📡

```python
def on_close_handler(alert):
    print("Alert fermée!")

def on_action_handler(alert, action_data):
    print(f"Action: {action_data['label']}")

alert = UAlert(
    title="Avec callbacks",
    on_close=on_close_handler,
    on_action=on_action_handler
)
```

### 4. **Timeout Automatique** ⏱️

```python
# Fermeture automatique après 5 secondes
alert = UAlert(
    title="Notification",
    description="Ce message disparaîtra automatiquement",
    timeout=5
)
```

### 5. **Icône Personnalisée** 🎭

```python
# Icône Lucide custom
alert = UAlert(
    title="Custom Icon",
    icon="rocket",
    color="purple"
)
```

### 6. **Avatar Support** 👤

```python
alert = UAlert(
    title="Nouveau message",
    description="De John Doe",
    avatar="path/to/avatar.png"
)
```

### 7. **Couleur Custom** 🌈

```python
# Utiliser n'importe quelle couleur du système
alert = UAlert(
    title="Custom Color",
    color="purple",  # ou "pink", "cyan", etc.
    variant="soft"
)
```

### 8. **Animations** 🎬

- Animation d'apparition (fade in)
- Animation de disparition (fade out)
- Transitions fluides

## 📋 API Complète

### Propriétés

| Propriété     | Type     | Défaut | Description                                |
| ------------- | -------- | ------ | ------------------------------------------ |
| `alert_type`  | str      | "info" | Type: success, error, warning, info        |
| `variant`     | str      | "soft" | Style: solid, outline, soft, subtle        |
| `color`       | str      | ""     | Couleur custom (override alert_type)       |
| `title`       | str      | ""     | Titre de l'alert                           |
| `description` | str      | ""     | Description détaillée                      |
| `icon`        | str      | ""     | Nom d'icône Lucide custom                  |
| `avatar`      | str      | ""     | Chemin vers l'image avatar                 |
| `actions`     | list     | []     | Liste d'actions (boutons)                  |
| `closable`    | bool     | True   | Afficher le bouton de fermeture            |
| `timeout`     | float    | 0      | Fermeture auto en secondes (0 = désactivé) |
| `on_close`    | callable | None   | Callback appelé à la fermeture             |
| `on_action`   | callable | None   | Callback appelé sur action                 |

### Méthodes

- `dismiss(animated=True)` - Ferme l'alert
- `on_action(action_data)` - Gère les actions (appelé automatiquement)

## 🎨 Exemples d'Utilisation

### Alert Simple

```python
alert = UAlert(
    title="Succès!",
    description="Votre opération a réussi",
    alert_type="success"
)
```

### Alert avec Actions

```python
def handle_confirm(alert):
    print("Confirmé!")
    alert.dismiss()

def handle_cancel(alert):
    print("Annulé!")
    alert.dismiss()

alert = UAlert(
    title="Confirmer l'action",
    description="Êtes-vous sûr de vouloir continuer?",
    alert_type="warning",
    actions=[
        {"label": "Confirmer", "callback": handle_confirm},
        {"label": "Annuler", "callback": handle_cancel}
    ]
)
```

### Alert avec Timeout

```python
alert = UAlert(
    title="Notification",
    description="Ce message disparaîtra dans 3 secondes",
    alert_type="info",
    timeout=3,
    on_close=lambda a: print("Alert fermée!")
)
```

### Alert Solid (Plein)

```python
alert = UAlert(
    title="Erreur Critique",
    description="Une erreur s'est produite",
    alert_type="error",
    variant="solid"
)
```

### Alert avec Icône Custom

```python
alert = UAlert(
    title="Nouveau Feature",
    description="Découvrez notre nouvelle fonctionnalité!",
    icon="sparkles",
    color="purple",
    variant="soft"
)
```

### Alert Non-Closable

```python
alert = UAlert(
    title="Chargement...",
    description="Veuillez patienter",
    closable=False,
    alert_type="info"
)
```

## 🆚 Comparaison avec NuxtUI

| Fonctionnalité  | NuxtUI | UAlert | Status  |
| --------------- | ------ | ------ | ------- |
| Variants        | ✅     | ✅     | Complet |
| Actions         | ✅     | ✅     | Complet |
| Callbacks       | ✅     | ✅     | Complet |
| Timeout         | ✅     | ✅     | Complet |
| Icônes Lucide   | ✅     | ✅     | Complet |
| Avatar          | ✅     | ✅     | Complet |
| Animations      | ✅     | ✅     | Complet |
| Couleurs custom | ✅     | ✅     | Complet |
| Description     | ✅     | ✅     | Complet |

## 🎯 Améliorations par rapport à l'ancienne version

1. ✅ **Actions personnalisées** - Boutons d'action avec callbacks
2. ✅ **Callbacks d'événements** - on_close, on_action
3. ✅ **Timeout automatique** - Fermeture après X secondes
4. ✅ **Animations** - Apparition/disparition fluides
5. ✅ **Avatar support** - Images d'avatar
6. ✅ **Icône custom** - N'importe quelle icône Lucide
7. ✅ **Couleur custom** - Toutes les couleurs du système
8. ✅ **Variant subtle** - Nouveau variant très discret
9. ✅ **Meilleur styling** - Couleurs adaptées par variant
10. ✅ **API enrichie** - Plus de contrôle et flexibilité

## 🚀 Migration

### Avant

```python
alert = UAlert(
    alert_type="success",
    title="Succès",
    closable=True
)
```

### Après (compatible + nouvelles features)

```python
alert = UAlert(
    alert_type="success",
    title="Succès",
    description="Opération réussie!",
    timeout=5,
    actions=[
        {"label": "Voir", "callback": lambda a: print("Voir")}
    ],
    on_close=lambda a: print("Fermé!")
)
```

Le code existant reste 100% compatible! 🎉
