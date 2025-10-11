from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.behaviors import ButtonBehavior
from kivy.properties import (
    StringProperty, BooleanProperty, AliasProperty, 
    NumericProperty, ListProperty, ObjectProperty, OptionProperty
)
from kivy.graphics import Color, RoundedRectangle, Line, Rectangle
from kivy.animation import Animation
from kivy.clock import Clock
from kivyui.data.colors import colors
from kivyui.behaviors import HoverBehavior

KV = """
<UTabs>:
    orientation: 'vertical'
    spacing: 0

<UTabsHeader>:
    orientation: 'horizontal'
    spacing: 0
    size_hint_y: None
    height: root.tab_height
    canvas.before:
        Color:
            rgba: root.header_bg_color
        Rectangle:
            size: self.size
            pos: self.pos
        Color:
            rgba: root.border_color
        Line:
            points: self.x, self.y, self.x + self.width, self.y
            width: 1

<UTabsScrollableHeader>:
    size_hint_y: None
    height: root.tab_height
    do_scroll_y: False
    bar_width: 0
    
    BoxLayout:
        id: tabs_container
        orientation: 'horizontal'
        spacing: 0
        size_hint_x: None
        width: self.minimum_width

<UTab>:
    size_hint_x: None
    width: self.minimum_width
    padding: [16, 10, 16, 10]
    spacing: 8
    canvas.before:
        # Background
        Color:
            rgba: root.tab_bg_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: root.tab_radius
        # Border (for pill/card variants)
        Color:
            rgba: root.tab_border_color
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, *root.tab_radius)
            width: 1
        # Bottom indicator (for line variant)
        Color:
            rgba: root.indicator_color
        Rectangle:
            size: root.indicator_width, root.indicator_height
            pos: root.indicator_x, self.y
    
    # Icon (Lucide or emoji/unicode)
    Label:
        text: root._icon_char
        font_name: root._icon_font_name
        color: root.icon_color
        font_size: '18sp'
        size_hint_x: None
        width: self.texture_size[0] if root.icon else 0
        opacity: 1 if root.icon else 0
    
    # Text
    Label:
        text: root.text
        color: root.text_color
        font_size: root.font_size
        size_hint_x: None
        width: self.texture_size[0]
        halign: 'center'
        valign: 'middle'
    
    # Badge
    BoxLayout:
        size_hint_x: None
        width: self.minimum_width if root.badge_text else 0
        opacity: 1 if root.badge_text else 0
        padding: [4, 0, 0, 0]
        
        Widget:
            size_hint_x: None
            width: max(16, badge_label.texture_size[0] + 8)
            canvas:
                Color:
                    rgba: root.badge_bg_color
                RoundedRectangle:
                    size: self.size
                    pos: self.pos
                    radius: [8]
            
            Label:
                id: badge_label
                text: root.badge_text
                color: root.badge_text_color
                font_size: '10sp'
                size_hint: None, None
                size: self.texture_size
                pos: self.parent.center_x - self.width/2, self.parent.center_y - self.height/2
    
    # Close button
    Widget:
        size_hint_x: None
        width: 20 if root.closable else 0
        opacity: 1 if root.closable and root.hovered else 0
        canvas:
            Color:
                rgba: root.close_btn_color
            Line:
                points: self.center_x - 5, self.center_y - 5, self.center_x + 5, self.center_y + 5
                width: 1.5
            Line:
                points: self.center_x - 5, self.center_y + 5, self.center_x + 5, self.center_y - 5
                width: 1.5

<UTabContent>:
    orientation: 'vertical'
    padding: root.content_padding
    size_hint_y: 1  # Take remaining space
    canvas.before:
        Color:
            rgba: root.content_bg_color
        Rectangle:
            size: self.size
            pos: self.pos
        Color:
            rgba: root.content_border_color
        Line:
            rectangle: (self.x, self.y, self.width, self.height)
            width: 1 if root.show_border else 0

<UTabPanel>:
    orientation: 'vertical'
    size_hint_y: 1  # Fill parent
"""


class UTabPanel(BoxLayout):
    """Panneau de contenu d'un tab"""
    pass


class UTabContent(BoxLayout):
    """Conteneur pour le contenu des tabs"""
    content_padding = ListProperty([16, 16, 16, 16])
    content_bg_color = ListProperty([0.05, 0.05, 0.05, 1])
    content_border_color = ListProperty([0.3, 0.3, 0.3, 1])
    show_border = BooleanProperty(True)


