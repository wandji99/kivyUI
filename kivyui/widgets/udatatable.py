from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.behaviors import ButtonBehavior
from kivy.properties import (
    ListProperty,
    StringProperty,
    NumericProperty,
    BooleanProperty,
    ObjectProperty,
    DictProperty,
)
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.animation import Animation
from kivy.core.window import Window
from kivyui.behaviors import HoverBehavior
import json
import csv
from io import StringIO


KV = """
#:import rgba kivy.utils.rgba

<UDataTable>:
    orientation: 'vertical'
    spacing: 0
    padding: dp(2)
    canvas.before:
        # Fond blanc avec ombre légère
        Color:
            rgba: 0.98, 0.98, 0.98, 1
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [dp(12)]
        # Bordure subtile
        Color:
            rgba: 0.9, 0.9, 0.92, 1
        Line:
            rounded_rectangle: [self.x, self.y, self.width, self.height, dp(12)]
            width: 1

    # Search bar
    BoxLayout:
        id: search_container
        size_hint_y: None
        height: 0
        opacity: 0
        padding: [dp(20), dp(12)]
        spacing: dp(10)
        canvas.before:
            Color:
                rgba: 1, 1, 1, 1
            RoundedRectangle:
                size: self.size
                pos: self.pos
                radius: [dp(12), dp(12), 0, 0]

    # Toolbar (actions, export, etc.)
    BoxLayout:
        id: toolbar_container
        size_hint_y: None
        height: 0
        opacity: 0
        padding: [dp(20), dp(10)]
        spacing: dp(10)
        canvas.before:
            Color:
                rgba: 0.98, 0.98, 0.99, 1
            Rectangle:
                size: self.size
                pos: self.pos

    # Header
    BoxLayout:
        id: header_container
        size_hint_y: None
        height: dp(48)
        canvas.before:
            Color:
                rgba: 0.96, 0.97, 0.98, 1
            Rectangle:
                size: self.size
                pos: self.pos
            # Bordure inférieure
            Color:
                rgba: 0.88, 0.89, 0.91, 1
            Line:
                points: [self.x, self.y, self.x + self.width, self.y]
                width: 1

    # Loading overlay
    FloatLayout:
        id: loading_overlay
        size_hint_y: None
        height: 0
        opacity: 0
        canvas.before:
            Color:
                rgba: 1, 1, 1, 0.85
            RoundedRectangle:
                size: self.size
                pos: self.pos
                radius: [dp(12)]
        Label:
            text: 'Chargement...'
            font_size: dp(16)
            color: 0.3, 0.3, 0.3, 1

    # Content with scroll
    ScrollView:
        id: scroll_view
        do_scroll_x: True
        do_scroll_y: True
        bar_width: dp(8)
        scroll_type: ['bars']
        canvas.before:
            Color:
                rgba: 1, 1, 1, 1
            Rectangle:
                size: self.size
                pos: self.pos

        GridLayout:
            id: content_grid
            cols: 1
            size_hint_y: None
            height: self.minimum_height
            spacing: 0

    # Footer with selection info and pagination
    BoxLayout:
        id: footer_container
        size_hint_y: None
        height: 0
        opacity: 0
        padding: [dp(20), dp(12)]
        spacing: dp(10)
        canvas.before:
            Color:
                rgba: 0.98, 0.98, 0.99, 1
            RoundedRectangle:
                size: self.size
                pos: self.pos
                radius: [0, 0, dp(12), dp(12)]
            # Bordure supérieure
            Color:
                rgba: 0.88, 0.89, 0.91, 1
            Line:
                points: [self.x, self.y + self.height, self.x + self.width, self.y + self.height]
                width: 1

<DataTableHeader>:
    size_hint_y: None
    height: dp(48)
    spacing: dp(1)

<DataTableRow>:
    size_hint_y: None
    height: dp(48)
    spacing: 0
    canvas.before:
        Color:
            rgba: root.row_color
        Rectangle:
            size: self.size
            pos: self.pos
        # Bordure inférieure subtile
        Color:
            rgba: 0.94, 0.95, 0.96, 1
        Line:
            points: [self.x, self.y, self.x + self.width, self.y]
            width: 1

<SelectCheckbox>:
    size_hint: None, None
    size: dp(40), dp(40)
    canvas.before:
        # Bordure
        Color:
            rgba: root.bg_color if root.checked else (0.8, 0.82, 0.85, 1)
        RoundedRectangle:
            size: dp(18), dp(18)
            pos: self.center_x - dp(9), self.center_y - dp(9)
            radius: [dp(4)]
        # Fond si coché
        Color:
            rgba: root.bg_color if root.checked else (1, 1, 1, 1)
        RoundedRectangle:
            size: dp(16), dp(16)
            pos: self.center_x - dp(8), self.center_y - dp(8)
            radius: [dp(3)]
        # Checkmark
        Color:
            rgba: (1, 1, 1, 1) if root.checked else (0, 0, 0, 0)
        Line:
            points: [self.center_x - dp(5), self.center_y, self.center_x - dp(2), self.center_y - dp(3), self.center_x + dp(5), self.center_y + dp(5)]
            width: 2

# SearchInput utilise UTextInput, pas besoin de style KV

<DataTableActionButton>:
    size_hint: None, None
    size: dp(32), dp(32)
    color: 0.4, 0.4, 0.45, 1
    canvas.before:
        Color:
            rgba: root.bg_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [dp(8)]

<DataTableCell>:
    text_size: self.size
    halign: root.align
    valign: 'center'
    color: 0.2, 0.2, 0.25, 1
    font_size: dp(14)
    padding: [dp(16), dp(12)]

<DataTableHeaderCell>:
    text_size: self.size
    halign: root.align
    valign: 'center'
    color: 0.3, 0.3, 0.35, 1
    font_size: dp(13)
    padding: [dp(16), dp(12)]
    bold: True
    canvas.before:
        Color:
            rgba: root.cell_color
        Rectangle:
            size: self.size
            pos: self.pos

<PaginationButton>:
    size_hint: None, None
    size: dp(36), dp(36)
    color: 0.3, 0.3, 0.35, 1
    canvas.before:
        Color:
            rgba: root.bg_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [dp(8)]
"""


