from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.uix.behaviors import ButtonBehavior
from kivy.properties import (
    ListProperty, StringProperty, NumericProperty, 
    BooleanProperty, ObjectProperty, DictProperty
)
from kivy.metrics import dp
from kivy.clock import Clock
from kivyui.behaviors import HoverBehavior


KV = """
#:import rgba kivy.utils.rgba

<UDataTable>:
    orientation: 'vertical'
    spacing: dp(1)
    
    # Header
    BoxLayout:
        id: header_container
        size_hint_y: None
        height: dp(48)
        canvas.before:
            Color:
                rgba: rgba('#1e293b')
            Rectangle:
                size: self.size
                pos: self.pos

    # Content with scroll
    ScrollView:
        id: scroll_view
        do_scroll_x: True
        do_scroll_y: True
        bar_width: dp(8)
        scroll_type: ['bars']
        
        GridLayout:
            id: content_grid
            cols: 1
            size_hint_y: None
            height: self.minimum_height
            spacing: dp(1)

<DataTableHeader>:
    size_hint_y: None
    height: dp(48)
    spacing: dp(1)

<DataTableRow>:
    size_hint_y: None
    height: dp(44)
    spacing: 0
    canvas.before:
        Color:
            rgba: root.row_color
        Rectangle:
            size: self.size
            pos: self.pos

<DataTableCell>:
    text_size: self.size
    halign: root.align
    valign: 'center'
    color: rgba('#f1f5f9')
    font_size: dp(14)
    padding: [dp(12), dp(8)]
    canvas.after:
        Color:
            rgba: rgba('#1e293b')
        Line:
            points: [self.right, self.y, self.right, self.top]
            width: 1

<DataTableHeaderCell>:
    text_size: self.size
    halign: root.align
    valign: 'center'
    color: rgba('#f1f5f9')
    font_size: dp(14)
    padding: [dp(12), dp(8)]
    bold: True
    canvas.before:
        Color:
            rgba: root.cell_color
        Rectangle:
            size: self.size
            pos: self.pos
"""


class DataTableCell(Label):
    """Cellule individuelle du tableau"""
    align = StringProperty('left')
    is_header = BooleanProperty(False)
    column_width = NumericProperty(dp(120))
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint_x = None
        self.width = self.column_width
        self.bind(column_width=self._update_width)
    
    def _update_width(self, *args):
        self.width = self.column_width


class DataTableHeaderCell(HoverBehavior, ButtonBehavior, Label):
    """Cellule d'en-tête cliquable avec hover"""
    align = StringProperty('left')
    column_width = NumericProperty(dp(120))
    cell_color = ListProperty([0.2, 0.32, 0.33, 1])  # #334155
    sort_indicator = StringProperty('')  # '', '↑', '↓'
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint_x = None
        self.width = self.column_width
        self.bind(column_width=self._update_width)
        self.bind(sort_indicator=self._update_text)
    
    def _update_width(self, *args):
        self.width = self.column_width
    
    def _update_text(self, *args):
        # Ajouter l'indicateur de tri au texte
        base_text = self.text.replace(' ↑', '').replace(' ↓', '')
        if self.sort_indicator:
            self.text = f"{base_text} {self.sort_indicator}"
        else:
            self.text = base_text
    
    def on_enter(self, *args):
        """Effet hover"""
        self.cell_color = [0.25, 0.37, 0.38, 1]  # Plus clair
    
    def on_leave(self, *args):
        """Fin effet hover"""
        self.cell_color = [0.2, 0.32, 0.33, 1]  # Normal


class DataTableRow(HoverBehavior, ButtonBehavior, BoxLayout):
    """Ligne du tableau avec hover et sélection"""
    selected = BooleanProperty(False)
    row_data = DictProperty({})
    table = ObjectProperty(None)
    row_index = NumericProperty(-1)
    is_striped = BooleanProperty(False)
    row_color = ListProperty([0.06, 0.09, 0.16, 1])  # #0f172a
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(selected=self._update_color)
        self.bind(hovered=self._update_color)
        self.bind(is_striped=self._update_color)
        self._update_color()
    
    def _update_color(self, *args):
        """Met à jour la couleur selon l'état"""
        if self.selected:
            # Ligne sélectionnée - bleu
            self.row_color = [0.12, 0.25, 0.69, 1]  # #1e40af
        elif self.hovered:
            # Ligne survolée - gris plus clair
            self.row_color = [0.1, 0.13, 0.2, 1]
        elif self.is_striped:
            # Ligne alternée - légèrement plus sombre
            self.row_color = [0.06, 0.09, 0.16, 0.7]
        else:
            # Ligne normale
            self.row_color = [0.06, 0.09, 0.16, 1]  # #0f172a
    
    def on_release(self):
        """Gère le clic sur la ligne"""
        if self.table and self.table.selectable:
            self.table._select_row(self.row_index)


class DataTableHeader(BoxLayout):
    """En-tête du tableau"""
    pass


