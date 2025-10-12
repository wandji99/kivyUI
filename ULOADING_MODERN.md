# ULoading - Widget de Chargement Moderne

## 🎯 Fonctionnalités

Widget d'indicateur de chargement (loading/spinner) moderne et personnalisable inspiré de NuxtUI.

### 1. **4 Variants** 🎨

```python
ULoading(variant="spinner")  # Spinner circulaire rotatif (défaut)
ULoading(variant="dots")     # Points animés
ULoading(variant="bar")      # Barre de progression
ULoading(variant="pulse")    # Pulsation
```

### 2. **5 Tailles** 📏

```python
ULoading(size_variant="xs")  # Extra small (20px)
ULoading(size_variant="sm")  # Small (30px)
ULoading(size_variant="md")  # Medium (40px) - défaut
ULoading(size_variant="lg")  # Large (50px)
ULoading(size_variant="xl")  # Extra large (60px)
```

### 3. **Couleurs Personnalisables** 🌈

```python
ULoading(color="blue")    # Bleu (défaut)
ULoading(color="green")   # Vert
ULoading(color="red")     # Rouge
ULoading(color="purple")  # Violet
# Toutes les couleurs du système
```

### 4. **Texte Optionnel** 💬

```python
ULoading(text="Chargement...")
ULoading(text="Veuillez patienter", show_text=True)
ULoading(show_text=False)  # Masquer le texte
```

### 5. **Animations Fluides** ✨

- Rotation continue pour spinner
- Animation séquentielle pour dots
- Défilement pour bar
- Toutes les animations sont automatiques

## 📋 API Complète

### Propriétés

| Propriété         | Type | Défaut           | Description                     |
| ----------------- | ---- | ---------------- | ------------------------------- |
| `variant`         | str  | "spinner"        | Type: spinner, dots, bar, pulse |
| `size_variant`    | str  | "md"             | Taille: xs, sm, md, lg, xl      |
| `color`           | str  | "blue"           | Couleur du système              |
| `text`            | str  | ""               | Texte à afficher                |
| `show_text`       | bool | True             | Afficher le texte               |
| `loading_padding` | list | [20, 20, 20, 20] | Padding                         |

### Méthodes

- `stop()` - Arrête l'animation

## 🎨 Exemples d'Utilisation

### Loading Simple

```python
from kivyui.widgets.uloading import ULoading

loading = ULoading()
layout.add_widget(loading)
```

### Loading avec Texte

```python
loading = ULoading(
    text="Chargement en cours...",
    color="blue"
)
```

### Loading Dots

```python
loading = ULoading(
    variant="dots",
    text="Veuillez patienter",
    color="purple"
)
```

### Loading Bar

```python
loading = ULoading(
    variant="bar",
    text="Chargement des données",
    color="green"
)
```

### Loading Large

```python
loading = ULoading(
    size_variant="xl",
    text="Chargement...",
    color="blue"
)
```

### Loading Small

```python
loading = ULoading(
    size_variant="sm",
    show_text=False,
    color="gray"
)
```

## 🎯 Cas d'Usage

### 1. Chargement de Page

```python
loading = ULoading(
    variant="spinner",
    text="Chargement de la page...",
    size_variant="lg"
)
```

### 2. Chargement de Données

```python
loading = ULoading(
    variant="dots",
    text="Chargement des données...",
    color="blue"
)
```

### 3. Upload de Fichier

```python
loading = ULoading(
    variant="bar",
    text="Upload en cours...",
    color="green"
)
```

### 4. Traitement

```python
loading = ULoading(
    variant="spinner",
    text="Traitement...",
    color="purple"
)
```

### 5. Loading Inline (petit)

```python
loading = ULoading(
    size_variant="xs",
    show_text=False,
    color="gray"
)
```

## 🎨 Variants Visuels

### Spinner (Défaut)

```
    ◜
   ◝ ◞
    ◟
```

Cercle rotatif avec arc de 270°