class SelectCheckbox(HoverBehavior, ButtonBehavior, Label):
    """Checkbox pour sélection de lignes"""
    
    checked = BooleanProperty(False)
    bg_color = ListProperty([0.3, 0.6, 0.95, 1])  # Bleu moderne
    check_color = ListProperty([0.3, 0.6, 0.95, 1])
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(checked=self._update_color)
    
    def _update_color(self, *args):
        if self.checked:
            self.bg_color = [0.3, 0.6, 0.95, 1]
        else:
            self.bg_color = [0.8, 0.82, 0.85, 1]
    
    def on_enter(self, *args):
        if not self.checked:
            anim = Animation(bg_color=[0.5, 0.7, 0.95, 1], duration=0.15)
            anim.start(self)
        Window.set_system_cursor('hand')
    
    def on_leave(self, *args):
        if not self.checked:
            anim = Animation(bg_color=[0.8, 0.82, 0.85, 1], duration=0.15)
            anim.start(self)
        Window.set_system_cursor('arrow')


# SearchInput sera importé de UTextInput plus tard


class DataTableActionButton(HoverBehavior, ButtonBehavior, Label):
    """Bouton d'action sur une ligne du tableau"""
    
    bg_color = ListProperty([0, 0, 0, 0])  # Transparent par défaut
    action_name = StringProperty('')
    
    def on_enter(self, *args):
        anim = Animation(bg_color=[0.94, 0.95, 0.97, 1], duration=0.15)
        anim.start(self)
        # Changer la couleur du texte au hover
        self.color = [0.3, 0.6, 0.95, 1]
        Window.set_system_cursor('hand')
    
    def on_leave(self, *args):
        anim = Animation(bg_color=[0, 0, 0, 0], duration=0.15)
        anim.start(self)
        # Restaurer la couleur du texte
        self.color = [0.4, 0.4, 0.45, 1]
        Window.set_system_cursor('arrow')


class DataTableCell(Label):
    """Cellule individuelle du tableau"""

    align = StringProperty("left")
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

    align = StringProperty("left")
    column_width = NumericProperty(dp(120))
    cell_color = ListProperty([0.96, 0.97, 0.98, 1])  # Gris très clair
    sort_indicator = StringProperty("")  # '', '↑', '↓'
    base_text = StringProperty("")

    def __init__(self, **kwargs):
        self.base_text = kwargs.get('text', '')
        super().__init__(**kwargs)
        self.size_hint_x = None
        self.width = self.column_width
        self.bind(column_width=self._update_width)
        self.bind(sort_indicator=self._update_text)
        Window.set_system_cursor('arrow')

    def _update_width(self, *args):
        self.width = self.column_width

    def _update_text(self, *args):
        # Ajouter l'indicateur de tri au texte
        if self.sort_indicator:
            self.text = f"{self.base_text} {self.sort_indicator}"
        else:
            self.text = self.base_text

    def on_enter(self, *args):
        """Effet hover"""
        anim = Animation(cell_color=[0.92, 0.94, 0.96, 1], duration=0.15)
        anim.start(self)
        Window.set_system_cursor('hand')

    def on_leave(self, *args):
        """Fin effet hover"""
        anim = Animation(cell_color=[0.96, 0.97, 0.98, 1], duration=0.15)
        anim.start(self)
        Window.set_system_cursor('arrow')


