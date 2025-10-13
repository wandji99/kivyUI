# Mise à jour du README pour les icônes

## Section à ajouter dans le README principal

### Dans "Fonctionnalités"

Ajouter cette ligne :

```markdown
- 🎨 **1000+ icônes Lucide** : Système d'icônes moderne intégré
```

### Nouvelle section "Icônes"

Ajouter après la section "Usage rapide" :

````markdown
## 🎨 Icônes

KivyUI intègre **Lucide Icons**, une bibliothèque de plus de 1000 icônes modernes.

### Installation des icônes

```bash
# Télécharger la font Lucide
wget -O kivyui/data/fonts/lucide.ttf https://github.com/lucide-icons/lucide/releases/latest/download/lucide.ttf

# Générer le mapping
pip install fonttools
python scripts/extract_font_mapping.py
```
````

### Usage

```python
from kivyui.widgets import UButton, UTabs
from kivyui.icons import Icon

# Dans les widgets
button = UButton(text='Save', icon='save', color='green')
tabs.add_tab('home', 'Home', content, icon='home')

# Widget Icon
icon = Icon('user', size=32, color=(1, 1, 1, 1))
```

### Icônes disponibles

Plus de 1000 icônes : `home`, `user`, `settings`, `search`, `bell`, `mail`, `heart`, `star`, `check`, `x`, `plus`, `minus`, `edit`, `trash`, `save`, `download`, `upload`, et bien plus !

Voir la liste complète : [lucide.dev/icons](https://lucide.dev/icons/)

### Documentation

Documentation complète : [docs/icons.md](docs/icons.md)

Démo interactive :

```bash
python examples/icons_demo.py
```

````

### Dans "Documentation"

Ajouter :
```markdown
- [Système d'icônes](docs/icons.md) - Guide complet des icônes Lucide
````