class UDataTable(BoxLayout):
    """
    Widget DataTable moderne pour Kivy
    
    Propriétés:
    - columns: Liste des colonnes [{'key': 'name', 'title': 'Nom', 'width': 150}]
    - data: Liste des données [{'name': 'John', 'age': 30}]
    - selectable: Permet la sélection de lignes
    - sortable: Permet le tri des colonnes
    - striped: Lignes alternées
    """
    
    columns = ListProperty([])
    data = ListProperty([])
    selectable = BooleanProperty(True)
    sortable = BooleanProperty(True)
    striped = BooleanProperty(True)
    selected_row = NumericProperty(-1)
    
    # Événements
    __events__ = ('on_row_select', 'on_column_sort')
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Clock.schedule_once(self._build_table, 0)
        self.bind(columns=self._rebuild_table)
        self.bind(data=self._rebuild_table)
    
    def _build_table(self, *args):
        """Construit le tableau"""
        self._build_header()
        self._build_content()
    
    def _rebuild_table(self, *args):
        """Reconstruit le tableau quand les données changent"""
        Clock.schedule_once(self._build_table, 0)
    
    def _build_header(self):
        """Construit l'en-tête"""
        header_container = self.ids.header_container
        header_container.clear_widgets()
        
        if not self.columns:
            return
        
        header = DataTableHeader()
        
        for col in self.columns:
            cell = DataTableHeaderCell(
                text=col.get('title', col.get('key', '')),
                align=col.get('align', 'left'),
                column_width=dp(col.get('width', 120))
            )
            
            # Ajouter le clic pour le tri si activé
            if self.sortable:
                cell.bind(on_release=lambda x, key=col['key']: 
                         self._on_header_click(key))
            
            header.add_widget(cell)
        
        header_container.add_widget(header)
    
    def _build_content(self):
        """Construit le contenu du tableau"""
        content_grid = self.ids.content_grid
        content_grid.clear_widgets()
        
        if not self.data or not self.columns:
            # Afficher un message si vide
            self._show_empty_state()
            return
        
        for i, row_data in enumerate(self.data):
            row = DataTableRow(
                row_data=row_data,
                table=self,
                row_index=i,
                is_striped=(self.striped and i % 2 == 1)
            )
            
            for col in self.columns:
                key = col['key']
                value = str(row_data.get(key, ''))
                
                cell = DataTableCell(
                    text=value,
                    align=col.get('align', 'left'),
                    column_width=dp(col.get('width', 120))
                )
                
                row.add_widget(cell)
            
            content_grid.add_widget(row)
    
    def _show_empty_state(self):
        """Affiche un message quand le tableau est vide"""
        content_grid = self.ids.content_grid
        empty_box = BoxLayout(
            orientation='vertical',
            padding=dp(40),
            spacing=dp(10),
            size_hint_y=None,
            height=dp(200)
        )
        
        empty_label = Label(
            text='Aucune donnée à afficher',
            font_size=dp(16),
            color=(0.6, 0.6, 0.6, 1)
        )
        empty_box.add_widget(empty_label)
        content_grid.add_widget(empty_box)
    
    def _on_header_click(self, column_key):
        """Gère le clic sur l'en-tête pour le tri"""
        if self.sortable:
            self.dispatch('on_column_sort', column_key)
    
    def _select_row(self, row_index):
        """Sélectionne une ligne"""
        if not self.selectable:
            return
        
        # Désélectionner la ligne précédente
        if self.selected_row >= 0:
            old_row = self.ids.content_grid.children[-(self.selected_row + 1)]
            old_row.selected = False
        
        # Sélectionner la nouvelle ligne
        self.selected_row = row_index
        new_row = self.ids.content_grid.children[-(row_index + 1)]
        new_row.selected = True
        
        self.dispatch('on_row_select', row_index, self.data[row_index])
    
    def sort_by_column(self, column_key, reverse=False):
        """Trie les données par colonne"""
        if not self.data:
            return
        
        try:
            self.data = sorted(
                self.data, 
                key=lambda x: x.get(column_key, ''),
                reverse=reverse
            )
        except (TypeError, KeyError):
            pass  # Ignore les erreurs de tri
    
    def add_row(self, row_data):
        """Ajoute une ligne"""
        data_copy = list(self.data)
        data_copy.append(row_data)
        self.data = data_copy
    
    def remove_row(self, index):
        """Supprime une ligne"""
        if 0 <= index < len(self.data):
            data_copy = list(self.data)
            data_copy.pop(index)
            self.data = data_copy
    
    def update_row(self, index, row_data):
        """Met à jour une ligne"""
        if 0 <= index < len(self.data):
            data_copy = list(self.data)
            data_copy[index] = row_data
            self.data = data_copy
    
    def get_selected_data(self):
        """Retourne les données de la ligne sélectionnée"""
        if 0 <= self.selected_row < len(self.data):
            return self.data[self.selected_row]
        return None
    
    def clear_selection(self):
        """Efface la sélection"""
        if self.selected_row >= 0:
            row = self.ids.content_grid.children[-(self.selected_row + 1)]
            row.selected = False
            self.selected_row = -1
    
    # Événements
    def on_row_select(self, row_index, row_data):
        """Événement déclenché lors de la sélection d'une ligne"""
        pass
    
    def on_column_sort(self, column_key):
        """Événement déclenché lors du clic sur un en-tête"""
        pass


Builder.load_string(KV)