class UTabsScrollableHeader(ScrollView):
    """Header scrollable pour les tabs"""
    tab_height = NumericProperty(44)


class UTab(HoverBehavior, ButtonBehavior, BoxLayout):
    """Un tab individuel dans la barre de tabs"""
    text = StringProperty('')
    icon = StringProperty('')  # Lucide icon name, emoji, or unicode character
    badge_text = StringProperty('')
    badge_color = StringProperty('red')
    active = BooleanProperty(False)
    disabled = BooleanProperty(False)
    closable = BooleanProperty(False)
    tab_id = StringProperty('')
    tabs_widget = ObjectProperty(None)
    
    def _get_icon_char(self):
        """Get the icon character (Lucide or emoji)"""
        if not self.icon:
            return ''
        
        # Check if it's a Lucide icon name (lowercase with hyphens)
        if self.icon and '-' in self.icon and self.icon.islower():
            try:
                from kivyui.icons import icon
                return icon(self.icon)
            except:
                return self.icon  # Fallback to original
        
        # Otherwise, it's an emoji or unicode character
        return self.icon
    
    _icon_char = AliasProperty(_get_icon_char, None, bind=['icon'])
    
    def _get_icon_font(self):
        """Get the font name for the icon"""
        if not self.icon:
            return 'Roboto'
        
        # If it's a Lucide icon name, use LucideIcons font
        if self.icon and '-' in self.icon and self.icon.islower():
            return 'LucideIcons'
        
        # Otherwise, use default font for emoji
        return 'Roboto'
    
    _icon_font_name = AliasProperty(_get_icon_font, None, bind=['icon'])
    
    # Propriétés de style
    font_size = NumericProperty(14)
    tab_radius = ListProperty([0, 0, 0, 0])
    
    # Propriétés de couleur
    tab_bg_color = ListProperty([0, 0, 0, 0])
    tab_border_color = ListProperty([0, 0, 0, 0])
    text_color = ListProperty([0.7, 0.7, 0.7, 1])
    icon_color = ListProperty([0.7, 0.7, 0.7, 1])
    badge_bg_color = ListProperty([1, 0, 0, 1])
    badge_text_color = ListProperty([1, 1, 1, 1])
    close_btn_color = ListProperty([0.6, 0.6, 0.6, 1])
    
    # Indicator (for line variant)
    indicator_color = ListProperty([0, 0, 0, 0])
    indicator_width = NumericProperty(0)
    indicator_height = NumericProperty(2)
    indicator_x = NumericProperty(0)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(active=self._update_colors)
        self.bind(hovered=self._update_colors, disabled=self._update_colors)
        self.bind(pos=self._update_indicator_pos, size=self._update_indicator_pos)
        self.bind(indicator_width=self._update_indicator_pos)
        self._update_colors()
    
    def _update_indicator_pos(self, *args):
        """Update indicator position to center it"""
        self.indicator_x = self.x + (self.width - self.indicator_width) / 2
    
    def _update_colors(self, *args):
        """Met à jour les couleurs selon l'état et le variant"""
        if self.tabs_widget:
            color_data = colors.get(self.tabs_widget.color, colors['blue'])
            variant = self.tabs_widget.variant
        else:
            color_data = colors.get('blue', colors['blue'])
            variant = 'line'
        
        active_color = color_data.get('fill', [0.3, 0.6, 1, 1])
        hover_color = color_data.get('fill_hover', [0.2, 0.5, 0.9, 1])
        
        # Badge color
        badge_color_data = colors.get(self.badge_color, colors['red'])
        self.badge_bg_color = badge_color_data.get('fill', [1, 0, 0, 1])
        
        if self.disabled:
            # État désactivé
            self._apply_disabled_style(variant)
        elif self.active:
            # Tab actif
            self._apply_active_style(variant, active_color)
        elif self.hovered:
            # État hover
            self._apply_hover_style(variant, hover_color)
        else:
            # État normal
            self._apply_normal_style(variant)
    
    def _apply_disabled_style(self, variant):
        """Apply disabled state styling"""
        self.tab_bg_color = [0, 0, 0, 0]
        self.tab_border_color = [0, 0, 0, 0]
        self.text_color = [0.4, 0.4, 0.4, 1]
        self.icon_color = [0.4, 0.4, 0.4, 1]
        self.indicator_color = [0, 0, 0, 0]
        self.indicator_width = 0
    
    def _apply_active_style(self, variant, active_color):
        """Apply active state styling based on variant"""
        if variant == 'pill':
            self.tab_bg_color = active_color[:3] + [0.15]
            self.tab_border_color = [0, 0, 0, 0]
            self.tab_radius = [20, 20, 20, 20]
            self.text_color = active_color
            self.icon_color = active_color
            self.indicator_color = [0, 0, 0, 0]
            self.indicator_width = 0
        elif variant == 'card':
            self.tab_bg_color = [0.1, 0.1, 0.1, 1]
            self.tab_border_color = active_color
            self.tab_radius = [8, 8, 0, 0]
            self.text_color = [1, 1, 1, 1]
            self.icon_color = active_color
            self.indicator_color = [0, 0, 0, 0]
            self.indicator_width = 0
        else:  # line (default)
            self.tab_bg_color = [0, 0, 0, 0]
            self.tab_border_color = [0, 0, 0, 0]
            self.tab_radius = [0, 0, 0, 0]
            self.text_color = [1, 1, 1, 1]
            self.icon_color = active_color
            self.indicator_color = active_color
            self._animate_indicator(self.width * 0.8)
    
    def _apply_hover_style(self, variant, hover_color):
        """Apply hover state styling based on variant"""
        if variant == 'pill':
            self.tab_bg_color = [0.1, 0.1, 0.1, 1]
            self.tab_border_color = [0, 0, 0, 0]
            self.tab_radius = [20, 20, 20, 20]
            self.text_color = [0.9, 0.9, 0.9, 1]
            self.icon_color = [0.9, 0.9, 0.9, 1]
            self.indicator_color = [0, 0, 0, 0]
            self.indicator_width = 0
        elif variant == 'card':
            self.tab_bg_color = [0.08, 0.08, 0.08, 1]
            self.tab_border_color = [0.3, 0.3, 0.3, 1]
            self.tab_radius = [8, 8, 0, 0]
            self.text_color = [0.9, 0.9, 0.9, 1]
            self.icon_color = [0.9, 0.9, 0.9, 1]
            self.indicator_color = [0, 0, 0, 0]
            self.indicator_width = 0
        else:  # line
            self.tab_bg_color = [0, 0, 0, 0]
            self.tab_border_color = [0, 0, 0, 0]
            self.tab_radius = [0, 0, 0, 0]
            self.text_color = [0.9, 0.9, 0.9, 1]
            self.icon_color = [0.9, 0.9, 0.9, 1]
            self.indicator_color = hover_color[:3] + [0.5]
            self.indicator_width = self.width * 0.5
    
    def _apply_normal_style(self, variant):
        """Apply normal state styling"""
        if variant == 'pill':
            self.tab_bg_color = [0, 0, 0, 0]
            self.tab_border_color = [0, 0, 0, 0]
            self.tab_radius = [20, 20, 20, 20]
        elif variant == 'card':
            self.tab_bg_color = [0.05, 0.05, 0.05, 1]
            self.tab_border_color = [0.2, 0.2, 0.2, 1]
            self.tab_radius = [8, 8, 0, 0]
        else:  # line
            self.tab_bg_color = [0, 0, 0, 0]
            self.tab_border_color = [0, 0, 0, 0]
            self.tab_radius = [0, 0, 0, 0]
        
        self.text_color = [0.7, 0.7, 0.7, 1]
        self.icon_color = [0.7, 0.7, 0.7, 1]
        self.indicator_color = [0, 0, 0, 0]
        self.indicator_width = 0
    
    def _animate_indicator(self, target_width):
        """Animate the indicator width"""
        anim = Animation(indicator_width=target_width, duration=0.2, t='out_cubic')
        anim.start(self)
    
    def on_release(self):
        """Active ce tab"""
        if not self.disabled and self.tabs_widget:
            # Check if clicking on close button area
            if self.closable and self.hovered:
                # Simple check: if click is in the last 20px, it's the close button
                # This is a simplification - in production you'd want proper hit testing
                pass
            self.tabs_widget.set_active_tab(self.tab_id)
    
    def on_enter(self, *args):
        """Effet hover"""
        from kivy.core.window import Window
        if not self.disabled:
            Window.set_system_cursor('hand')
    
    def on_leave(self, *args):
        """Fin effet hover"""
        from kivy.core.window import Window
        Window.set_system_cursor('arrow')


