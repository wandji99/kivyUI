"""
RecycleView adapter pour UDataTable V5
Virtualisation pour performances optimales avec grandes données
"""

from kivy.uix.recycleview import RecycleView
from kivy.uix.recycleview.views import RecycleDataViewBehavior
from kivy.uix.recycleboxlayout import RecycleBoxLayout
from kivy.uix.recycleview.layout import LayoutSelectionBehavior
from kivy.properties import BooleanProperty, NumericProperty, DictProperty, ObjectProperty
from kivy.metrics import dp
from kivy.factory import Factory

from .components import DataTableRow


class SelectableRecycleBoxLayout(LayoutSelectionBehavior, RecycleBoxLayout):
    """Layout pour RecycleView avec support de la sélection"""
    pass


class RecyclableDataTableRow(RecycleDataViewBehavior, DataTableRow):
    """Ligne de tableau recyclable pour RecycleView
    
    Cette classe permet de réutiliser les widgets de ligne au lieu de les
    recréer à chaque fois, améliorant drastiquement les performances.
    """
    
    index = NumericProperty(0)
    table = ObjectProperty(None)
    
    def refresh_view_attrs(self, rv, index, data):
        """Appelé quand la vue doit être mise à jour avec de nouvelles données
        
        Args:
            rv: RecycleView parent
            index: Index de la ligne dans les données
            data: Dictionnaire de données pour cette ligne
        """
        self.index = index
        self.row_index = data.get('row_index', index)
        self.row_data = data.get('row_data', {})
        self.is_striped = data.get('is_striped', False)
        self.selected = data.get('selected', False)
        self.table = data.get('table')
        
        # Mettre à jour les cellules
        self.clear_widgets()
        
        # Ajouter les widgets selon les données
        if data.get('has_checkbox', False) and self.table:
            from .components import SelectCheckbox
            checkbox = SelectCheckbox(checked=self.selected)
            checkbox.bind(on_release=lambda x: self.table._toggle_row_selection(self.row_index))
            self.add_widget(checkbox)
        
        # Ajouter les cellules de données
        for cell_data in data.get('cells', []):
            from .components import DataTableCell
            cell = DataTableCell(
                text=cell_data['text'],
                align=cell_data.get('align', 'left'),
                column_width=dp(cell_data.get('width', 120))
            )
            self.add_widget(cell)
        
        # Ajouter les boutons d'action
        if data.get('has_actions', False):
            from kivy.uix.boxlayout import BoxLayout
            from kivyui.icons.icon_font import IconFont
            from .components import DataTableActionButton
            
            actions_container = BoxLayout(
                size_hint_x=None,
                width=dp(len(data.get('actions', [])) * 36 + 8),
                spacing=dp(4),
                padding=[dp(4), 0],
                orientation='horizontal'
            )
            
            for action in data.get('actions', []):
                action_btn = DataTableActionButton(
                    action_name=action.get('name', ''),
                    size_hint=(None, None),
                    size=(dp(32), dp(32)),
                    text=IconFont.get(action.get('icon', 'circle')),
                    font_name=IconFont.FONT_NAME,
                    font_size=dp(18),
                    halign='center',
                    valign='middle'
                )
                
                action_btn.bind(
                    on_release=lambda x, a=action, r=self.row_data, idx=self.row_index: 
                        self.table._on_row_action(a, r, idx)
                )
                actions_container.add_widget(action_btn)
            
            self.add_widget(actions_container)
        
        return super().refresh_view_attrs(rv, index, data)
    
    def apply_selection(self, rv, index, is_selected):
        """Applique la sélection visuelle
        
        Args:
            rv: RecycleView parent
            index: Index de la ligne
            is_selected: État de sélection
        """
        self.selected = is_selected


class DataTableRecycleView(RecycleView):
    """RecycleView optimisé pour UDataTable
    
    Utilise la virtualisation pour afficher efficacement des milliers de lignes.
    Seules les lignes visibles sont créées, les autres sont recyclées.
    """
    
    table = ObjectProperty(None)
    
    def __init__(self, **kwargs):
        # Enregistrer la classe dans Factory si pas déjà fait
        if 'RecyclableDataTableRow' not in Factory.classes:
            Factory.register('RecyclableDataTableRow', cls=RecyclableDataTableRow)
        
        super().__init__(**kwargs)
        
        # Configuration du RecycleView
        self.viewclass = 'RecyclableDataTableRow'
        self.size_hint_y = None
        self.do_scroll_x = False
        self.do_scroll_y = True
        self.bar_width = dp(8)
        self.scroll_type = ['bars']
        
        # Layout pour les lignes
        layout = RecycleBoxLayout(
            default_size=(None, dp(48)),
            default_size_hint=(1, None),
            size_hint_y=None,
            orientation='vertical',
            spacing=0
        )
        layout.bind(minimum_height=layout.setter('height'))
        
        self.add_widget(layout)
    
    def update_data(self, data_list):
        """Met à jour les données du RecycleView
        
        Args:
            data_list: Liste de dictionnaires de données pour chaque ligne
        """
        self.data = data_list
        self.refresh_from_data()


