#!/usr/bin/env python3
"""
Script pour extraire le mapping des icônes directement depuis lucide.ttf
Utilise fontTools pour lire la font et extraire les glyphes

Installation:
    pip install fonttools

Usage:
    python scripts/extract_font_mapping.py
"""

import json
from pathlib import Path

try:
    from fontTools.ttLib import TTFont
except ImportError:
    print("Error: fonttools not installed")
    print("Install with: pip install fonttools")
    exit(1)


def extract_mapping_from_font():
    """Extrait le mapping depuis la font TTF"""
    
    # Chemins
    script_dir = Path(__file__).parent
    font_path = script_dir.parent / 'kivyui' / 'data' / 'fonts' / 'lucide.ttf'
    output_json = script_dir.parent / 'kivyui' / 'data' / 'fonts' / 'lucide_mapping.json'
    
    if not font_path.exists():
        print(f"Error: {font_path} not found")
        print("Please download lucide.ttf first:")
        print("wget -O kivyui/data/fonts/lucide.ttf https://github.com/lucide-icons/lucide/releases/latest/download/lucide.ttf")
        return False
    
    print(f"Reading font: {font_path}")
    
    try:
        # Charger la font
        font = TTFont(font_path)
        
        # Obtenir la table cmap (character map)
        cmap = font.getBestCmap()
        
        if not cmap:
            print("Error: No character map found in font")
            return False
        
        # Obtenir la table de noms des glyphes
        # Lucide utilise des noms descriptifs pour les glyphes
        glyph_order = font.getGlyphOrder()
        
        mapping = {}
        
        # Parcourir tous les caractères mappés
        for unicode_value, glyph_name in cmap.items():
            # Le nom du glyphe dans Lucide correspond au nom de l'icône
            # Ex: "home", "user", "settings", etc.
            icon_name = glyph_name
            
            # Nettoyer le nom (enlever les préfixes/suffixes si présents)
            if icon_name.startswith('uni'):
                # Certains glyphes ont des noms comme "uniE001"
                # On les ignore pour l'instant
                continue
            
            # Convertir le code unicode en caractère
            unicode_char = chr(unicode_value)
            
            # Ajouter au mapping
            mapping[icon_name] = unicode_char
        
        if not mapping:
            print("Warning: No icon names found in font")
            print("Trying alternative method...")
            
            # Méthode alternative: utiliser l'ordre des glyphes
            # et assumer que les icônes commencent à un certain code
            start_code = 0xE000  # Private Use Area
            
            for i, glyph_name in enumerate(glyph_order):
                if glyph_name in ['.notdef', '.null', 'nonmarkingreturn']:
                    continue
                
                # Vérifier si le glyphe a un mapping dans cmap
                unicode_value = None
                for code, name in cmap.items():
                    if name == glyph_name:
                        unicode_value = code
                        break
                
                if unicode_value:
                    mapping[glyph_name] = chr(unicode_value)
        
        if not mapping:
            print("Error: Could not extract any icons from font")
            return False
        
        # Sauvegarder
        output_json.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_json, 'w', encoding='utf-8') as f:
            json.dump(mapping, f, ensure_ascii=False, indent=2, sort_keys=True)
        
        print(f"\n✓ Extracted {len(mapping)} icons from font")
        print(f"✓ Saved to: {output_json}")
        
        # Afficher quelques exemples
        print("\nExamples:")
        for name in list(sorted(mapping.keys()))[:10]:
            print(f"  {name}: {mapping[name]} (U+{ord(mapping[name]):04X})")
        
        # Afficher des statistiques
        print(f"\nStatistics:")
        print(f"  Total icons: {len(mapping)}")
        print(f"  Glyph names: {len(glyph_order)}")
        
        return True
        
    except Exception as e:
        print(f"Error reading font: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    success = extract_mapping_from_font()
    exit(0 if success else 1)