class UTabsHeader(BoxLayout):
    """Barre de navigation des tabs"""
    tab_height = NumericProperty(44)
    header_bg_color = ListProperty([0.02, 0.02, 0.02, 1])
    border_color = ListProperty([0.3, 0.3, 0.3, 1])


class UTabs(BoxLayout):
    """
    Widget principal des tabs - Inspiré de NuxtUI
    
    Features:
    - 3 variants: line, pill, card
    - Animations fluides
    - Tabs scrollables
    - Badges personnalisables
    - Tabs fermables (optionnel)
    - Événements on_tab_change
    - Support des icônes (emoji/unicode)
    """
    color = StringProperty('blue')
    active_tab = StringProperty('')
    variant = OptionProperty('line', options=['line', 'pill', 'card'])
    scrollable = BooleanProperty(False)
    show_content_border = BooleanProperty(True)
    animation_duration = NumericProperty(0.3)
    
    # Events
    __events__ = ('on_tab_change', 'on_tab_close', 'on_tab_add')
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Créer les composants
        if self.scrollable:
            self.header = UTabsScrollableHeader()
            self.tabs_container = self.header.ids.tabs_container
        else:
            self.header = UTabsHeader()
            self.tabs_container = self.header
        
        self.content = UTabContent()
        self.content.show_border = self.show_content_border
        
        self.add_widget(self.header)
        self.add_widget(self.content)
        
        # Stockage des tabs et panels
        self.tabs = {}
        self.panels = {}
        self._previous_tab = ''
        
        self.bind(color=self._update_tab_colors)
        self.bind(variant=self._update_tab_colors)
        self.bind(show_content_border=self._update_content_border)
    
    def _update_content_border(self, *args):
        """Update content border visibility"""
        self.content.show_border = self.show_content_border
    
    def add_tab(self, tab_id, text, content_widget=None, icon='', badge_text='', 
                badge_color='red', disabled=False, closable=False):
        """
        Ajoute un nouveau tab
        
        Args:
            tab_id: Identifiant unique du tab
            text: Texte affiché
            content_widget: Widget de contenu (optionnel)
            icon: Emoji ou caractère unicode (ex: '🏠', '⚙️', '📊')
            badge_text: Texte du badge (ex: '5', 'New')
            badge_color: Couleur du badge (ex: 'red', 'blue', 'green')
            disabled: Tab désactivé
            closable: Afficher un bouton de fermeture
        
        Returns:
            tuple: (tab, panel)
        """
        # Créer le tab
        tab = UTab(
            text=text,
            icon=icon,
            badge_text=badge_text,
            badge_color=badge_color,
            tab_id=tab_id,
            tabs_widget=self,
            disabled=disabled,
            closable=closable
        )
        
        # Créer le panel de contenu
        panel = UTabPanel()
        if content_widget:
            panel.add_widget(content_widget)
        
        # Stocker et ajouter
        self.tabs[tab_id] = tab
        self.panels[tab_id] = panel
        
        self.tabs_container.add_widget(tab)
        
        # Si c'est le premier tab, l'activer
        if not self.active_tab:
            self.set_active_tab(tab_id)
        
        # Dispatch event
        self.dispatch('on_tab_add', tab_id)
        
        return tab, panel
    
    def remove_tab(self, tab_id, dispatch_event=True):
        """
        Supprime un tab
        
        Args:
            tab_id: Identifiant du tab à supprimer
            dispatch_event: Déclencher l'événement on_tab_close
        """
        if tab_id in self.tabs:
            # Retirer de l'interface
            self.tabs_container.remove_widget(self.tabs[tab_id])
            if self.panels[tab_id].parent:
                self.content.remove_widget(self.panels[tab_id])
            
            # Supprimer des dictionnaires
            del self.tabs[tab_id]
            del self.panels[tab_id]
            
            # Dispatch event
            if dispatch_event:
                self.dispatch('on_tab_close', tab_id)
            
            # Si c'était le tab actif, activer le premier disponible
            if self.active_tab == tab_id:
                if self.tabs:
                    first_tab_id = list(self.tabs.keys())[0]
                    self.set_active_tab(first_tab_id)
                else:
                    self.active_tab = ''
    
    def set_active_tab(self, tab_id, animate=True):
        """
        Active un tab spécifique avec animation optionnelle
        
        Args:
            tab_id: Identifiant du tab à activer
            animate: Animer la transition
        """
        if tab_id not in self.tabs or tab_id == self.active_tab:
            return
        
        old_tab = self.active_tab
        
        # Désactiver tous les tabs
        for tid, tab in self.tabs.items():
            tab.active = (tid == tab_id)
        
        # Changer le contenu avec animation
        if animate and self.animation_duration > 0:
            self._animate_content_change(tab_id)
        else:
            self.content.clear_widgets()
            if tab_id in self.panels:
                self.content.add_widget(self.panels[tab_id])
        
        self._previous_tab = old_tab
        self.active_tab = tab_id
        
        # Dispatch event
        self.dispatch('on_tab_change', old_tab, tab_id)
    
    def _animate_content_change(self, new_tab_id):
        """Animate content transition"""
        # Fade out current content
        if self.content.children:
            old_panel = self.content.children[0]
            anim_out = Animation(
                opacity=0, 
                duration=self.animation_duration * 0.4, 
                t='in_cubic'
            )
            anim_out.bind(on_complete=lambda *args: self._show_new_content(new_tab_id))
            anim_out.start(old_panel)
        else:
            self._show_new_content(new_tab_id)
    
    def _show_new_content(self, tab_id):
        """Show new content with fade in"""
        self.content.clear_widgets()
        if tab_id in self.panels:
            new_panel = self.panels[tab_id]
            new_panel.opacity = 0
            self.content.add_widget(new_panel)
            
            # Fade in
            anim_in = Animation(
                opacity=1, 
                duration=self.animation_duration * 0.6, 
                t='out_cubic'
            )
            anim_in.start(new_panel)
    
    def get_active_tab(self):
        """Retourne l'ID du tab actif"""
        return self.active_tab
    
    def get_tab_content(self, tab_id):
        """Retourne le panel de contenu d'un tab"""
        return self.panels.get(tab_id)
    
    def set_tab_badge(self, tab_id, badge_text):
        """Définit le badge d'un tab"""
        if tab_id in self.tabs:
            self.tabs[tab_id].badge_text = badge_text
    
    def set_tab_disabled(self, tab_id, disabled):
        """Active/désactive un tab"""
        if tab_id in self.tabs:
            self.tabs[tab_id].disabled = disabled
    
    def _update_tab_colors(self, *args):
        """Met à jour les couleurs de tous les tabs"""
        for tab in self.tabs.values():
            tab._update_colors()
    
    # Event handlers (can be overridden)
    def on_tab_change(self, old_tab, new_tab):
        """Called when active tab changes"""
        pass
    
    def on_tab_close(self, tab_id):
        """Called when a tab is closed"""
        pass
    
    def on_tab_add(self, tab_id):
        """Called when a tab is added"""
        pass


def create_simple_tabs(tabs_data, **kwargs):
    """Fonction utilitaire pour créer des tabs simples"""
    tabs_widget = UTabs(**kwargs)
    
    for tab_data in tabs_data:
        if isinstance(tab_data, dict):
            tab_id = tab_data.get('id', tab_data.get('text', '').lower().replace(' ', '_'))
            text = tab_data.get('text', '')
            content = tab_data.get('content')
            icon = tab_data.get('icon', '')
            badge = tab_data.get('badge', '')
            disabled = tab_data.get('disabled', False)
        else:
            # Format simple: juste le texte
            tab_id = str(tab_data).lower().replace(' ', '_')
            text = str(tab_data)
            content = None
            icon = ''
            badge = ''
            disabled = False
        
        # Créer le contenu si c'est du texte
        if isinstance(content, str):
            content_widget = Label(
                text=content,
                color=(1, 1, 1, 1),
                text_size=(None, None),
                halign='left',
                valign='top'
            )
        else:
            content_widget = content
        
        tabs_widget.add_tab(tab_id, text, content_widget, icon, badge, disabled)
    
    return tabs_widget


Builder.load_string(KV)