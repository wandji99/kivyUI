"""
Gestionnaire de la font d'icônes Lucide
"""
from kivy.core.text import LabelBase
from pathlib import Path
import json


class IconFont:
    """Gestionnaire de la font d'icônes Lucide"""
    
    FONT_NAME = 'LucideIcons'
    _font_loaded = False
    _icons_map = {}
    
    @classmethod
    def load(cls):
        """Charge la font et le mapping"""
        if cls._font_loaded:
            return
        
        # Charger la font
        font_path = Path(__file__).parent.parent / 'data' / 'fonts' / 'lucide.ttf'
        
        if not font_path.exists():
            print(f"Warning: Lucide font not found at {font_path}")
            print("Icons will not be available. Please download lucide.ttf")
            cls._font_loaded = True  # Mark as loaded to avoid repeated warnings
            return
        
        try:
            LabelBase.register(
                name=cls.FONT_NAME,
                fn_regular=str(font_path)
            )
        except Exception as e:
            print(f"Error loading Lucide font: {e}")
            cls._font_loaded = True
            return
        
        # Charger le mapping
        mapping_path = font_path.parent / 'lucide_mapping.json'
        minimal_mapping_path = font_path.parent / 'lucide_mapping_minimal.json'
        
        # Essayer le mapping complet d'abord
        if mapping_path.exists():
            try:
                with open(mapping_path, 'r', encoding='utf-8') as f:
                    cls._icons_map = json.load(f)
                print(f"✓ Loaded full icon mapping")
            except Exception as e:
                print(f"Error loading icon mapping: {e}")
        # Sinon utiliser le mapping minimal
        elif minimal_mapping_path.exists():
            try:
                with open(minimal_mapping_path, 'r', encoding='utf-8') as f:
                    cls._icons_map = json.load(f)
                print(f"✓ Loaded minimal icon mapping ({len(cls._icons_map)} icons)")
                print(f"   For full icon set, download lucide.ttf and run scripts/generate_icon_mapping.py")
            except Exception as e:
                print(f"Error loading minimal mapping: {e}")
        else:
            print(f"Warning: No icon mapping found")
            print("Run scripts/generate_icon_mapping.py to generate it")
        
        cls._font_loaded = True
        
        if cls._icons_map:
            print(f"✓ Loaded {len(cls._icons_map)} Lucide icons")
    
    @classmethod
    def get(cls, name):
        """
        Obtient le caractère unicode pour une icône
        
        Args:
            name: Nom de l'icône (ex: 'home', 'user')
        
        Returns:
            str: Caractère unicode de l'icône ou '?' si non trouvée
        """
        cls.load()
        
        if not cls._icons_map:
            return '?'
        
        # Normaliser le nom (enlever 'lucide-' si présent)
        name = name.replace('lucide-', '').replace('_', '-')
        
        # Chercher dans le mapping
        unicode_char = cls._icons_map.get(name)
        
        if unicode_char is None:
            # Essayer sans tirets
            name_no_dash = name.replace('-', '')
            unicode_char = cls._icons_map.get(name_no_dash)
        
        if unicode_char is None:
            print(f"Warning: Icon '{name}' not found")
            return '?'
        
        return unicode_char
    
    @classmethod
    def exists(cls, name):
        """
        Vérifie si une icône existe
        
        Args:
            name: Nom de l'icône
        
        Returns:
            bool: True si l'icône existe
        """
        cls.load()
        name = name.replace('lucide-', '').replace('_', '-')
        return name in cls._icons_map
    
    @classmethod
    def list_icons(cls):
        """
        Liste toutes les icônes disponibles
        
        Returns:
            list: Liste triée des noms d'icônes
        """
        cls.load()
        return sorted(cls._icons_map.keys())
    
    @classmethod
    def search(cls, query):
        """
        Recherche des icônes par nom
        
        Args:
            query: Terme de recherche
        
        Returns:
            list: Liste des icônes correspondantes
        """
        cls.load()
        query = query.lower()
        return [name for name in cls._icons_map.keys() if query in name.lower()]
    
    @classmethod
    def count(cls):
        """
        Retourne le nombre d'icônes disponibles
        
        Returns:
            int: Nombre d'icônes
        """
        cls.load()
        return len(cls._icons_map)