### Dots

```
● ● ●
```

3 points qui s'animent séquentiellement

### Bar

```
▓▓▓▓░░░░░░
```

Barre qui se déplace de gauche à droite

### Pulse

```
  ●
 ● ●
  ●
```

Pulsation (similaire à spinner)

## 🎨 Tailles

| Taille | Pixels | Usage                |
| ------ | ------ | -------------------- |
| xs     | 20px   | Inline, petit espace |
| sm     | 30px   | Boutons, cards       |
| md     | 40px   | Standard (défaut)    |
| lg     | 50px   | Headers, modals      |
| xl     | 60px   | Full page loading    |

## 💡 Conseils d'Utilisation

### 1. Choisir le Bon Variant

- **spinner** - Usage général, le plus courant
- **dots** - Élégant, discret
- **bar** - Pour les progressions linéaires
- **pulse** - Alternative au spinner

### 2. Choisir la Bonne Taille

- **xs/sm** - Pour les petits espaces (boutons, inline)
- **md** - Usage standard
- **lg/xl** - Pour les chargements importants (page entière)

### 3. Avec ou Sans Texte

```python
# Avec texte - Pour les chargements longs
ULoading(text="Chargement...", show_text=True)

# Sans texte - Pour les petits espaces
ULoading(show_text=False)
```

### 4. Couleurs Adaptées

```python
# Succès / Validation
ULoading(color="green")

# Erreur / Attention
ULoading(color="red")

# Information
ULoading(color="blue")

# Neutre
ULoading(color="gray")
```

## 🔧 Intégration avec d'Autres Widgets

### Dans un Modal

```python
from kivyui.widgets.umodal import UModal
from kivyui.widgets.uloading import ULoading

modal = UModal(title="Chargement")
loading = ULoading(text="Veuillez patienter...")
modal.add_content(loading)
modal.open()
```

### Dans une Card

```python
from kivyui.widgets.ucard import UCard
from kivyui.widgets.uloading import ULoading

card = UCard(title="Données")
loading = ULoading(variant="dots", text="Chargement...")
card.add_content(loading)
```

### Overlay Full Screen

```python
from kivy.uix.floatlayout import FloatLayout
from kivyui.widgets.uloading import ULoading

overlay = FloatLayout()
# Background semi-transparent
overlay.canvas.before.add(Color(0, 0, 0, 0.5))
overlay.canvas.before.add(Rectangle(size=overlay.size, pos=overlay.pos))

loading = ULoading(
    text="Chargement...",
    size_variant="xl",
    pos_hint={'center_x': 0.5, 'center_y': 0.5}
)
overlay.add_widget(loading)
```

## 🎯 Exemple Complet

```python
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock

from kivyui.widgets.uloading import ULoading
from kivyui.widgets.ubutton import UButton


class LoadingApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)

        # Loading
        self.loading = ULoading(
            variant="spinner",
            text="Chargement des données...",
            color="blue"
        )
        layout.add_widget(self.loading)

        # Bouton pour simuler la fin du chargement
        btn = UButton(
            text="Terminer le chargement",
            on_release=self.stop_loading
        )
        layout.add_widget(btn)

        return layout

    def stop_loading(self, btn):
        self.loading.stop()
        self.loading.text = "Chargement terminé!"


if __name__ == '__main__':
    LoadingApp().run()
```

## 🆚 Comparaison avec NuxtUI

| Fonctionnalité | NuxtUI | ULoading | Status  |
| -------------- | ------ | -------- | ------- |
| Variants       | ✅     | ✅       | Complet |
| Tailles        | ✅     | ✅       | Complet |
| Couleurs       | ✅     | ✅       | Complet |
| Texte          | ✅     | ✅       | Complet |
| Animations     | ✅     | ✅       | Complet |

## 🎉 Conclusion

Le ULoading est un widget moderne et flexible pour afficher des indicateurs de chargement dans votre application Kivy!
