# 🚀 Guide de démarrage rapide - KivyUI

Bienvenue dans KivyUI ! Ce guide vous aidera à démarrer rapidement avec la bibliothèque.

## 📋 Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)
- Environnement virtuel (recommandé)

## ⚡ Installation rapide

### 1. Cloner le projet

```bash
git clone https://github.com/votre-repo/kivyui.git
cd kivyui
```

### 2. Créer un environnement virtuel

```bash
# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate

# Windows
python -m venv .venv
.venv\Scripts\activate
```

### 3. Installer les dépendances

```bash
pip install -e .
```

## 🎮 Lancer la démo

La façon la plus rapide de découvrir KivyUI est de lancer la démo interactive :

```bash
# Linux/Mac
./run_demo.sh

# Windows
run_demo.bat

# Ou directement avec Python
python main.py
```

La démo vous montrera tous les widgets disponibles avec leurs variants et fonctionnalités.

## 🧪 Tester un widget spécifique

Pour tester rapidement un widget particulier :

```bash
# Tester les boutons
python test_widget.py button

# Tester les cartes
python test_widget.py card

# Tester les modals
python test_widget.py modal

# Voir tous les widgets disponibles
python test_widget.py
```

## 💻 Votre première application

Créez un fichier `my_app.py` :

```python
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivyui.widgets import UButton, UCard, UCardHeader, UCardTitle, UCardContent

class MyFirstApp(App):
    def build(self):
        # Layout principal
        layout = BoxLayout(
            orientation='vertical',
            padding=50,
            spacing=20
        )

        # Créer une carte
        card = UCard(variant='elevated', color='blue')

        # Header de la carte
        header = UCardHeader()
        header.add_widget(UCardTitle(text='Ma Première App KivyUI'))
        card.add_widget(header)

        # Contenu de la carte
        content = UCardContent()

        # Ajouter un bouton
        button = UButton(
            text='Cliquez-moi !',
            color='green',
            variant='solid'
        )
        button.bind(on_release=self.on_button_click)
        content.add_widget(button)

        card.add_widget(content)
        layout.add_widget(card)

        return layout

    def on_button_click(self, instance):
        print('Bouton cliqué !')
        instance.text = 'Merci !'

if __name__ == '__main__':
    MyFirstApp().run()
```

Lancez votre application :

```bash
python my_app.py
```

## 📚 Exemples prêts à l'emploi

Le dossier `examples/` contient des exemples complets :

```bash
# Exemples de base
python examples/quick_start.py
```

Éditez `examples/quick_start.py` et décommentez l'exemple que vous voulez tester.

## 🎨 Utiliser les couleurs

KivyUI propose 18 thèmes de couleurs :

```python
from kivyui.widgets import UButton

# Couleurs disponibles
colors = [
    'green', 'blue', 'red', 'purple', 'orange',
    'cyan', 'pink', 'violet', 'indigo', 'teal',
    'emerald', 'lime', 'amber', 'yellow', 'rose',
    'stone', 'neutral', 'zinc'
]

# Utiliser une couleur
button = UButton(text='Mon bouton', color='blue')
```

## 🔧 Variants disponibles

La plupart des widgets supportent plusieurs variants :

```python
# Variants pour UButton
button_solid = UButton(text='Solid', variant='solid')
button_outline = UButton(text='Outline', variant='outline')
button_ghost = UButton(text='Ghost', variant='ghost')
button_soft = UButton(text='Soft', variant='soft')

# Variants pour UCard
card_elevated = UCard(variant='elevated')
card_outlined = UCard(variant='outlined')
card_filled = UCard(variant='filled')
```

## 📖 Widgets disponibles

### Contrôles de formulaire

- `UButton` - Boutons interactifs
- `UTextInput` - Champs de texte
- `USelect` - Listes déroulantes
- `UCheckbox` - Cases à cocher
- `USlider` - Curseurs de valeurs
- `UToggle` - Interrupteurs

### Layout

- `UCard` - Cartes avec structure
- `UModal` - Fenêtres modales
- `UTabs` - Navigation par onglets

### Feedback

- `UAlert` - Alertes et notifications
- `UBadge` - Badges et indicateurs

### Données

- `UDataTable` - Tableaux de données
- `DatePicker` - Sélecteur de dates

### Navigation

- `UDropDown` - Menus déroulants

## 🎯 Prochaines étapes

1. **Explorez la démo** : `python main.py`
2. **Lisez la documentation** : Consultez `docs/widgets/`
3. **Testez les exemples** : Modifiez `examples/quick_start.py`
4. **Créez votre app** : Utilisez les widgets dans votre projet
5. **Personnalisez** : Adaptez les couleurs et styles à vos besoins

## 📝 Structure d'un widget typique

```python
from kivyui.widgets import UButton

# Créer le widget
widget = UButton(
    text='Mon texte',           # Texte affiché
    color='blue',               # Thème de couleur
    variant='solid',            # Variant visuel
    size_hint_x=None,          # Taille relative
    width=150                   # Taille fixe
)

# Lier un événement
widget.bind(on_release=callback_function)

# Ajouter à un layout
layout.add_widget(widget)
```

## 🔍 Événements courants

```python
# Bouton cliqué
button.bind(on_release=lambda x: print('Cliqué!'))

# Toggle changé
toggle.bind(active=lambda instance, value: print(f'Actif: {value}'))

# Checkbox cochée
checkbox.bind(checked=lambda instance, value: print(f'Coché: {value}'))

# Slider modifié
slider.bind(value=lambda instance, value: print(f'Valeur: {value}'))

# Select changé
select.bind(selected_value=lambda instance, value: print(f'Sélectionné: {value}'))

# Ligne de table sélectionnée
table.bind(on_row_select=lambda table, idx, row: print(f'Ligne: {row}'))
```

## 💡 Conseils

1. **Commencez simple** : Testez un widget à la fois
2. **Utilisez la démo** : C'est la meilleure référence
3. **Consultez les exemples** : Ils montrent les bonnes pratiques
4. **Lisez la doc** : Chaque widget est documenté dans `docs/widgets/`
5. **Expérimentez** : Changez les couleurs, variants et propriétés

## 🐛 Problèmes courants

### Kivy ne s'installe pas

```bash
# Essayez avec pip mis à jour
pip install --upgrade pip
pip install kivy
```

### Les icônes ne s'affichent pas

Vérifiez que le dossier `kivyui/data/icons/` existe et contient les fichiers PNG.

### Erreur d'import

Assurez-vous d'avoir installé le package en mode développement :

```bash
pip install -e .
```

## 📞 Besoin d'aide ?

- 📖 Documentation : `docs/README.md`
- 💬 Issues : GitHub Issues
- 📧 Email : Voir le README principal

## 🎉 Vous êtes prêt !

Vous avez maintenant tout ce qu'il faut pour créer de superbes interfaces avec KivyUI.

Bon développement ! 🚀
