# Lucide Icons Font

## Installation rapide

### Étape 1 : Télécharger la font

**Lien direct :** https://github.com/lucide-icons/lucide/releases/latest/download/lucide.ttf

```bash
# Avec wget
wget -O kivyui/data/fonts/lucide.ttf https://github.com/lucide-icons/lucide/releases/latest/download/lucide.ttf

# OU avec curl
curl -L -o kivyui/data/fonts/lucide.ttf https://github.com/lucide-icons/lucide/releases/latest/download/lucide.ttf
```

### Étape 2 : Générer le mapping

Vous avez **3 options** :

#### Option A : Extraire depuis la font (Recommandé) ⭐

```bash
pip install fonttools
python scripts/extract_font_mapping.py
```

Cette méthode extrait directement les noms d'icônes depuis lucide.ttf.

#### Option B : Mapping pré-généré

```bash
python scripts/generate_full_mapping.py
```

Génère un mapping avec ~200 icônes courantes (pas besoin de lucide.json).

#### Option C : Si vous avez lucide.json

```bash
python scripts/generate_icon_mapping.py
```

### Étape 3 : Générer les constantes (optionnel)

Pour l'autocomplétion IDE :

```bash
python scripts/generate_icon_constants.py
```

## Vérification

Après l'installation :

- ✅ `lucide.ttf` (~150KB)
- ✅ `lucide_mapping.json` (généré)
- ⭐ `icon_names.py` (optionnel)

## Test

```bash
python test_icons_simple.py
```

## Utilisation

```python
from kivyui.icons import Icon

# Simple
icon = Icon('home', size=24, color=(1, 1, 1, 1))

# Avec constantes
from kivyui.icons.icon_names import Icons
icon = Icon(Icons.HOME)
```

## Licence

Lucide Icons - Licence ISC
https://lucide.dev/license
