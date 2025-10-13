from kivy.utils import rgba

# Couleurs pour l'état disabled (standardisées)
disabled_colors = {
    'bg': rgba('#f3f4f6'),      # gray-100
    'text': rgba('#9ca3af'),    # gray-400
    'border': rgba('#d1d5db'),  # gray-300
}

colors = {
    'green': {
        'fill': rgba('#4ade80'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#22c55e'),
        'outline_hover': rgba('#052e16')
    },
    'orange': {
        'fill': rgba('#fb923c'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#f97316'),
        'outline_hover': rgba('#431407')
    },
    'zinc': {
        'fill': rgba('#a1a1aa'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#71717a'),
        'outline_hover': rgba('#09090b')
    },
    'neutral': {
        'fill': rgba('#a3a3a3'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#737373'),
        'outline_hover': rgba('#0a0a0a')
    },
    'stone': {
        'fill': rgba('#a8a29e'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#78716c'),
        'outline_hover': rgba('#0c0a09')
    },
    'red': {
        'fill': rgba('#f87171'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#ef4444'),
        'outline_hover': rgba('#450a0a')
    },
    'amber': {
        'fill': rgba('#fbbf24'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#f59e0b'),
        'outline_hover': rgba('#451a03')
    },
    'yellow': {
        'fill': rgba('#facc15'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#eab308'),
        'outline_hover': rgba('#422006')
    },
    'lime': {
        'fill': rgba('#a3e635'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#84cc16'),
        'outline_hover': rgba('#1a2e05')
    },
    'emerald': {
        'fill': rgba('#34d399'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#10b981'),
        'outline_hover': rgba('#022c22')
    },
    'teal': {
        'fill': rgba('#2dd4bf'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#14b8a6'),
        'outline_hover': rgba('#042f2e')
    },
    'cyan': {
        'fill': rgba('#22d3ee'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#06b6d4'),
        'outline_hover': rgba('#083344')
    },
    'sky': {
        'fill': rgba('#38bdf8'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#0ea5e9'),
        'outline_hover': rgba('#082f49')
    },
    'blue': {
        'fill': rgba('#60a5fa'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#3b82f6'),
        'outline_hover': rgba('#172554')
    },
    'indigo': {
        'fill': rgba('#818cf8'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#6366f1'),
        'outline_hover': rgba('#1e1b4b')
    },
    'violet': {
        'fill': rgba('#a78bfa'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#8b5cf6'),
        'outline_hover': rgba('#2e1065')
    },
    'purple': {
        'fill': rgba('#c084fc'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#a855f7'),
        'outline_hover': rgba('#3b0764')
    },
    'fuchsia': {
        'fill': rgba('#e879f9'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#d946ef'),
        'outline_hover': rgba('#4a044e')
    },
    'pink': {
        'fill': rgba('#f472b6'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#ec4899'),
        'outline_hover': rgba('#500724')
    },
    'rose': {
        'fill': rgba('#fb7185'),
        'font': rgba([15, 23, 42, 255]),
        'fill_hover': rgba('#f43f5e'),
        'outline_hover': rgba('#4c0519')
    }
}



def get_color_for_variant(color_name, variant='solid', state='normal', hovered=False):
    """
    Helper pour obtenir les couleurs appropriées selon le variant et l'état.
    
    Cette fonction centralise la logique de gestion des couleurs pour tous les variants,
    rendant le code plus maintenable et cohérent entre les widgets.
    
    Args:
        color_name (str): Nom de la couleur ('blue', 'green', etc.)
        variant (str): Type de variant ('solid', 'outline', 'soft', 'ghost', 'link')
        state (str): État du widget ('normal', 'disabled', 'loading')
        hovered (bool): Si le widget est survolé
    
    Returns:
        dict: Dictionnaire avec les clés 'bg', 'text', 'border'
              - bg: Couleur de fond [r, g, b, a]
              - text: Couleur du texte [r, g, b, a]
              - border: Couleur de bordure [r, g, b, a]
    
    Example:
        >>> colors_dict = get_color_for_variant('blue', 'solid', hovered=True)
        >>> bg_color = colors_dict['bg']
        >>> text_color = colors_dict['text']
    """
    # État disabled : couleurs standardisées
    if state == 'disabled':
        return {
            'bg': [0.9, 0.9, 0.9, 0.3],
            'text': [0.6, 0.6, 0.6, 1],
            'border': [0.8, 0.8, 0.8, 0.5]
        }
    
    # Récupérer les données de couleur avec fallback vers blue
    color_data = colors.get(color_name, colors['blue'])
    
    # Variant SOLID : fond coloré, texte contrasté
    if variant == 'solid':
        return {
            'bg': color_data['fill_hover'] if hovered else color_data['fill'],
            'text': color_data['font'],
            'border': [0, 0, 0, 0]  # Pas de bordure
        }
    
    # Variant OUTLINE : bordure colorée, fond transparent/hover
    elif variant == 'outline':
        return {
            'bg': color_data['outline_hover'] if hovered else [0, 0, 0, 0],
            'text': color_data['fill'],
            'border': color_data['fill']
        }
    
    # Variant SOFT : fond coloré semi-transparent
    elif variant == 'soft':
        base = color_data['fill']
        alpha = 0.25 if hovered else 0.15
        return {
            'bg': [base[0], base[1], base[2], alpha],
            'text': color_data['fill'],
            'border': [0, 0, 0, 0]
        }
    
    # Variant GHOST : transparent, fond au survol
    elif variant == 'ghost':
        return {
            'bg': color_data['outline_hover'] if hovered else [0, 0, 0, 0],
            'text': color_data['fill'],
            'border': [0, 0, 0, 0]
        }
    
    # Variant LINK : style lien hypertexte
    elif variant == 'link':
        return {
            'bg': [0, 0, 0, 0],
            'text': color_data['fill_hover'] if hovered else color_data['fill'],
            'border': [0, 0, 0, 0]
        }
    
    # Fallback : comportement solid par défaut
    else:
        return {
            'bg': color_data['fill'],
            'text': color_data['font'],
            'border': [0, 0, 0, 0]
        }


def get_color(color_name):
    """
    Helper pour obtenir les données de couleur brutes (rétrocompatibilité).
    
    Args:
        color_name (str): Nom de la couleur
    
    Returns:
        dict: Données de couleur avec clés 'fill', 'font', 'fill_hover', 'outline_hover'
    
    Example:
        >>> color_data = get_color('blue')
        >>> fill_color = color_data['fill']
    """
    return colors.get(color_name, colors['blue'])


# Export des fonctions et données
__all__ = ['colors', 'disabled_colors', 'get_color_for_variant', 'get_color']
