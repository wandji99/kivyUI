#!/usr/bin/env python3
"""
Script pour générer les constantes d'icônes
Permet l'autocomplétion dans l'IDE

Usage:
    python scripts/generate_icon_constants.py
"""

import json
from pathlib import Path


def generate_constants():
    """Génère le fichier icon_names.py avec les constantes"""
    
    # Chemins
    script_dir = Path(__file__).parent
    mapping_json = script_dir.parent / 'kivyui' / 'data' / 'fonts' / 'lucide_mapping.json'
    output_py = script_dir.parent / 'kivyui' / 'icons' / 'icon_names.py'
    
    if not mapping_json.exists():
        print(f"Error: {mapping_json} not found")
        print("Run generate_icon_mapping.py first")
        return False
    
    print(f"Reading {mapping_json}...")
    
    # Charger le mapping
    try:
        with open(mapping_json, 'r', encoding='utf-8') as f:
            mapping = json.load(f)
    except Exception as e:
        print(f"Error reading mapping: {e}")
        return False
    
    # Générer le code Python
    lines = [
        '"""',
        'Icon name constants for IDE autocompletion',
        'Auto-generated - Do not edit manually',
        '',
        f'Total icons: {len(mapping)}',
        '"""',
        '',
        '',
        'class Icons:',
        '    """Constants for all available Lucide icons"""',
        ''
    ]
    
    # Ajouter les constantes
    for icon_name in sorted(mapping.keys()):
        # Convertir kebab-case en UPPER_SNAKE_CASE
        const_name = icon_name.upper().replace('-', '_')
        # Échapper les guillemets dans le nom
        safe_name = icon_name.replace("'", "\\'")
        lines.append(f"    {const_name} = '{safe_name}'")
    
    # Ajouter la liste complète
    lines.extend([
        '',
        '',
        '# List of all icon names',
        'ALL_ICONS = [',
    ])
    
    for icon_name in sorted(mapping.keys()):
        safe_name = icon_name.replace("'", "\\'")
        lines.append(f"    '{safe_name}',")
    
    lines.append(']')
    
    # Ajouter des helpers
    lines.extend([
        '',
        '',
        'def search_icons(query):',
        '    """Search icons by name"""',
        '    query = query.lower()',
        '    return [name for name in ALL_ICONS if query in name.lower()]',
        '',
        '',
        'def get_icon_count():',
        '    """Get total number of icons"""',
        '    return len(ALL_ICONS)',
    ])
    
    # Sauvegarder
    try:
        with open(output_py, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
            f.write('\n')  # Final newline
    except Exception as e:
        print(f"Error writing constants file: {e}")
        return False
    
    print(f"\n✓ Generated constants for {len(mapping)} icons")
    print(f"✓ Saved to: {output_py}")
    
    # Afficher quelques exemples
    print("\nExamples:")
    for name in list(sorted(mapping.keys()))[:10]:
        const_name = name.upper().replace('-', '_')
        print(f"  Icons.{const_name} = '{name}'")
    
    print(f"\n✓ You can now use: from kivyui.icons.icon_names import Icons")
    
    return True


if __name__ == '__main__':
    success = generate_constants()
    exit(0 if success else 1)
