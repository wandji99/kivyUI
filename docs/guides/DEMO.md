# 🎨 KivyUI - Démo Interactive

Application de démonstration complète de tous les widgets de la bibliothèque KivyUI.

## 🚀 Lancement de la démo

```bash
# Activer l'environnement virtuel
source .venv/bin/activate  # Linux/Mac
# ou
.venv\Scripts\activate  # Windows

# Lancer la démo
python main.py
```

## 📦 Widgets démontrés

### 1. **UButton** - Boutons

- ✅ Variants : solid, outline, ghost, soft
- ✅ Couleurs : 18 thèmes de couleurs
- ✅ Icônes : gauche, droite
- ✅ Boutons arrondis
- ✅ États hover et événements

### 2. **UCard** - Cartes

- ✅ Variants : elevated, outlined, filled
- ✅ Structure : header, content, footer
- ✅ Composants : UCardTitle, UCardDescription
- ✅ Personnalisation des couleurs

### 3. **UTextInput** - Champs de texte

- ✅ Thèmes de couleurs
- ✅ Placeholder/hint text
- ✅ Mode multiline
- ✅ Validation et événements

### 4. **UToggle** - Interrupteurs

- ✅ Tailles : small, medium, large
- ✅ Animations fluides
- ✅ États actif/inactif
- ✅ Couleurs personnalisables

### 5. **UCheckbox** - Cases à cocher

- ✅ Thèmes de couleurs
- ✅ Labels associés
- ✅ Groupes de checkboxes
- ✅ États checked/unchecked

### 6. **USlider** - Curseurs

- ✅ Valeurs min/max configurables
- ✅ Labels avec valeurs
- ✅ Couleurs personnalisables
- ✅ Événements de changement

### 7. **USelect** - Listes déroulantes

- ✅ Options simples ou avec valeurs
- ✅ Placeholder
- ✅ Labels et messages d'erreur
- ✅ Événements de sélection

### 8. **UBadge** - Badges et indicateurs

- ✅ Badges simples
- ✅ Badges avec points (UBadgeDot)
- ✅ Badges avec nombres (UBadgeNumber)
- ✅ Badges de statut et notifications

### 9. **UAlert** - Alertes et notifications

- ✅ Types : success, info, warning, error
- ✅ Titres et descriptions
- ✅ Bouton de fermeture
- ✅ Icônes automatiques

### 10. **UModal** - Fenêtres modales

- ✅ Modal simple
- ✅ Modal avec formulaire
- ✅ Modal de confirmation
- ✅ Overlay personnalisable
- ✅ Boutons de footer

### 11. **UTabs** - Navigation par onglets

- ✅ Onglets multiples
- ✅ Badges sur onglets
- ✅ Contenu dynamique
- ✅ Onglets désactivés

### 12. **UDataTable** - Tableau de données

- ✅ Colonnes configurables
- ✅ Tri par colonnes
- ✅ Sélection de lignes
- ✅ Lignes alternées (striped)

## 🎯 Fonctionnalités de la démo

### Interface moderne

- Design sombre et élégant
- Sections organisées par widget
- Navigation fluide avec ScrollView
- Header avec branding

### Interactivité

- Tous les widgets sont fonctionnels
- Événements loggés dans la console
- Modals interactifs
- Formulaires avec validation

### Exemples complets

- Chaque widget montré avec ses variants
- Exemples de couleurs
- Cas d'usage pratiques
- Code réutilisable

## 🛠️ Structure du code

```python
class KivyUIDemo(App):
    def build(self):
        # Construction de l'interface
        self.build_intro_section()
        self.build_buttons_section()
        self.build_cards_section()
        # ... autres sections

    def build_xxx_section(self):
        # Chaque widget a sa propre section
        # avec exemples et variants
```

## 📝 Personnalisation

### Ajouter un nouveau widget à la démo

```python
def build_my_widget_section(self):
    """Section pour mon widget"""
    section = self.create_section()
    section.add_widget(self.create_title('MonWidget - Description'))

    # Ajouter vos exemples ici
    my_widget = MonWidget(color='blue')
    section.add_widget(my_widget)

    self.main_content.add_widget(section)
```

### Modifier les couleurs du thème

Éditez les couleurs dans `kivyui/data/colors.py` :

```python
colors = {
    'custom': {
        'fill': rgba('#your_color'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#hover_color'),
        'outline_hover': rgba('#outline_color')
    }
}
```

## 🎨 Système de couleurs

18 thèmes de couleurs disponibles :

- green, blue, red, purple, orange
- cyan, pink, violet, indigo, teal
- emerald, lime, amber, yellow, rose
- stone, neutral, zinc

Chaque couleur a 4 variants :

- `fill` : Couleur de remplissage
- `font` : Couleur du texte
- `fill_hover` : Couleur au survol
- `outline_hover` : Couleur de bordure au survol

## 🔍 Événements et callbacks

La démo montre comment gérer les événements :

```python
# Bouton
button.bind(on_release=lambda x: print('Clicked!'))

# Toggle
toggle.bind(active=lambda instance, value: print(f'Active: {value}'))

# Select
select.bind(selected_value=lambda instance, value: print(f'Selected: {value}'))

# DataTable
table.bind(on_row_select=lambda table, idx, row: print(f'Row: {row}'))
```

## 📚 Documentation

Pour plus d'informations sur chaque widget, consultez :

- `docs/widgets/` : Documentation détaillée de chaque widget
- `docs/README.md` : Index de la documentation
- Code source dans `kivyui/widgets/`

## 🐛 Débogage

Si vous rencontrez des problèmes :

1. Vérifiez que Kivy est installé : `pip list | grep -i kivy`
2. Vérifiez les dépendances : `pip install -e .`
3. Consultez les logs dans la console
4. Vérifiez que tous les fichiers d'icônes existent dans `kivyui/data/icons/`

## 💡 Conseils d'utilisation

1. **Performance** : La démo charge tous les widgets. Pour une app réelle, importez uniquement ce dont vous avez besoin.

2. **Responsive** : Ajustez les `size_hint` et `size` selon vos besoins.

3. **Thèmes** : Utilisez des couleurs cohérentes dans toute votre application.

4. **Événements** : Bindez toujours les événements pour l'interactivité.

5. **Validation** : Utilisez les messages d'erreur des USelect et UTextInput.

## 🚀 Prochaines étapes

Après avoir exploré la démo :

1. Consultez la documentation complète dans `docs/`
2. Créez votre propre application avec KivyUI
3. Personnalisez les widgets selon vos besoins
4. Contribuez avec de nouveaux widgets ou améliorations

## 📄 Licence

KivyUI est distribué sous licence MIT.

---

**Bon développement avec KivyUI ! 🎉**
