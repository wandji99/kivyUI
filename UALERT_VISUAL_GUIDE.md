# UAlert - Guide Visuel 🎨

## 🎯 Variants Visuels

### Solid (Impact Fort)

```
┌─────────────────────────────────────────┐
│ ✓  Succès!                           × │
│    Fond plein, texte blanc              │
└─────────────────────────────────────────┘
Fond: Couleur pleine (100%)
Texte: Blanc
Bordure: Aucune
Usage: Erreurs critiques, succès importants
```

### Outline (Bordure Colorée)

```
┌─────────────────────────────────────────┐
│ ℹ  Information                       × │
│    Bordure colorée, fond transparent    │
└─────────────────────────────────────────┘
Fond: Transparent
Texte: Coloré
Bordure: Colorée (100%)
Usage: Informations importantes
```

### Soft (Défaut - Équilibré)

```
┌─────────────────────────────────────────┐
│ ⚠  Attention                         × │
│    Fond léger, bordure subtile          │
└─────────────────────────────────────────┘
Fond: Couleur légère (15%)
Texte: Coloré
Bordure: Subtile (20%)
Usage: Notifications standard
```

### Subtle (Discret)

```
┌─────────────────────────────────────────┐
│ ✕  Erreur                            × │
│    Très discret, fond minimal           │
└─────────────────────────────────────────┘
Fond: Couleur très légère (5%)
Texte: Coloré
Bordure: Très subtile (20%)
Usage: Notifications non-intrusives
```

## 🎨 Types de Couleurs

### Success (Vert)

```python
UAlert(alert_type="success", title="Succès!")
```

- Icône: check-circle ✓
- Couleur: Vert
- Usage: Opérations réussies

### Error (Rouge)

```python
UAlert(alert_type="error", title="Erreur!")
```

- Icône: x-circle ✕
- Couleur: Rouge
- Usage: Erreurs, échecs

### Warning (Orange)

```python
UAlert(alert_type="warning", title="Attention!")
```

- Icône: alert-triangle ⚠
- Couleur: Orange
- Usage: Avertissements

### Info (Bleu)

```python
UAlert(alert_type="info", title="Information")
```

- Icône: info ℹ
- Couleur: Bleu
- Usage: Informations générales

## 🔘 Actions

### Sans Actions

```
┌─────────────────────────────────────────┐
│ ℹ  Titre                             × │
│    Description                          │
└─────────────────────────────────────────┘
```

### Avec Actions

```
┌─────────────────────────────────────────┐
│ ℹ  Titre                             × │
│    Description                          │
│    [Confirmer] [Annuler]                │
└─────────────────────────────────────────┘
```

### Avec Actions + Timeout

```
┌─────────────────────────────────────────┐
│ ℹ  Auto-close dans 5s                × │
│    Cette alert disparaîtra              │
│    [OK]                                 │
└─────────────────────────────────────────┘
```

## 🎭 Icônes

### Icônes par Défaut

- Success: check-circle ✓
- Error: x-circle ✕
- Warning: alert-triangle ⚠
- Info: info ℹ

### Icônes Custom

```python
# Rocket
UAlert(icon="rocket", title="Lancement!")

# Heart
UAlert(icon="heart", title="Favori")

# Sparkles
UAlert(icon="sparkles", title="Nouveau!")

# Zap
UAlert(icon="zap", title="Rapide!")
```

## 👤 Avatar

### Avec Avatar

```
┌─────────────────────────────────────────┐
│ 👤  Nouveau message                  × │
│     De John Doe                         │
└─────────────────────────────────────────┘
```

```python
UAlert(
    title="Nouveau message",
    description="De John Doe",
    avatar="path/to/avatar.png"
)
```

## ⏱️ Comportements Temporels

### Sans Timeout

```
Alert reste affichée jusqu'à fermeture manuelle
```

### Avec Timeout

```
Alert disparaît automatiquement après X secondes
Animation de fade out
```

```python
UAlert(title="Auto-close", timeout=5)
```

## 🎬 Animations

### Apparition

```
Opacity: 0 → 1
Duration: 0.2s
Easing: Linear
```

### Disparition

```
Opacity: 1 → 0
Duration: 0.2s
Easing: Linear
Puis: Retrait du parent
```

## 📐 Anatomie Complète

```
┌─────────────────────────────────────────────────────┐
│                                                     │
│  [Icon/Avatar]  [Content]              [Close]     │
│                                                     │
│  ┌──┐           ┌─────────────────┐    ┌──┐       │
│  │ℹ │           │ Titre (bold)    │    │× │       │
│  └──┘           │ Description     │    └──┘       │
│                 │ [Action1][Act2] │               │
│                 └─────────────────┘               │
│                                                     │
└─────────────────────────────────────────────────────┘

Spacing: 12px entre éléments
Padding: 16px horizontal, 12px vertical
Radius: 8px
```

