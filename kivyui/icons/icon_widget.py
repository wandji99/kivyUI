"""
Widget Icon pour afficher des icônes Lucide
"""
from kivy.uix.label import Label
from kivy.properties import StringProperty, NumericProperty, ListProperty
from kivyui.icons.icon_font import IconFont


class Icon(Label):
    """
    Widget pour afficher une icône Lucide
    
    Usage:
        icon = Icon('home', size=24, color=(1, 1, 1, 1))
        
    Properties:
        icon_name: Nom de l'icône (ex: 'home', 'user', 'settings')
        icon_size: Taille de l'icône en pixels (défaut: 24)
        icon_color: Couleur RGBA (défaut: blanc)
    """
    
    icon_name = StringProperty('')
    icon_size = NumericProperty(24)
    icon_color = ListProperty([1, 1, 1, 1])
    
    def __init__(self, icon_name='', **kwargs):
        # Extraire les propriétés spécifiques avant super().__init__
        if 'size' in kwargs and isinstance(kwargs['size'], (int, float)):
            self.icon_size = kwargs.pop('size')
        
        if 'color' in kwargs and isinstance(kwargs['color'], (list, tuple)):
            self.icon_color = list(kwargs.pop('color'))
        
        super().__init__(**kwargs)
        
        # Configuration du Label
        self.font_name = IconFont.FONT_NAME
        self.font_size = self.icon_size
        self.color = self.icon_color
        self.size_hint = (None, None)
        self.size = (self.icon_size, self.icon_size)
        self.text_size = (self.icon_size, self.icon_size)  # Nécessaire pour halign/valign
        self.halign = 'center'
        self.valign = 'middle'
        
        # Définir l'icône
        if icon_name:
            self.icon_name = icon_name
        
        # Bindings
        self.bind(icon_name=self._update_icon)
        self.bind(icon_size=self._update_size)
        self.bind(icon_color=self._update_color)
        
        # Initialiser
        self._update_icon()
    
    def _update_icon(self, *args):
        """Met à jour le texte de l'icône"""
        if self.icon_name:
            self.text = IconFont.get(self.icon_name)
        else:
            self.text = ''
    
    def _update_size(self, *args):
        """Met à jour la taille"""
        self.font_size = self.icon_size
        self.size = (self.icon_size, self.icon_size)
        self.text_size = (self.icon_size, self.icon_size)  # Mettre à jour text_size aussi
    
    def _update_color(self, *args):
        """Met à jour la couleur"""
        self.color = self.icon_color
