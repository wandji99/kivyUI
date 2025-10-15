"""
UDataTable V4 - Widget de tableau de données modulaire
Classe principale avec support clavier et export amélioré
"""

from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.properties import (
    ListProperty,
    StringProperty,
    NumericProperty,
    BooleanProperty,
    DictProperty,
)
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.animation import Animation
from pathlib import Path

from .components import (
    SelectCheckbox,
    DataTableActionButton,
    DataTableCell,
    DataTableHeaderCell,
    DataTableRow,
    DataTableHeader,
    PaginationButton,
)
from .keyboard import KeyboardSupport
from .export import ExportMixin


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


class UDataTable(KeyboardSupport, ExportMixin, BoxLayout):
    """
    Widget DataTable moderne pour Kivy - Version 4
    Inspiré de NuxtUI Table
    
    Améliorations V4:
    - Architecture modulaire (séparation en fichiers)
    - Support du clavier (navigation, sélection)
    - Export vers fichiers (CSV, JSON)
    - Meilleure gestion des erreurs
    - Documentation complète
    
    Propriétés de base:
    - columns: Liste des colonnes [{'key': 'name', 'title': 'Nom', 'width': 150}]
    - data: Liste des données [{'name': 'John', 'age': 30}]
    - selectable: Permet la sélection de lignes
    - sortable: Permet le tri des colonnes
    - striped: Lignes alternées
    - paginated: Active la pagination
    - rows_per_page: Nombre de lignes par page
    - loading: État de chargement
    
    Propriétés V3:
    - searchable: Active la barre de recherche
    - search_placeholder: Texte du placeholder de recherche
    - search_columns: Colonnes à inclure dans la recherche ([] = toutes)
    - multi_select: Active la multi-sélection avec checkboxes
    - selected_rows: Liste des indices des lignes sélectionnées
    - row_actions: Actions disponibles par ligne [{'icon': '✎', 'name': 'edit', 'callback': fn}]
    - column_formatters: Formatters personnalisés par colonne {'col': fn}
    - exportable: Active les boutons d'export
    - show_footer: Affiche le footer avec infos de sélection
    
    Propriétés V4:
    - keyboard_navigation: Active la navigation au clavier (défaut: True)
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
    
    # Propriétés V3
    searchable = BooleanProperty(False)
    search_placeholder = StringProperty('Rechercher...')
    search_columns = ListProperty([])
    search_query = StringProperty('')
    
    multi_select = BooleanProperty(False)
    selected_rows = ListProperty([])
    
    row_actions = ListProperty([])
    column_formatters = DictProperty({})
    
    exportable = BooleanProperty(False)
    show_footer = BooleanProperty(True)
    
    # Propriétés V4
    keyboard_navigation = BooleanProperty(True)
    
    # Données filtrées (après recherche)
    _filtered_data = ListProperty([])

    # Événements
    __events__ = (
        "on_row_select",
        "on_column_sort",
        "on_page_change",
        "on_search",
        "on_multi_select",
        "on_row_action"
    )

    def __init__(self, **kwargs):
        # Initialiser _filtered_data AVANT super().__init__
        self._filtered_data = []
        
        super().__init__(**kwargs)
        
        # Initialiser les données filtrées
        if self.data:
            self._filtered_data = list(self.data)
        
        # Bindings
        self.bind(columns=self._rebuild_table)
        self.bind(data=self._on_data_change)
        self.bind(paginated=self._rebuild_table)
        self.bind(current_page=self._rebuild_table)
        self.bind(loading=self._toggle_loading)
        self.bind(searchable=self._rebuild_table)
        self.bind(search_query=self._on_search_change)
        self.bind(multi_select=self._rebuild_table)
        self.bind(row_actions=self._rebuild_table)
        self.bind(exportable=self._rebuild_toolbar)
        self.bind(show_footer=self._rebuild_footer)
        self.bind(keyboard_navigation=self._on_keyboard_navigation_change)
        
        # Construire le tableau
        Clock.schedule_once(self._build_table, 0)
        
        # Activer le clavier si demandé
        if self.keyboard_navigation:
            Clock.schedule_once(lambda dt: self.enable_keyboard(), 0.1)
    
    def _on_keyboard_navigation_change(self, *args):
        """Gère l'activation/désactivation du clavier"""
        if self.keyboard_navigation:
            self.enable_keyboard()
        else:
            self.disable_keyboard()
    
    def _on_data_change(self, *args):
        """Appelé quand les données changent"""
        self._apply_search()
        self._rebuild_table()
    
    def _on_search_change(self, *args):
        """Appelé quand la recherche change"""
        self._apply_search()
        self.current_page = 1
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
        """Applique le filtre de recherche sur les données
        
        Recherche par substring (case-insensitive) dans les colonnes
        spécifiées par search_columns, ou toutes les colonnes si vide.
        
        Met à jour _filtered_data avec les résultats.
        """
        if not self.data:
            self._filtered_data = []
            return
        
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
            search_cols = list(self.data[0].keys()) if self.data else []
        
        filtered = []
        for row in self.data:
            for col_key in search_cols:
                value = str(row.get(col_key, '')).lower()
                if query in value:
                    filtered.append(row)
                    break
        
        self._filtered_data = filtered
    
    def _build_search_bar(self):
        """Construit la barre de recherche"""
        from kivyui.icons.icon_widget import Icon
        from kivy.uix.floatlayout import FloatLayout
        from kivy.uix.textinput import TextInput
        from kivy.graphics import Color, RoundedRectangle, Line
        
        search_container = self.ids.search_container
        search_container.clear_widgets()
        
        if not self.searchable:
            search_container.height = 0
            search_container.opacity = 0
            return
        
        search_container.height = dp(60)
        search_container.opacity = 1
        
        # Icône de recherche
        icon_container = FloatLayout(size_hint_x=None, width=dp(40))
        search_icon = Icon('search', size=24, color=(0.7, 0.7, 0.7, 1))
        search_icon.pos_hint = {'center_x': 0.5, 'center_y': 0.5}
        icon_container.add_widget(search_icon)
        search_container.add_widget(icon_container)
        
        # Container avec fond arrondi pour le TextInput
        from kivy.uix.boxlayout import BoxLayout
        
        input_container = BoxLayout(
            size_hint_y=None,
            height=dp(40)
        )
        
        # Ajouter le fond arrondi avec bordure au container
        with input_container.canvas.before:
            # Fond blanc arrondi
            Color(1, 1, 1, 1)
            input_container._bg_rect = RoundedRectangle(
                pos=input_container.pos,
                size=input_container.size,
                radius=[dp(8)]
            )
            # Bordure grise subtile
            Color(0.88, 0.89, 0.91, 1)
            input_container._border_line = Line(
                rounded_rectangle=(
                    input_container.x, input_container.y,
                    input_container.width, input_container.height,
                    dp(8)
                ),
                width=1
            )
        
        # Mettre à jour le fond et la bordure quand la taille/position change
        def update_container_graphics(instance, value):
            input_container._bg_rect.pos = instance.pos
            input_container._bg_rect.size = instance.size
            input_container._border_line.rounded_rectangle = (
                instance.x, instance.y,
                instance.width, instance.height,
                dp(8)
            )
        
        input_container.bind(pos=update_container_graphics, size=update_container_graphics)
        
        # TextInput à l'intérieur du container
        search_input = TextInput(
            hint_text=self.search_placeholder,
            text=self.search_query,
            multiline=False,
            background_color=[0, 0, 0, 0],  # Transparent
            foreground_color=[0.2, 0.2, 0.2, 1],  # Texte gris foncé
            hint_text_color=[0.6, 0.6, 0.6, 1],  # Hint gris moyen
            cursor_color=[0.3, 0.6, 0.95, 1],  # Curseur bleu
            padding=[dp(12), dp(10)],
            font_size=dp(14)
        )
        
        # Binding pour mettre à jour la recherche
        def on_text_change(instance, value):
            self.search_query = value
        
        search_input.bind(text=on_text_change)
        
        input_container.add_widget(search_input)
        search_container.add_widget(input_container)
        
        # Bouton clear si recherche active
        if self.search_query:
            clear_btn = DataTableActionButton(size_hint_x=None, width=dp(40))
            clear_btn.clear_widgets()
            
            float_layout = FloatLayout(size_hint=(1, 1))
            clear_icon = Icon('x', size=20, color=(0.7, 0.7, 0.7, 1))
            clear_icon.pos_hint = {'center_x': 0.5, 'center_y': 0.5}
            
            float_layout.add_widget(clear_icon)
            clear_btn.add_widget(float_layout)
            clear_btn.bind(on_release=lambda x: self.clear_search())
            search_container.add_widget(clear_btn)
    
    def _build_toolbar(self):
        """Construit la barre d'outils (export, sélection)"""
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
        
        # Boutons d'export (intelligents : sélection si présente, sinon tout)
        if self.exportable:
            # Texte adaptatif selon la sélection
            has_selection = self.multi_select and self.selected_rows
            csv_text = f'CSV ({len(self.selected_rows)})' if has_selection else 'Exporter CSV'
            json_text = f'JSON ({len(self.selected_rows)})' if has_selection else 'Exporter JSON'
            
            export_csv_btn = UButton(
                text=csv_text,
                color='green',
                variant='outline',
                size_hint_x=None,
                width=dp(130)
            )
            export_csv_btn.bind(on_release=lambda x: self._smart_export_csv())
            toolbar_container.add_widget(export_csv_btn)
            
            export_json_btn = UButton(
                text=json_text,
                color='blue',
                variant='outline',
                size_hint_x=None,
                width=dp(140)
            )
            export_json_btn.bind(on_release=lambda x: self._smart_export_json())
            toolbar_container.add_widget(export_json_btn)
    
    def _rebuild_toolbar(self, *args):
        """Reconstruit la toolbar"""
        Clock.schedule_once(lambda dt: self._build_toolbar(), 0)

    def _rebuild_table(self, *args):
        """Reconstruit le tableau"""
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
        """Construit l'en-tête du tableau"""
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
            
            # Indicateur de tri
            if self._sort_column == col_key:
                cell.sort_indicator = '↓' if self._sort_reverse else '↑'

            # Clic pour tri
            if self.sortable:
                cell.bind(on_release=lambda x, key=col_key: self._on_header_click(key))

            header.add_widget(cell)
        
        # Colonne actions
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

        display_data = self._get_page_data()

        for i, row_data in enumerate(display_data):
            real_index = i if not self.paginated else (self.current_page - 1) * self.rows_per_page + i
            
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
            text="Aucune donnée à afficher",
            font_size=dp(16),
            color=(0.6, 0.6, 0.6, 1)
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
            try:
                callback(row_data, row_index)
            except Exception as e:
                print(f"Error in action callback '{action.get('name', '')}': {e}")
        self.dispatch('on_row_action', action.get('name', ''), row_data, row_index)
    
    def _on_header_click(self, column_key):
        """Gère le clic sur l'en-tête pour le tri"""
        if self.sortable:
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
        
        # Désélectionner l'ancienne ligne
        if self.selected_row >= 0:
            try:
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
                pass

        # Sélectionner la nouvelle ligne
        self.selected_row = row_index
        
        if self.paginated:
            grid_index = row_index - (self.current_page - 1) * self.rows_per_page
        else:
            grid_index = row_index
        
        try:
            if 0 <= grid_index < len(content_grid.children):
                new_row = content_grid.children[-(grid_index + 1)]
                new_row.selected = True
                self.dispatch("on_row_select", row_index, self._filtered_data[row_index])
        except IndexError:
            pass

    def sort_by_column(self, column_key, reverse=False):
        """Trie les données par colonne"""
        if not self._filtered_data:
            return

        try:
            sorted_data = sorted(
                self._filtered_data,
                key=lambda x: x.get(column_key, ""),
                reverse=reverse
            )
            self._filtered_data = sorted_data
            self._sort_column = column_key
            self._sort_reverse = reverse
        except (TypeError, KeyError) as e:
            print(f"Warning: Sort error for column '{column_key}': {e}")
    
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
        
        # Info sur les lignes
        if self.paginated:
            start = (self.current_page - 1) * self.rows_per_page + 1
            end = min(self.current_page * self.rows_per_page, len(self._filtered_data))
            total = len(self._filtered_data)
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
        
        # Pagination
        if self.paginated and self._filtered_data:
            total_pages = self._get_total_pages()
            
            prev_btn = PaginationButton(
                text='‹',
                font_size=dp(20),
                disabled=self.current_page <= 1
            )
            prev_btn.bind(on_release=lambda x: self._change_page(self.current_page - 1))
            footer_container.add_widget(prev_btn)
            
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
            self.selected_row = -1
            self.dispatch("on_page_change", page)

    # API publique
    
    def add_row(self, row_data):
        """Ajoute une ligne au tableau"""
        data_copy = list(self.data)
        data_copy.append(row_data)
        self.data = data_copy

    def remove_row(self, index):
        """Supprime une ligne du tableau"""
        if 0 <= index < len(self.data):
            data_copy = list(self.data)
            data_copy.pop(index)
            self.data = data_copy

    def update_row(self, index, row_data):
        """Met à jour une ligne du tableau"""
        if 0 <= index < len(self.data):
            data_copy = list(self.data)
            data_copy[index] = row_data
            self.data = data_copy

    def get_selected_data(self):
        """Retourne les données de la ligne sélectionnée"""
        if 0 <= self.selected_row < len(self._filtered_data):
            return self._filtered_data[self.selected_row]
        return None

    def clear_selection(self):
        """Efface la sélection"""
        if self.selected_row >= 0:
            content_grid = self.ids.content_grid
            if content_grid.children and self.selected_row < len(content_grid.children):
                try:
                    row = content_grid.children[-(self.selected_row + 1)]
                    row.selected = False
                except IndexError:
                    pass
            self.selected_row = -1
    
    def search(self, query):
        """Lance une recherche"""
        self.search_query = query
    
    def clear_search(self):
        """Efface la recherche"""
        self.search_query = ''
    
    def _smart_export_csv(self):
        """Export CSV intelligent : sélection si présente, sinon tout"""
        if self.multi_select and self.selected_rows:
            # Exporter la sélection
            from datetime import datetime
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"selection_{timestamp}.csv"
            filepath = Path('exports') / filename
            return self.export_selected_to_csv(filepath)
        else:
            # Exporter tout
            return self.auto_export_csv()
    
    def _smart_export_json(self):
        """Export JSON intelligent : sélection si présente, sinon tout"""
        if self.multi_select and self.selected_rows:
            # Exporter la sélection
            from datetime import datetime
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"selection_{timestamp}.json"
            filepath = Path('exports') / filename
            return self.export_selected_to_json(filepath)
        else:
            # Exporter tout
            return self.auto_export_json()
    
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

    # Événements
    def on_row_select(self, *args):
        """Événement: sélection d'une ligne (row_index, row_data)"""
        pass

    def on_column_sort(self, *args):
        """Événement: tri d'une colonne (column_key)"""
        pass
    
    def on_page_change(self, *args):
        """Événement: changement de page (page)"""
        pass
    
    def on_search(self, *args):
        """Événement: recherche (query)"""
        pass
    
    def on_multi_select(self, *args):
        """Événement: multi-sélection (selected_rows)"""
        pass
    
    def on_row_action(self, *args):
        """Événement: action sur une ligne (action_name, row_data, row_index)"""
        pass


Builder.load_string(KV)
