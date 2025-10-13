# 🧪 Tests KivyUI

Ce dossier contient tous les tests pour les widgets KivyUI.

## 📁 Structure des tests

### Tests par widget

Chaque widget a plusieurs types de tests :

- `test_*_modern.py` - Tests de la version moderne du widget
- `test_*_improved.py` - Tests des améliorations
- `test_*_quick.py` - Tests rapides de base
- `test_*_debug.py` - Tests de débogage

### Tests spéciaux

- `test_all_widgets_icons.py` - Test d'intégration des icônes
- `test_widgets_with_icons.py` - Test des widgets avec icônes
- `test_icons_simple.py` - Test simple du système d'icônes
- `test_widget.py` - Test générique

## 🚀 Exécuter les tests

### Test individuel

```bash
python tests/test_button_modern.py
```

### Test d'un widget spécifique

```bash
python tests/test_datatable_improved.py
```

### Test des icônes

```bash
python tests/test_icons_simple.py
```

## 📝 Widgets testés

### Contrôles

- ✅ UButton
- ✅ UTextInput
- ✅ USelect
- ✅ UCheckbox
- ✅ UToggle
- ✅ USlider

### Layout

- ✅ UCard
- ✅ UModal
- ✅ UTabs
- ✅ UDrawer

### Feedback

- ✅ UAlert
- ✅ UToast
- ✅ ULoading

### Navigation

- ✅ UDropdown
- ✅ UPopover

### Données

- ✅ UDataTable (tests multiples)
- ✅ DatePicker

### Système

- ✅ Icônes
- ✅ Intégration icônes + widgets

## 🔧 Ajouter un nouveau test

1. Créer un fichier `test_widget_name.py`
2. Importer le widget à tester
3. Créer une application Kivy de test
4. Tester les fonctionnalités principales

### Template de test

```python
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivyui.widgets import UWidget

class TestApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        # Créer le widget à tester
        widget = UWidget(
            color='blue',
            variant='solid'
        )

        layout.add_widget(widget)
        return layout

if __name__ == '__main__':
    TestApp().run()
```

## 📊 Couverture des tests

Les tests couvrent :

- ✅ Création des widgets
- ✅ Propriétés et variants
- ✅ Couleurs et thèmes
- ✅ Interactions utilisateur
- ✅ Animations
- ✅ Intégration des icônes

## 🐛 Tests de débogage

Les fichiers `*_debug.py` sont utilisés pour :

- Reproduire des bugs spécifiques
- Tester des cas limites
- Valider des corrections

## 📝 Notes

- Les tests sont des applications Kivy interactives
- Ils permettent de tester visuellement les widgets
- Certains tests incluent des logs pour le débogage
- Les tests peuvent être exécutés individuellement

---

Pour plus d'informations, consultez la [documentation principale](../docs/INDEX.md).
