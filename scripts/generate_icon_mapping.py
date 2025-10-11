#!/usr/bin/env python3
"""
Script pour générer le mapping des icônes Lucide
Convertit le format Lucide en format KivyUI

Usage:
    python scripts/generate_icon_mapping.py
"""

import json
from pathlib import Path


def generate_mapping():
    """Génère le fichier de mapping des icônes"""
    
    # Chemins
    script_dir = Path(__file__).parent
    lucide_json = script_dir.parent / 'kivyui' / 'data' / 'fonts' / 'lucide.json'
    output_json = script_dir.parent / 'kivyui' / 'data' / 'fonts' / 'lucide_mapping.json'
    
    if not lucide_json.exists():
        print(f"Error: {lucide_json} not found")
        print("Please download lucide.json from Lucide repository:")
        print("https://raw.githubusercontent.com/lucide-icons/lucide/main/packages/lucide-static/font/lucide.json")
        return False
    
    print(f"Reading {lucide_json}...")
    
    # Charger le JSON Lucide
    try:
        with open(lucide_json, 'r', encoding='utf-8') as f:
            lucide_data = json.load(f)
    except Exception as e:
        print(f"Error reading lucide.json: {e}")
        return False
    
    # Convertir en mapping simple nom → unicode
    mapping = {}
    
    # Le format Lucide peut varier, essayons différentes structures
    if isinstance(lucide_data, dict):
        for icon_name, icon_data in lucide_data.items():
            if isinstance(icon_data, dict):
                # Format: {"icon-name": {"unicode": "e001"}}
                if 'unicode' in icon_data:
                    unicode_hex = icon_data['unicode']
                    try:
                        unicode_char = chr(int(unicode_hex, 16))
                        mapping[icon_name] = unicode_char
                    except ValueError:
                        print(f"Warning: Invalid unicode for {icon_name}: {unicode_hex}")
                # Format alternatif: {"icon-name": {"code": 57345}}
                elif 'code' in icon_data:
                    try:
                        unicode_char = chr(icon_data['code'])
                        mapping[icon_name] = unicode_char
                    except ValueError:
                        print(f"Warning: Invalid code for {icon_name}: {icon_data['code']}")
            elif isinstance(icon_data, str):
                # Format: {"icon-name": "e001"}
                try:
                    unicode_char = chr(int(icon_data, 16))
                    mapping[icon_name] = unicode_char
                except ValueError:
                    print(f"Warning: Invalid unicode for {icon_name}: {icon_data}")
    
    if not mapping:
        print("Error: No icons found in lucide.json")
        print("The file format might be different than expected")
        return False
    
    # Créer le dossier si nécessaire
    output_json.parent.mkdir(parents=True, exist_ok=True)
    
    # Sauvegarder
    with open(output_json, 'w', encoding='utf-8') as f:
        json.dump(mapping, f, ensure_ascii=False, indent=2, sort_keys=True)
    
    print(f"\n✓ Generated mapping with {len(mapping)} icons")
    print(f"✓ Saved to: {output_json}")
    
    # Afficher quelques exemples
    print("\nExamples:")
    for name in list(sorted(mapping.keys()))[:10]:
        print(f"  {name}: {mapping[name]} (U+{ord(mapping[name]):04X})")
    
    return True


if __name__ == '__main__':
    success = generate_mapping()
    exit(0 if success else 1)