class VirtualizationMixin:
    """Mixin pour ajouter la virtualisation à UDataTable
    
    Remplace le GridLayout classique par un RecycleView pour de meilleures
    performances avec de grandes quantités de données.
    """
    
    use_virtualization = BooleanProperty(True)
    virtualization_threshold = NumericProperty(100)  # Activer si > 100 lignes
    
    def _should_use_virtualization(self):
        """Détermine si la virtualisation doit être utilisée
        
        Returns:
            bool: True si virtualisation recommandée
        """
        if not self.use_virtualization:
            return False
        
        # Utiliser la virtualisation si beaucoup de données
        return len(self._filtered_data) > self.virtualization_threshold
    
    def _build_content_virtualized(self):
        """Construit le contenu avec RecycleView (virtualisé)
        
        Cette méthode remplace _build_content() quand la virtualisation est active.
        Elle prépare les données pour le RecycleView au lieu de créer tous les widgets.
        """
        # Utiliser content_grid au lieu de scroll_view
        content_grid = self.ids.content_grid
        content_grid.clear_widgets()
        
        if not self._filtered_data or not self.columns:
            self._show_empty_state()
            return
        
        # Préparer les données pour le RecycleView
        display_data = self._get_page_data()
        
        # Calculer la hauteur nécessaire
        row_height = dp(48)
        total_height = len(display_data) * row_height
        
        # Créer le RecycleView avec la bonne hauteur
        rv = DataTableRecycleView(table=self, height=total_height)
        
        # Préparer les données pour le RecycleView
        rv_data = []
        
        for i, row_data in enumerate(display_data):
            real_index = i if not self.paginated else (self.current_page - 1) * self.rows_per_page + i
            
            # Préparer les données de la ligne
            row_dict = {
                'row_index': real_index,
                'row_data': row_data,
                'is_striped': self.striped and i % 2 == 1,
                'selected': real_index in self.selected_rows if self.multi_select else real_index == self.selected_row,
                'has_checkbox': self.multi_select,
                'has_actions': bool(self.row_actions),
                'actions': self.row_actions,
                'cells': [],
                'table': self,
            }
            
            # Préparer les cellules
            for col in self.columns:
                key = col["key"]
                raw_value = row_data.get(key, "")
                
                # Appliquer le formatter
                if key in self.column_formatters:
                    try:
                        formatted_value = self.column_formatters[key](raw_value)
                    except Exception as e:
                        print(f"Warning: Formatter error for column '{key}': {e}")
                        formatted_value = str(raw_value)
                else:
                    formatted_value = str(raw_value)
                
                row_dict['cells'].append({
                    'text': formatted_value,
                    'align': col.get('align', 'left'),
                    'width': col.get('width', 120),
                })
            
            rv_data.append(row_dict)
        
        # Mettre à jour le RecycleView
        rv.update_data(rv_data)
        content_grid.add_widget(rv)
    
    def _build_content_standard(self):
        """Construit le contenu de manière standard (non virtualisé)
        
        Utilisé pour de petites quantités de données ou si virtualisation désactivée.
        """
        content_grid = self.ids.content_grid
        content_grid.clear_widgets()
        
        if not self._filtered_data or not self.columns:
            self._show_empty_state()
            return
        
        display_data = self._get_page_data()
        
        for i, row_data in enumerate(display_data):
            real_index = i if not self.paginated else (self.current_page - 1) * self.rows_per_page + i
            
            from .components import DataTableRow, SelectCheckbox, DataTableCell
            
            row = DataTableRow(
                row_data=row_data,
                table=self,
                row_index=real_index,
                is_striped=(self.striped and i % 2 == 1),
            )
            
            # Checkbox de sélection
            if self.multi_select:
                checkbox = SelectCheckbox(checked=real_index in self.selected_rows)
                checkbox.bind(on_release=lambda x, idx=real_index: self._toggle_row_selection(idx))
                row.add_widget(checkbox)
            
            # Cellules de données
            for col in self.columns:
                key = col["key"]
                raw_value = row_data.get(key, "")
                
                # Appliquer le formatter
                if key in self.column_formatters:
                    try:
                        formatted_value = self.column_formatters[key](raw_value)
                    except Exception as e:
                        print(f"Warning: Formatter error for column '{key}': {e}")
                        formatted_value = str(raw_value)
                else:
                    formatted_value = str(raw_value)
                
                cell = DataTableCell(
                    text=formatted_value,
                    align=col.get("align", "left"),
                    column_width=dp(col.get("width", 120)),
                )
                row.add_widget(cell)
            
            # Boutons d'action
            if self.row_actions:
                from kivy.uix.boxlayout import BoxLayout
                from kivyui.icons.icon_font import IconFont
                from .components import DataTableActionButton
                
                actions_container = BoxLayout(
                    size_hint_x=None,
                    width=dp(len(self.row_actions) * 36 + 8),
                    spacing=dp(4),
                    padding=[dp(4), 0],
                    orientation='horizontal'
                )
                
                for action in self.row_actions:
                    icon_name = action.get('icon', 'circle')
                    
                    action_btn = DataTableActionButton(
                        action_name=action.get('name', ''),
                        size_hint=(None, None),
                        size=(dp(32), dp(32)),
                        text=IconFont.get(icon_name),
                        font_name=IconFont.FONT_NAME,
                        font_size=dp(18),
                        halign='center',
                        valign='middle'
                    )
                    
                    action_btn.bind(
                        on_release=lambda x, a=action, r=row_data, idx=real_index: self._on_row_action(a, r, idx)
                    )
                    actions_container.add_widget(action_btn)
                
                row.add_widget(actions_container)
            
            content_grid.add_widget(row)
    
    def _build_content_adaptive(self):
        """Construit le contenu de manière adaptative
        
        Choisit automatiquement entre virtualisation et mode standard
        selon la quantité de données.
        """
        if self._should_use_virtualization():
            print(f"🚀 Virtualisation activée ({len(self._filtered_data)} lignes)")
            self._build_content_virtualized()
        else:
            print(f"📊 Mode standard ({len(self._filtered_data)} lignes)")
            self._build_content_standard()
