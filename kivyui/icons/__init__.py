"""
KivyUI Icons - Système d'icônes basé sur Lucide Icons

Usage:
    from kivyui.icons import Icon, icon
    
    # Widget Icon
    my_icon = Icon('home', size=24, color=(1, 1, 1, 1))
    
    # Helper pour obtenir le caractère
    home_char = icon('home')
    
    # Avec constantes (autocomplétion)
    from kivyui.icons.icon_names import Icons
    my_icon = Icon(Icons.HOME)
"""

from kivyui.icons.icon_font import IconFont
from kivyui.icons.icon_widget import Icon


def icon(name):
    """
    Helper pour obtenir le caractère unicode d'une icône
    
    Args:
        name: Nom de l'icône (ex: 'home', 'user', 'settings')
    
    Returns:
        str: Caractère unicode de l'icône
    
    Example:
        from kivy.uix.label import Label
        label = Label(text=icon('home'), font_name='LucideIcons')
    """
    return IconFont.get(name)


# Exports
__all__ = ['Icon', 'icon', 'IconFont']