class DataTableRow(HoverBehavior, ButtonBehavior, BoxLayout):
    """Ligne du tableau avec hover et sélection"""

    selected = BooleanProperty(False)
    row_data = DictProperty({})
    table = ObjectProperty(None)
    row_index = NumericProperty(-1)
    is_striped = BooleanProperty(False)
    row_color = ListProperty([1, 1, 1, 1])  # Blanc

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(selected=self._update_color)
        self.bind(hovered=self._update_color)
        self.bind(is_striped=self._update_color)
        self._update_color()

    def _update_color(self, *args):
        """Met à jour la couleur selon l'état avec animation"""
        target_color = None
        
        if self.selected:
            target_color = [0.93, 0.95, 0.99, 1]  # Bleu très clair
        elif self.hovered:
            target_color = [0.97, 0.98, 0.99, 1]  # Gris très clair
        elif self.is_striped:
            target_color = [0.98, 0.99, 0.99, 1]  # Presque blanc
        else:
            target_color = [1, 1, 1, 1]  # Blanc
        
        if target_color:
            anim = Animation(row_color=target_color, duration=0.15)
            anim.start(self)

    def on_enter(self, *args):
        """Effet hover"""
        super().on_enter(*args)
        if self.table and self.table.selectable:
            Window.set_system_cursor('hand')

    def on_leave(self, *args):
        """Fin effet hover"""
        super().on_leave(*args)
        Window.set_system_cursor('arrow')

    def on_release(self):
        """Gère le clic sur la ligne"""
        if self.table and self.table.selectable:
            self.table._select_row(self.row_index)


class DataTableHeader(BoxLayout):
    """En-tête du tableau"""
    pass


class PaginationButton(HoverBehavior, ButtonBehavior, Label):
    """Bouton de pagination"""
    
    bg_color = ListProperty([1, 1, 1, 1])
    is_active = BooleanProperty(False)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(is_active=self._update_color)
        self._update_color()
    
    def _update_color(self, *args):
        if self.is_active:
            self.bg_color = [0.3, 0.6, 0.95, 1]  # Bleu actif
            self.color = [1, 1, 1, 1]  # Texte blanc
        else:
            self.bg_color = [1, 1, 1, 1]  # Blanc
            self.color = [0.3, 0.3, 0.35, 1]  # Texte gris
    
    def on_enter(self, *args):
        if not self.is_active:
            anim = Animation(bg_color=[0.95, 0.96, 0.98, 1], duration=0.15)
            anim.start(self)
        Window.set_system_cursor('hand')
    
    def on_leave(self, *args):
        if not self.is_active:
            anim = Animation(bg_color=[1, 1, 1, 1], duration=0.15)
            anim.start(self)
        Window.set_system_cursor('arrow')


