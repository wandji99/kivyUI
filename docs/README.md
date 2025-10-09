# Documentation KivyUI

Bienvenue dans la documentation complète de la bibliothèque KivyUI. Cette documentation fournit des informations détaillées sur tous les widgets disponibles, avec des exemples pratiques et des guides d'utilisation.

## Vue d'ensemble

KivyUI est une bibliothèque de widgets modernes pour Kivy, offrant une interface utilisateur cohérente et personnalisable. Chaque widget est conçu pour être facile à utiliser tout en offrant une grande flexibilité de personnalisation.

## Widgets disponibles

### Contrôles de formulaire

- **[UButton](widgets/UButton.md)** - Boutons avec variants (solid, outline, ghost, soft)
- **[UTextInput](widgets/UTextInput.md)** - Champs de saisie avec validation
- **[USelect](widgets/USelect.md)** - Listes de sélection avec options
- **[UCheckbox](widgets/UCheckbox.md)** - Cases à cocher avec groupes
- **[USlider](widgets/USlider.md)** - Curseurs avec plages de valeurs
- **[UToggle](widgets/UToggle.md)** - Commutateurs avec animations

### Layout et conteneurs

- **[UCard](widgets/UCard.md)** - Cartes avec header, contenu et footer
- **[UModal](widgets/UModal.md)** - Fenêtres modales avec overlay
- **[UTabs](widgets/UTabs.md)** - Onglets avec navigation

### Feedback et notifications

- **[UAlert](widgets/UAlert.md)** - Alertes avec différents types
- **[UBadge](widgets/UBadge.md)** - Badges avec variants et positionnement

### Affichage de données

- **[UDataTable](widgets/UDataTable.md)** - Tableaux de données avec tri et pagination
- **[DatePicker](widgets/DatePicker.md)** - Sélecteur de date avec formats
- **[UDropDown](widgets/UDropDown.md)** - Menus déroulants avec items

## Exemples et démonstrations

### Exemples de base

- **[Utilisation de base](examples/basic-usage.py)** - Exemples simples pour chaque widget
- **[Exemples avancés](examples/advanced-examples.py)** - Intégrations et cas d'usage complexes
- **[Application complète](examples/complete-app.py)** - Démonstration avec tous les widgets

## Guide de démarrage rapide

### Installation

```python
# Installation via pip (exemple)
pip install kivyui
```

### Utilisation de base

```python
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivyui.widgets.ubutton import UButton

class MyApp(App):
    def build(self):
        layout = BoxLayout()
        button = UButton(text="Mon bouton", variant="solid")
        layout.add_widget(button)
        return layout

MyApp().run()
```

## Structure de la documentation

Chaque widget est documenté avec la structure suivante :

1. **Description** - Vue d'ensemble et cas d'usage
2. **Propriétés** - Toutes les propriétés configurables
3. **Méthodes** - Méthodes publiques disponibles
4. **Événements** - Événements émis et callbacks
5. **Variants** - Différents styles disponibles
6. **Exemples** - Code d'exemple fonctionnel
7. **Bonnes pratiques** - Recommandations d'usage
8. **Limitations** - Limitations connues et solutions

## Navigation

- [Index des widgets par catégorie](#widgets-disponibles)
- [Exemples et démonstrations](#exemples-et-démonstrations)
- [Guide de démarrage](#guide-de-démarrage-rapide)

## Contribution

Pour contribuer à cette documentation ou signaler des erreurs, veuillez consulter le dépôt principal du projet.

---

_Documentation générée automatiquement pour KivyUI_
