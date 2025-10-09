"""
Configuration de la démo KivyUI
Personnalisez les paramètres de la démo ici
"""

# Configuration de la fenêtre
WINDOW_CONFIG = {
    'title': 'KivyUI - Démo Interactive',
    'width': 1200,
    'height': 800,
    'resizable': True,
    'fullscreen': False
}

# Configuration des couleurs de l'interface
THEME_CONFIG = {
    'background': (0.05, 0.05, 0.05, 1),
    'header_bg': (0.1, 0.1, 0.1, 1),
    'section_bg': (0.15, 0.15, 0.15, 1),
    'text_primary': (1, 1, 1, 1),
    'text_secondary': (0.8, 0.8, 0.8, 1),
    'text_tertiary': (0.6, 0.6, 0.6, 1)
}

# Widgets à afficher dans la démo
ENABLED_SECTIONS = {
    'intro': True,
    'buttons': True,
    'cards': True,
    'inputs': True,
    'toggles': True,
    'checkboxes': True,
    'sliders': True,
    'selects': True,
    'badges': True,
    'alerts': True,
    'modals': True,
    'tabs': True,
    'datatable': True
}

# Configuration des exemples
EXAMPLES_CONFIG = {
    'show_code': False,  # Afficher le code source des exemples
    'enable_interactions': True,  # Activer les interactions
    'log_events': True,  # Logger les événements dans la console
    'show_tooltips': False  # Afficher les tooltips (à implémenter)
}

# Couleurs par défaut pour les exemples
DEFAULT_COLORS = {
    'button': 'blue',
    'card': 'stone',
    'input': 'blue',
    'toggle': 'green',
    'checkbox': 'blue',
    'slider': 'blue',
    'select': 'blue',
    'badge': 'blue',
    'alert': 'blue'
}

# Configuration du DataTable
DATATABLE_CONFIG = {
    'show_sample_data': True,
    'num_rows': 5,
    'enable_sorting': True,
    'enable_selection': True,
    'striped': True
}

# Messages de la démo
MESSAGES = {
    'welcome_title': 'Bienvenue dans KivyUI',
    'welcome_text': 'Une bibliothèque de widgets modernes pour Kivy, inspirée de NuxtUI.\n'
                   'Explorez tous les composants disponibles ci-dessous.',
    'github_url': 'https://github.com/votre-repo/kivyui',
    'documentation_url': 'https://kivyui.readthedocs.io'
}

# Configuration du développement
DEV_CONFIG = {
    'debug_mode': False,
    'show_fps': False,
    'show_widget_bounds': False,
    'reload_on_change': False
}

# Exemples de données pour les widgets
SAMPLE_DATA = {
    'languages': [
        {'text': 'Python', 'value': 'python'},
        {'text': 'JavaScript', 'value': 'js'},
        {'text': 'Rust', 'value': 'rust'},
        {'text': 'Go', 'value': 'go'},
        {'text': 'TypeScript', 'value': 'ts'},
        {'text': 'Java', 'value': 'java'},
        {'text': 'C++', 'value': 'cpp'},
        {'text': 'Ruby', 'value': 'ruby'}
    ],
    'levels': ['Débutant', 'Intermédiaire', 'Avancé', 'Expert'],
    'countries': [
        {'text': 'France', 'value': 'FR'},
        {'text': 'Allemagne', 'value': 'DE'},
        {'text': 'Espagne', 'value': 'ES'},
        {'text': 'Italie', 'value': 'IT'},
        {'text': 'États-Unis', 'value': 'US'},
        {'text': 'Canada', 'value': 'CA'},
        {'text': 'Royaume-Uni', 'value': 'GB'},
        {'text': 'Japon', 'value': 'JP'}
    ],
    'users': [
        {'id': 1, 'name': 'Alice Martin', 'email': 'alice@example.com', 'status': 'Actif'},
        {'id': 2, 'name': 'Bob Dupont', 'email': 'bob@example.com', 'status': 'Inactif'},
        {'id': 3, 'name': 'Claire Bernard', 'email': 'claire@example.com', 'status': 'Actif'},
        {'id': 4, 'name': 'David Moreau', 'email': 'david@example.com', 'status': 'Actif'},
        {'id': 5, 'name': 'Emma Petit', 'email': 'emma@example.com', 'status': 'Inactif'}
    ]
}

# Configuration des animations
ANIMATION_CONFIG = {
    'duration': 0.2,
    'transition': 'out_cubic',
    'enable_animations': True
}

# Export de la configuration
def get_config():
    """Retourne la configuration complète"""
    return {
        'window': WINDOW_CONFIG,
        'theme': THEME_CONFIG,
        'sections': ENABLED_SECTIONS,
        'examples': EXAMPLES_CONFIG,
        'colors': DEFAULT_COLORS,
        'datatable': DATATABLE_CONFIG,
        'messages': MESSAGES,
        'dev': DEV_CONFIG,
        'data': SAMPLE_DATA,
        'animation': ANIMATION_CONFIG
    }

def apply_window_config():
    """Applique la configuration de la fenêtre"""
    from kivy.config import Config
    
    if not WINDOW_CONFIG['resizable']:
        Config.set('graphics', 'resizable', '0')
    
    Config.set('graphics', 'width', str(WINDOW_CONFIG['width']))
    Config.set('graphics', 'height', str(WINDOW_CONFIG['height']))
    
    if WINDOW_CONFIG['fullscreen']:
        Config.set('graphics', 'fullscreen', 'auto')

def apply_dev_config():
    """Applique la configuration de développement"""
    from kivy.config import Config
    
    if DEV_CONFIG['show_fps']:
        Config.set('modules', 'monitor', '')
    
    if DEV_CONFIG['debug_mode']:
        import logging
        logging.basicConfig(level=logging.DEBUG)