class UDataTable(BoxLayout):
    """
    Widget DataTable moderne pour Kivy - Version 3
    Inspiré de NuxtUI Table

    Propriétés de base:
    - columns: Liste des colonnes [{'key': 'name', 'title': 'Nom', 'width': 150}]
    - data: Liste des données [{'name': 'John', 'age': 30}]
    - selectable: Permet la sélection de lignes
    - sortable: Permet le tri des colonnes
    - striped: Lignes alternées
    - paginated: Active la pagination
    - rows_per_page: Nombre de lignes par page
    - loading: État de chargement
    
    Nouvelles propriétés V3:
    - searchable: Active la barre de recherche
    - search_placeholder: Texte du placeholder de recherche
    - search_columns: Colonnes à inclure dans la recherche ([] = toutes)
    - multi_select: Active la multi-sélection avec checkboxes
    - selected_rows: Liste des indices des lignes sélectionnées
    - row_actions: Actions disponibles par ligne [{'icon': '✎', 'name': 'edit', 'callback': fn}]
    - column_formatters: Formatters personnalisés par colonne {'col': fn}
    - exportable: Active les boutons d'export
    - show_footer: Affiche le footer avec infos de sélection
    """

    # Propriétés de base
    columns = ListProperty([])
    data = ListProperty([])
    selectable = BooleanProperty(True)
    sortable = BooleanProperty(True)
    striped = BooleanProperty(True)
    selected_row = NumericProperty(-1)
    
    # Pagination
    paginated = BooleanProperty(False)
    rows_per_page = NumericProperty(10)
    current_page = NumericProperty(1)
    
    # Loading
    loading = BooleanProperty(False)
    
    # Tri
    _sort_column = StringProperty('')
    _sort_reverse = BooleanProperty(False)
    
    # Nouvelles propriétés V3
    searchable = BooleanProperty(False)
    search_placeholder = StringProperty('Rechercher...')
    search_columns = ListProperty([])  # Vide = toutes les colonnes
    search_query = StringProperty('')
    
    multi_select = BooleanProperty(False)
    selected_rows = ListProperty([])
    
    row_actions = ListProperty([])
    column_formatters = DictProperty({})
    
    exportable = BooleanProperty(False)
    show_footer = BooleanProperty(True)
    
    # Données filtrées (après recherche)
    _filtered_data = ListProperty([])

    # Événements
    __events__ = ("on_row_select", "on_column_sort", "on_page_change", "on_search", "on_multi_select", "on_row_action")

    def __init__(self, **kwargs):
        # Initialiser _filtered_data AVANT super().__init__
        # car les bindings peuvent être déclenchés pendant l'init
        self._filtered_data = []
        
        super().__init__(**kwargs)
        
        # Initialiser les données filtrées avec les données initiales
        if self.data:
            self._filtered_data = list(self.data)
        
        # Bindings existants
        self.bind(columns=self._rebuild_table)
        self.bind(data=self._on_data_change)
        self.bind(paginated=self._rebuild_table)
        self.bind(current_page=self._rebuild_table)
        self.bind(loading=self._toggle_loading)
        
        # Nouveaux bindings V3
        self.bind(searchable=self._rebuild_table)
        self.bind(search_query=self._on_search_change)
        self.bind(multi_select=self._rebuild_table)
        self.bind(row_actions=self._rebuild_table)
        self.bind(exportable=self._rebuild_toolbar)
        self.bind(show_footer=self._rebuild_footer)
        
        # Construire le tableau après tous les bindings
        Clock.schedule_once(self._build_table, 0)
    
    def _on_data_change(self, *args):
        """Appelé quand les données changent"""
        self._apply_search()
        self._rebuild_table()
    
    def _on_search_change(self, *args):
        """Appelé quand la recherche change"""
        self._apply_search()
        self.current_page = 1  # Retour à la première page
        self._rebuild_table()
        self.dispatch('on_search', self.search_query)

    def _build_table(self, *args):
        """Construit le tableau"""
        self._build_search_bar()
        self._build_toolbar()
        self._build_header()
        self._build_content()
        self._build_footer()
    
    def _apply_search(self):
        """Applique le filtre de recherche"""
        # Si pas de données, initialiser avec liste vide
        if not self.data:
            self._filtered_data = []
            return
        
        # Si pas de recherche ou recherche désactivée, utiliser toutes les données
        if not self.search_query or not self.searchable:
            self._filtered_data = list(self.data)
            return
        
        query = self.search_query.lower()
        
        # Déterminer les colonnes à rechercher
        if self.search_columns:
            search_cols = self.search_columns
        elif self.columns:
            search_cols = [col['key'] for col in self.columns]
        else:
            # Si pas de colonnes définies, chercher dans toutes les clés
            search_cols = list(self.data[0].keys()) if self.data else []
        
        filtered = []
        for row in self.data:
            # Chercher dans les colonnes spécifiées
            for col_key in search_cols:
                value = str(row.get(col_key, '')).lower()
                if query in value:
                    filtered.append(row)
                    break
        
        self._filtered_data = filtered
    
    def _build_search_bar(self):
        """Construit la barre de recherche"""
        from kivyui.widgets.utextinput import UTextInput
        from kivyui.icons.icon_widget import Icon
        
        search_container = self.ids.search_container
        search_container.clear_widgets()
        
        if not self.searchable:
            search_container.height = 0
            search_container.opacity = 0
            return
        
        search_container.height = dp(60)
        search_container.opacity = 1
        
        # Icône de recherche dans un FloatLayout pour centrage
        from kivy.uix.floatlayout import FloatLayout
        
        icon_container = FloatLayout(
            size_hint_x=None,
            width=dp(40)
        )
        search_icon = Icon(
            'search',
            size=24,
            color=(0.7, 0.7, 0.7, 1)
        )
        search_icon.pos_hint = {'center_x': 0.5, 'center_y': 0.5}
        icon_container.add_widget(search_icon)
        search_container.add_widget(icon_container)
        
        # Champ de recherche avec UTextInput
        search_input = UTextInput(
            hint_text=self.search_placeholder,
            text=self.search_query,
            color='blue',  # Utiliser le système de couleurs KivyUI
            size_hint_y=None,
            height=dp(40)
        )
        search_input.bind(text=lambda instance, value: setattr(self, 'search_query', value))
        search_container.add_widget(search_input)
        
        # Bouton clear si recherche active
        if self.search_query:
            from kivyui.icons.icon_widget import Icon
            from kivy.uix.floatlayout import FloatLayout
            
            # Wrapper pour rendre l'icône cliquable
            clear_btn = DataTableActionButton(
                size_hint_x=None,
                width=dp(40)
            )
            clear_btn.clear_widgets()  # Enlever le texte par défaut
            
            # FloatLayout pour centrer l'icône
            float_layout = FloatLayout(size_hint=(1, 1))
            
            clear_icon = Icon(
                'x',
                size=20,
                color=(0.7, 0.7, 0.7, 1)
            )
            clear_icon.pos_hint = {'center_x': 0.5, 'center_y': 0.5}
            
            float_layout.add_widget(clear_icon)
            clear_btn.add_widget(float_layout)
            clear_btn.bind(on_release=lambda x: self.clear_search())
            search_container.add_widget(clear_btn)
    
    def _build_toolbar(self):
        """Construit la barre d'outils (export, etc.)"""
        from kivyui.widgets.ubutton import UButton
        
        toolbar_container = self.ids.toolbar_container
        toolbar_container.clear_widgets()
        
        if not self.exportable and not (self.multi_select and self.selected_rows):
            toolbar_container.height = 0
            toolbar_container.opacity = 0
            return
        
        toolbar_container.height = dp(50)
        toolbar_container.opacity = 1
        
        # Info de sélection multiple
        if self.multi_select and self.selected_rows:
            selection_label = Label(
                text=f'{len(self.selected_rows)} ligne(s) sélectionnée(s)',
                size_hint_x=None,
                width=dp(200),
                color=(0.3, 0.6, 1, 1),
                font_size=dp(14)
            )
            toolbar_container.add_widget(selection_label)
            
            # Bouton désélectionner tout avec UButton
            deselect_btn = UButton(
                text='Désélectionner',
                color='stone',
                variant='ghost',
                size_hint_x=None,
                width=dp(130)
            )
            deselect_btn.bind(on_release=lambda x: self.deselect_all())
            toolbar_container.add_widget(deselect_btn)
        
        # Spacer
        toolbar_container.add_widget(BoxLayout())
        
        # Boutons d'export avec UButton (utiliser le texte du bouton directement)
        if self.exportable:
            # Bouton CSV
            export_csv_btn = UButton(
                text='CSV',
                color='green',
                variant='outline',
                size_hint_x=None,
                width=dp(80)
            )
            export_csv_btn.bind(on_release=lambda x: self.export_to_csv())
            toolbar_container.add_widget(export_csv_btn)
            
            # Bouton JSON
            export_json_btn = UButton(
                text='JSON',
                color='blue',
                variant='outline',
                size_hint_x=None,
                width=dp(80)
            )
            export_json_btn.bind(on_release=lambda x: self.export_to_json())
            toolbar_container.add_widget(export_json_btn)
    
    def _rebuild_toolbar(self, *args):
        """Reconstruit la toolbar"""
        Clock.schedule_once(lambda dt: self._build_toolbar(), 0)

    def _rebuild_table(self, *args):
        """Reconstruit le tableau quand les données changent"""
        Clock.schedule_once(self._build_table, 0)
    
    def _toggle_loading(self, *args):
        """Affiche/masque l'overlay de chargement"""
        overlay = self.ids.loading_overlay
        if self.loading:
            overlay.height = self.ids.scroll_view.height
            anim = Animation(opacity=1, duration=0.2)
            anim.start(overlay)
        else:
            anim = Animation(opacity=0, duration=0.2)
            anim.bind(on_complete=lambda *x: setattr(overlay, 'height', 0))
            anim.start(overlay)

    def _build_header(self):
        """Construit l'en-tête"""
        header_container = self.ids.header_container
        header_container.clear_widgets()

        if not self.columns:
            return

        header = DataTableHeader()
        
        # Checkbox "Select All" si multi-sélection
        if self.multi_select:
            select_all_checkbox = SelectCheckbox(
                checked=len(self.selected_rows) == len(self._filtered_data) and len(self._filtered_data) > 0
            )
            select_all_checkbox.bind(on_release=lambda x: self._toggle_select_all())
            header.add_widget(select_all_checkbox)

        for col in self.columns:
            col_key = col["key"]
            cell = DataTableHeaderCell(
                text=col.get("title", col_key),
                base_text=col.get("title", col_key),
                align=col.get("align", "left"),
                column_width=dp(col.get("width", 120)),
            )
            
            # Ajouter l'indicateur de tri si c'est la colonne active
            if self._sort_column == col_key:
                cell.sort_indicator = '↓' if self._sort_reverse else '↑'

            # Ajouter le clic pour le tri si activé
            if self.sortable:
                cell.bind(
                    on_release=lambda x, key=col_key: self._on_header_click(key)
                )

            header.add_widget(cell)
        
        # Colonne pour les actions si nécessaire
        if self.row_actions:
            actions_header = DataTableHeaderCell(
                text='Actions',
                base_text='Actions',
                align='center',
                column_width=dp(len(self.row_actions) * 40 + 20)
            )
            header.add_widget(actions_header)

        header_container.add_widget(header)

    def _build_content(self):
        """Construit le contenu du tableau"""
        content_grid = self.ids.content_grid
        content_grid.clear_widgets()

        if not self._filtered_data or not self.columns:
            self._show_empty_state()
            return

        # Déterminer les données à afficher (avec pagination)
        display_data = self._get_page_data()

        for i, row_data in enumerate(display_data):
            # Index réel dans les données filtrées
            real_index = i if not self.paginated else (self.current_page - 1) * self.rows_per_page + i
            
            row = DataTableRow(
                row_data=row_data,
                table=self,
                row_index=real_index,
                is_striped=(self.striped and i % 2 == 1),
            )
            
            # Checkbox de sélection si multi-select
            if self.multi_select:
                checkbox = SelectCheckbox(
                    checked=real_index in self.selected_rows
                )
                checkbox.bind(on_release=lambda x, idx=real_index: self._toggle_row_selection(idx))
                row.add_widget(checkbox)

            # Cellules de données
            for col in self.columns:
                key = col["key"]
                raw_value = row_data.get(key, "")
                
                # Appliquer le formatter si défini
                if key in self.column_formatters:
                    try:
                        formatted_value = self.column_formatters[key](raw_value)
                    except Exception:
                        formatted_value = str(raw_value)
                else:
                    formatted_value = str(raw_value)

                cell = DataTableCell(
                    text=formatted_value,
                    align=col.get("align", "left"),
                    column_width=dp(col.get("width", 120)),
                )

                row.add_widget(cell)
            
            # Boutons d'action si définis
            if self.row_actions:
                from kivyui.icons.icon_font import IconFont
                
                actions_container = BoxLayout(
                    size_hint_x=None,
                    width=dp(len(self.row_actions) * 36 + 8),
                    spacing=dp(4),
                    padding=[dp(4), 0],
                    orientation='horizontal'
                )
                
                for action in self.row_actions:
                    icon_name = action.get('icon', 'circle')
                    
                    # Créer le bouton d'action avec l'icône directement en texte
                    action_btn = DataTableActionButton(
                        action_name=action.get('name', ''),
                        size_hint=(None, None),
                        size=(dp(32), dp(32)),
                        text=IconFont.get(icon_name),  # Utiliser directement le caractère de l'icône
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
    
    def _get_page_data(self):
        """Retourne les données de la page courante"""
        if not self.paginated:
            return self._filtered_data
        
        start = (self.current_page - 1) * self.rows_per_page
        end = start + self.rows_per_page
        return self._filtered_data[start:end]
    
    def _get_total_pages(self):
        """Retourne le nombre total de pages"""
        if not self.paginated or not self._filtered_data:
            return 1
        return max(1, (len(self._filtered_data) + self.rows_per_page - 1) // self.rows_per_page)

    def _show_empty_state(self):
        """Affiche un message quand le tableau est vide"""
        content_grid = self.ids.content_grid
        empty_box = BoxLayout(
            orientation="vertical",
            padding=dp(40),
            spacing=dp(10),
            size_hint_y=None,
            height=dp(200),
        )

        empty_label = Label(
            text="Aucune donnée à afficher", font_size=dp(16), color=(0.6, 0.6, 0.6, 1)
        )
        empty_box.add_widget(empty_label)
        content_grid.add_widget(empty_box)

    def _toggle_select_all(self):
        """Sélectionne/désélectionne toutes les lignes"""
        if len(self.selected_rows) == len(self._filtered_data):
            self.deselect_all()
        else:
            self.select_all()
    
    def _toggle_row_selection(self, row_index):
        """Toggle la sélection d'une ligne"""
        if row_index in self.selected_rows:
            selected = list(self.selected_rows)
            selected.remove(row_index)
            self.selected_rows = selected
        else:
            selected = list(self.selected_rows)
            selected.append(row_index)
            self.selected_rows = selected
        
        self.dispatch('on_multi_select', self.selected_rows)
        self._rebuild_table()
    
    def _on_row_action(self, action, row_data, row_index):
        """Gère le clic sur un bouton d'action"""
        callback = action.get('callback')
        if callback:
            callback(row_data, row_index)
        self.dispatch('on_row_action', action.get('name', ''), row_data, row_index)
    
    def _on_header_click(self, column_key):
        """Gère le clic sur l'en-tête pour le tri"""
        if self.sortable:
            # Alterner le sens du tri si même colonne
            if self._sort_column == column_key:
                self._sort_reverse = not self._sort_reverse
            else:
                self._sort_column = column_key
                self._sort_reverse = False
            
            self.sort_by_column(column_key, self._sort_reverse)
            self.dispatch("on_column_sort", column_key)

    def _select_row(self, row_index):
        """Sélectionne une ligne"""
        if not self.selectable:
            return

        content_grid = self.ids.content_grid
        
        # Désélectionner la ligne précédente
        if self.selected_row >= 0:
            try:
                # Calculer l'index dans le grid (peut être différent avec pagination)
                if self.paginated:
                    old_grid_index = self.selected_row - (self.current_page - 1) * self.rows_per_page
                    if 0 <= old_grid_index < len(content_grid.children):
                        old_row = content_grid.children[-(old_grid_index + 1)]
                        old_row.selected = False
                else:
                    if self.selected_row < len(content_grid.children):
                        old_row = content_grid.children[-(self.selected_row + 1)]
                        old_row.selected = False
            except IndexError:
                pass  # La ligne n'existe plus

        # Sélectionner la nouvelle ligne
        self.selected_row = row_index
        
        # Calculer l'index dans le grid
        if self.paginated:
            grid_index = row_index - (self.current_page - 1) * self.rows_per_page
        else:
            grid_index = row_index
        
        try:
            if 0 <= grid_index < len(content_grid.children):
                new_row = content_grid.children[-(grid_index + 1)]
                new_row.selected = True
                self.dispatch("on_row_select", row_index, self.data[row_index])
        except IndexError:
            pass  # La ligne n'existe pas

    def sort_by_column(self, column_key, reverse=False):
        """Trie les données par colonne"""
        if not self._filtered_data:
            return

        try:
            # Trier les données filtrées
            sorted_data = sorted(
                self._filtered_data, key=lambda x: x.get(column_key, ""), reverse=reverse
            )
            self._filtered_data = sorted_data
            self._sort_column = column_key
            self._sort_reverse = reverse
        except (TypeError, KeyError):
            pass  # Ignore les erreurs de tri
    
    def _build_footer(self):
        """Construit le footer avec pagination et infos"""
        footer_container = self.ids.footer_container
        footer_container.clear_widgets()
        
        if not self.show_footer or (not self.paginated and not self.multi_select):
            footer_container.height = 0
            footer_container.opacity = 0
            return
        
        footer_container.height = dp(50)
        footer_container.opacity = 1
        
        # Info sur les lignes affichées
        if self.paginated:
            start = (self.current_page - 1) * self.rows_per_page + 1
            end = min(self.current_page * self.rows_per_page, len(self._filtered_data))
            total = len(self._filtered_data)
            
            # Ajouter info de recherche si active
            search_info = f" (filtrées de {len(self.data)})" if self.search_query else ""
            
            info_label = Label(
                text=f'{start}-{end} sur {total}{search_info}',
                size_hint_x=None,
                width=dp(200),
                color=(0.7, 0.7, 0.7, 1),
                font_size=dp(14),
                halign='left'
            )
            footer_container.add_widget(info_label)
        else:
            # Info simple
            total = len(self._filtered_data)
            search_info = f" (filtrées de {len(self.data)})" if self.search_query else ""
            info_label = Label(
                text=f'{total} ligne(s){search_info}',
                size_hint_x=None,
                width=dp(200),
                color=(0.7, 0.7, 0.7, 1),
                font_size=dp(14),
                halign='left'
            )
            footer_container.add_widget(info_label)
        
        # Spacer
        footer_container.add_widget(BoxLayout())
        
        # Pagination si activée
        if self.paginated and self._filtered_data:
            total_pages = self._get_total_pages()
            
            # Bouton précédent
            prev_btn = PaginationButton(
                text='‹',
                font_size=dp(20),
                disabled=self.current_page <= 1
            )
            prev_btn.bind(on_release=lambda x: self._change_page(self.current_page - 1))
            footer_container.add_widget(prev_btn)
            
            # Numéros de page
            max_buttons = 5
            start_page = max(1, self.current_page - max_buttons // 2)
            end_page = min(total_pages, start_page + max_buttons - 1)
            
            if end_page - start_page < max_buttons - 1:
                start_page = max(1, end_page - max_buttons + 1)
            
            for page in range(start_page, end_page + 1):
                page_btn = PaginationButton(
                    text=str(page),
                    is_active=(page == self.current_page),
                    font_size=dp(14)
                )
                page_btn.bind(on_release=lambda x, p=page: self._change_page(p))
                footer_container.add_widget(page_btn)
            
            # Bouton suivant
            next_btn = PaginationButton(
                text='›',
                font_size=dp(20),
                disabled=self.current_page >= total_pages
            )
            next_btn.bind(on_release=lambda x: self._change_page(self.current_page + 1))
            footer_container.add_widget(next_btn)
    
    def _rebuild_footer(self, *args):
        """Reconstruit le footer"""
        Clock.schedule_once(lambda dt: self._build_footer(), 0)
    
    def _change_page(self, page):
        """Change de page"""
        total_pages = self._get_total_pages()
        if 1 <= page <= total_pages:
            self.current_page = page
            # Réinitialiser la sélection sans essayer d'accéder aux anciennes lignes
            self.selected_row = -1
            self.dispatch("on_page_change", page)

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
            # Vérifier que la ligne existe encore dans le grid
            content_grid = self.ids.content_grid
            if content_grid.children and self.selected_row < len(content_grid.children):
                try:
                    row = content_grid.children[-(self.selected_row + 1)]
                    row.selected = False
                except IndexError:
                    pass  # La ligne n'existe plus (pagination, etc.)
            self.selected_row = -1
    
    # Nouvelles méthodes V3
    
    def search(self, query):
        """Lance une recherche"""
        self.search_query = query
    
    def clear_search(self):
        """Efface la recherche"""
        self.search_query = ''
    
    def select_all(self):
        """Sélectionne toutes les lignes (filtrées)"""
        if not self.multi_select:
            return
        self.selected_rows = list(range(len(self._filtered_data)))
        self.dispatch('on_multi_select', self.selected_rows)
        self._rebuild_table()
    
    def deselect_all(self):
        """Désélectionne toutes les lignes"""
        if not self.multi_select:
            return
        self.selected_rows = []
        self.dispatch('on_multi_select', self.selected_rows)
        self._rebuild_table()
    
    def get_selected_rows(self):
        """Retourne les données des lignes sélectionnées"""
        if self.multi_select:
            return [self._filtered_data[i] for i in self.selected_rows if i < len(self._filtered_data)]
        elif self.selected_row >= 0:
            return [self.get_selected_data()]
        return []
    
    def set_column_formatter(self, column_key, formatter_fn):
        """Définit un formatter pour une colonne"""
        formatters = dict(self.column_formatters)
        formatters[column_key] = formatter_fn
        self.column_formatters = formatters
        self._rebuild_table()
    
    def export_to_csv(self):
        """Exporte les données en CSV"""
        if not self._filtered_data or not self.columns:
            print("Aucune donnée à exporter")
            return None
        
        output = StringIO()
        writer = csv.DictWriter(output, fieldnames=[col['key'] for col in self.columns])
        writer.writeheader()
        writer.writerows(self._filtered_data)
        
        csv_content = output.getvalue()
        output.close()
        
        print("Export CSV:")
        print(csv_content)
        return csv_content
    
    def export_to_json(self):
        """Exporte les données en JSON"""
        if not self._filtered_data:
            print("Aucune donnée à exporter")
            return None
        
        json_content = json.dumps(self._filtered_data, indent=2, ensure_ascii=False)
        print("Export JSON:")
        print(json_content)
        return json_content

    # Événements
    def on_row_select(self, *args):
        """Événement déclenché lors de la sélection d'une ligne
        Args: row_index, row_data
        """
        pass

    def on_column_sort(self, *args):
        """Événement déclenché lors du clic sur un en-tête
        Args: column_key
        """
        pass
    
    def on_page_change(self, *args):
        """Événement déclenché lors du changement de page
        Args: page
        """
        pass
    
    def on_search(self, *args):
        """Événement déclenché lors d'une recherche
        Args: query
        """
        pass
    
    def on_multi_select(self, *args):
        """Événement déclenché lors de la multi-sélection
        Args: selected_rows
        """
        pass
    
    def on_row_action(self, *args):
        """Événement déclenché lors d'une action sur une ligne
        Args: action_name, row_data, row_index
        """
        pass


Builder.load_string(KV)