## 🎯 Cas d'Usage

### 1. Notification Simple

```python
UAlert(
    title="Sauvegardé",
    alert_type="success",
    timeout=3
)
```

**Quand:** Confirmation rapide
**Variant:** soft
**Timeout:** 3-5s

### 2. Erreur Critique

```python
UAlert(
    title="Erreur Critique",
    description="Le système a rencontré une erreur",
    alert_type="error",
    variant="solid",
    closable=True
)
```

**Quand:** Erreur importante
**Variant:** solid
**Timeout:** Aucun

### 3. Confirmation d'Action

```python
UAlert(
    title="Supprimer?",
    description="Cette action est irréversible",
    alert_type="warning",
    actions=[
        {"label": "Supprimer", "callback": delete},
        {"label": "Annuler", "callback": cancel}
    ]
)
```

**Quand:** Action destructive
**Variant:** soft/outline
**Timeout:** Aucun

### 4. Info Discrète

```python
UAlert(
    title="Astuce",
    description="Utilisez Ctrl+S pour sauvegarder",
    variant="subtle",
    timeout=10
)
```

**Quand:** Aide contextuelle
**Variant:** subtle
**Timeout:** 10s

### 5. Notification avec Action

```python
UAlert(
    title="Mise à jour disponible",
    description="Version 2.0 est disponible",
    icon="download",
    actions=[
        {"label": "Mettre à jour", "callback": update}
    ],
    timeout=0
)
```

**Quand:** Action optionnelle
**Variant:** soft
**Timeout:** Aucun ou long

## 🎨 Palette de Couleurs

### Couleurs Standard

- **blue** (info) - Informations
- **green** (success) - Succès
- **red** (error) - Erreurs
- **orange** (warning) - Avertissements

### Couleurs Custom

- **purple** - Features, nouveautés
- **pink** - Favoris, likes
- **cyan** - Données, stats
- **teal** - Nature, environnement
- **yellow** - Attention légère
- **gray** - Neutre

```python
UAlert(color="purple", title="Nouveau!")
```

## 📊 Matrice de Décision

| Situation       | Type    | Variant | Timeout | Actions   |
| --------------- | ------- | ------- | ------- | --------- |
| Succès simple   | success | soft    | 3s      | Non       |
| Erreur critique | error   | solid   | Non     | Non       |
| Confirmation    | warning | soft    | Non     | Oui       |
| Info discrète   | info    | subtle  | 10s     | Non       |
| Notification    | info    | soft    | 5s      | Optionnel |
| Action requise  | warning | outline | Non     | Oui       |

## 🚀 Exemples Complets

### E-commerce: Ajout au panier

```python
UAlert(
    title="Ajouté au panier",
    description="Nike Air Max 90",
    icon="shopping-cart",
    color="green",
    variant="soft",
    timeout=3,
    actions=[
        {"label": "Voir le panier", "callback": view_cart}
    ]
)
```

### Dashboard: Erreur de connexion

```python
UAlert(
    title="Connexion perdue",
    description="Impossible de se connecter au serveur",
    alert_type="error",
    variant="solid",
    actions=[
        {"label": "Réessayer", "callback": retry}
    ]
)
```

### Social: Nouveau message

```python
UAlert(
    title="Nouveau message",
    description="De @john_doe",
    avatar="https://...",
    color="blue",
    variant="soft",
    timeout=5,
    actions=[
        {"label": "Voir", "callback": view_message}
    ]
)
```

### Admin: Confirmation de suppression

```python
UAlert(
    title="Supprimer l'utilisateur?",
    description="Cette action est irréversible",
    alert_type="warning",
    variant="outline",
    actions=[
        {"label": "Supprimer", "callback": delete_user},
        {"label": "Annuler", "callback": lambda a: a.dismiss()}
    ]
)
```

## 🎯 Best Practices

1. **Utilisez soft par défaut** - Équilibré et polyvalent
2. **solid pour les erreurs critiques** - Impact visuel fort
3. **subtle pour les infos non-urgentes** - Discret
4. **outline pour les confirmations** - Claire et définie
5. **Timeout 3-5s pour les succès** - Assez long pour lire
6. **Pas de timeout pour les erreurs** - L'utilisateur doit voir
7. **Actions pour les choix** - Guidez l'utilisateur
8. **Callbacks pour le tracking** - Mesurez les interactions

Voilà! Le UAlert est maintenant un composant moderne et complet! 🎉
