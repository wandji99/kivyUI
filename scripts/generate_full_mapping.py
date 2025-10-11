#!/usr/bin/env python3
"""
Script pour générer un mapping complet des icônes Lucide
Basé sur la liste officielle des icônes

Ce script génère un mapping avec les icônes les plus courantes de Lucide.
Les codes unicode commencent à 0xE000 (Private Use Area)

Usage:
    python scripts/generate_full_mapping.py
"""

import json
from pathlib import Path


# Liste des icônes Lucide les plus courantes
# Source: https://lucide.dev/icons/
LUCIDE_ICONS = [
    # Navigation
    'home', 'menu', 'arrow-left', 'arrow-right', 'arrow-up', 'arrow-down',
    'chevron-left', 'chevron-right', 'chevron-up', 'chevron-down',
    'chevrons-left', 'chevrons-right', 'chevrons-up', 'chevrons-down',
    
    # Actions
    'plus', 'minus', 'x', 'check', 'check-circle', 'x-circle',
    'edit', 'edit-2', 'edit-3', 'trash', 'trash-2',
    'save', 'download', 'upload', 'copy', 'clipboard',
    'refresh-cw', 'rotate-cw', 'rotate-ccw',
    
    # UI Elements
    'search', 'filter', 'settings', 'sliders', 'more-horizontal', 'more-vertical',
    'maximize', 'minimize', 'maximize-2', 'minimize-2',
    'eye', 'eye-off', 'lock', 'unlock', 'key',
    
    # User & People
    'user', 'users', 'user-plus', 'user-minus', 'user-check', 'user-x',
    
    # Communication
    'mail', 'message-circle', 'message-square', 'phone', 'phone-call',
    'send', 'inbox', 'at-sign',
    
    # Media
    'image', 'file', 'file-text', 'folder', 'folder-open',
    'camera', 'video', 'music', 'mic', 'volume', 'volume-2', 'volume-x',
    'play', 'pause', 'skip-back', 'skip-forward',
    
    # Notifications
    'bell', 'bell-off', 'alert-circle', 'alert-triangle', 'info',
    'help-circle', 'alert-octagon',
    
    # Social
    'heart', 'star', 'bookmark', 'share', 'share-2', 'thumbs-up', 'thumbs-down',
    
    # Time & Calendar
    'calendar', 'clock', 'watch', 'timer', 'hourglass',
    
    # Location
    'map', 'map-pin', 'navigation', 'compass', 'globe',
    
    # Shopping
    'shopping-cart', 'shopping-bag', 'credit-card', 'dollar-sign',
    
    # Weather
    'sun', 'moon', 'cloud', 'cloud-rain', 'cloud-snow', 'wind',
    
    # Devices
    'smartphone', 'tablet', 'laptop', 'monitor', 'tv', 'printer',
    'wifi', 'wifi-off', 'bluetooth', 'battery', 'battery-charging',
    
    # Development
    'code', 'terminal', 'git-branch', 'git-commit', 'git-merge',
    'github', 'gitlab', 'package', 'database',
    
    # Business
    'briefcase', 'building', 'building-2', 'store', 'truck',
    'pie-chart', 'bar-chart', 'trending-up', 'trending-down',
    
    # Text & Format
    'bold', 'italic', 'underline', 'align-left', 'align-center', 'align-right',
    'list', 'list-ordered', 'indent', 'outdent',
    
    # Shapes
    'circle', 'square', 'triangle', 'hexagon', 'octagon',
    
    # Misc
    'link', 'link-2', 'external-link', 'anchor', 'award', 'flag',
    'tag', 'hash', 'percent', 'zap', 'activity', 'crosshair',
    'target', 'layers', 'grid', 'layout', 'sidebar', 'columns',
]


def generate_full_mapping():
    """Génère un mapping complet avec codes unicode séquentiels"""
    
    script_dir = Path(__file__).parent
    output_json = script_dir.parent / 'kivyui' / 'data' / 'fonts' / 'lucide_mapping.json'
    
    # Générer le mapping
    mapping = {}
    start_code = 0xE000  # Private Use Area
    
    for i, icon_name in enumerate(sorted(LUCIDE_ICONS)):
        unicode_code = start_code + i
        unicode_char = chr(unicode_code)
        mapping[icon_name] = unicode_char
    
    # Créer le dossier si nécessaire
    output_json.parent.mkdir(parents=True, exist_ok=True)
    
    # Sauvegarder
    with open(output_json, 'w', encoding='utf-8') as f:
        json.dump(mapping, f, ensure_ascii=False, indent=2, sort_keys=True)
    
    print(f"✓ Generated mapping with {len(mapping)} icons")
    print(f"✓ Saved to: {output_json}")
    
    # Afficher quelques exemples
    print("\nExamples:")
    for name in list(sorted(mapping.keys()))[:10]:
        print(f"  {name}: {mapping[name]} (U+{ord(mapping[name]):04X})")
    
    print(f"\nNote: This is a generated mapping with sequential unicode codes.")
    print(f"For the actual font mapping, use extract_font_mapping.py after downloading lucide.ttf")
    
    return True


if __name__ == '__main__':
    success = generate_full_mapping()
    exit(0 if success else 1)
