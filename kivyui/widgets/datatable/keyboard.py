"""
Support du clavier pour UDataTable
Navigation et accessibilité
"""


class KeyboardSupport:
    """Mixin pour ajouter le support du clavier à UDataTable"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._keyboard = None
        self._keyboard_enabled = False
    
    def enable_keyboard(self):
        """Active le support du clavier"""
        if self._keyboard_enabled:
            return
        
        from kivy.core.window import Window
        self._keyboard = Window.request_keyboard(
            self._keyboard_closed, self, 'text'
        )
        if self._keyboard:
            self._keyboard.bind(on_key_down=self._on_keyboard_down)
            self._keyboard_enabled = True
    
    def disable_keyboard(self):
        """Désactive le support du clavier"""
        if self._keyboard:
            self._keyboard.unbind(on_key_down=self._on_keyboard_down)
            self._keyboard.release()
            self._keyboard = None
            self._keyboard_enabled = False
    
    def _keyboard_closed(self):
        """Appelé quand le clavier est fermé"""
        self.disable_keyboard()
    
    def _on_keyboard_down(self, keyboard, keycode, text, modifiers):
        """Gère les touches du clavier
        
        Touches supportées:
        - Flèche haut/bas: Navigation entre les lignes
        - Enter/Space: Sélectionner la ligne
        - Ctrl+A: Sélectionner tout (si multi_select)
        - Escape: Désélectionner tout
        - Page Up/Down: Changer de page (si paginated)
        """
        key = keycode[1]
        
        # Navigation verticale
        if key == 'down':
            self._select_next_row()
            return True
        elif key == 'up':
            self._select_previous_row()
            return True
        
        # Sélection
        elif key in ('enter', 'spacebar'):
            if self.multi_select and self.selected_row >= 0:
                self._toggle_row_selection(self.selected_row)
            return True
        
        # Sélection multiple
        elif key == 'a' and 'ctrl' in modifiers:
            if self.multi_select:
                self.select_all()
            return True
        
        # Désélection
        elif key == 'escape':
            if self.multi_select:
                self.deselect_all()
            else:
                self.clear_selection()
            return True
        
        # Pagination
        elif key == 'pagedown':
            if self.paginated:
                self._change_page(self.current_page + 1)
            return True
        elif key == 'pageup':
            if self.paginated:
                self._change_page(self.current_page - 1)
            return True
        
        # Home/End
        elif key == 'home':
            if self._filtered_data:
                self._select_row(0)
            return True
        elif key == 'end':
            if self._filtered_data:
                self._select_row(len(self._filtered_data) - 1)
            return True
        
        return False
    
    def _select_next_row(self):
        """Sélectionne la ligne suivante"""
        if not self._filtered_data:
            return
        
        if self.selected_row < 0:
            # Aucune sélection, sélectionner la première ligne
            self._select_row(0)
        elif self.selected_row < len(self._filtered_data) - 1:
            # Sélectionner la ligne suivante
            next_row = self.selected_row + 1
            self._select_row(next_row)
            
            # Changer de page si nécessaire
            if self.paginated:
                next_page = (next_row // self.rows_per_page) + 1
                if next_page != self.current_page:
                    self._change_page(next_page)
    
    def _select_previous_row(self):
        """Sélectionne la ligne précédente"""
        if not self._filtered_data:
            return
        
        if self.selected_row < 0:
            # Aucune sélection, sélectionner la dernière ligne
            self._select_row(len(self._filtered_data) - 1)
        elif self.selected_row > 0:
            # Sélectionner la ligne précédente
            prev_row = self.selected_row - 1
            self._select_row(prev_row)
            
            # Changer de page si nécessaire
            if self.paginated:
                prev_page = (prev_row // self.rows_per_page) + 1
                if prev_page != self.current_page:
                    self._change_page(prev_page)
