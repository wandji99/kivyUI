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

    # Loading overlay
    FloatLayout:
        id: loading_overlay
        size_hint_y: None
        height: 0
        opacity: 0
        canvas.before:
            Color:
                rgba: 0, 0, 0, 0.5
            Rectangle:
                size: self.size
                pos: self.pos
        Label:
            text: 'Chargement...'
            font_size: dp(16)
            color: 1, 1, 1, 1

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

    # Pagination
    BoxLayout:
        id: pagination_container
        size_hint_y: None
        height: 0
        opacity: 0
        padding: [dp(20), dp(10)]
        spacing: dp(10)
        canvas.before:
            Color:
                rgba: rgba('#1e293b')
            Rectangle:
                size: self.size
                pos: self.pos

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

<PaginationButton>:
    size_hint: None, None
    size: dp(36), dp(36)
    canvas.before:
        Color:
            rgba: root.bg_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [dp(6)]
"""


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
    cell_color = ListProperty([0.2, 0.32, 0.33, 1])  # #334155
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
        anim = Animation(cell_color=[0.25, 0.37, 0.38, 1], duration=0.15)
        anim.start(self)
        Window.set_system_cursor('hand')

    def on_leave(self, *args):
        """Fin effet hover"""
        anim = Animation(cell_color=[0.2, 0.32, 0.33, 1], duration=0.15)
        anim.start(self)
        Window.set_system_cursor('arrow')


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
        """Met à jour la couleur selon l'état avec animation"""
        target_color = None
        
        if self.selected:
            target_color = [0.12, 0.25, 0.69, 1]  # #1e40af
        elif self.hovered:
            target_color = [0.1, 0.13, 0.2, 1]
        elif self.is_striped:
            target_color = [0.06, 0.09, 0.16, 0.7]
        else:
            target_color = [0.06, 0.09, 0.16, 1]  # #0f172a
        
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
    
    bg_color = ListProperty([0.2, 0.32, 0.33, 1])
    is_active = BooleanProperty(False)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(is_active=self._update_color)
        self._update_color()
    
    def _update_color(self, *args):
        if self.is_active:
            self.bg_color = [0.12, 0.25, 0.69, 1]  # Bleu actif
        else:
            self.bg_color = [0.2, 0.32, 0.33, 1]  # Gris normal
    
    def on_enter(self, *args):
        if not self.is_active:
            anim = Animation(bg_color=[0.25, 0.37, 0.38, 1], duration=0.15)
            anim.start(self)
        Window.set_system_cursor('hand')
    
    def on_leave(self, *args):
        if not self.is_active:
            anim = Animation(bg_color=[0.2, 0.32, 0.33, 1], duration=0.15)
            anim.start(self)
        Window.set_system_cursor('arrow')


class UDataTable(BoxLayout):
    """
    Widget DataTable moderne pour Kivy

    Propriétés:
    - columns: Liste des colonnes [{'key': 'name', 'title': 'Nom', 'width': 150}]
    - data: Liste des données [{'name': 'John', 'age': 30}]
    - selectable: Permet la sélection de lignes
    - sortable: Permet le tri des colonnes
    - striped: Lignes alternées
    - paginated: Active la pagination
    - rows_per_page: Nombre de lignes par page
    - loading: État de chargement
    """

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

    # Événements
    __events__ = ("on_row_select", "on_column_sort", "on_page_change")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Clock.schedule_once(self._build_table, 0)
        self.bind(columns=self._rebuild_table)
        self.bind(data=self._rebuild_table)
        self.bind(paginated=self._rebuild_table)
        self.bind(current_page=self._rebuild_table)
        self.bind(loading=self._toggle_loading)

    def _build_table(self, *args):
        """Construit le tableau"""
        self._build_header()
        self._build_content()
        self._build_pagination()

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

        header_container.add_widget(header)

    def _build_content(self):
        """Construit le contenu du tableau"""
        content_grid = self.ids.content_grid
        content_grid.clear_widgets()

        if not self.data or not self.columns:
            self._show_empty_state()
            return

        # Déterminer les données à afficher (avec pagination)
        display_data = self._get_page_data()

        for i, row_data in enumerate(display_data):
            # Index réel dans les données complètes
            real_index = i if not self.paginated else (self.current_page - 1) * self.rows_per_page + i
            
            row = DataTableRow(
                row_data=row_data,
                table=self,
                row_index=real_index,
                is_striped=(self.striped and i % 2 == 1),
            )

            for col in self.columns:
                key = col["key"]
                value = str(row_data.get(key, ""))

                cell = DataTableCell(
                    text=value,
                    align=col.get("align", "left"),
                    column_width=dp(col.get("width", 120)),
                )

                row.add_widget(cell)

            content_grid.add_widget(row)
    
    def _get_page_data(self):
        """Retourne les données de la page courante"""
        if not self.paginated:
            return self.data
        
        start = (self.current_page - 1) * self.rows_per_page
        end = start + self.rows_per_page
        return self.data[start:end]
    
    def _get_total_pages(self):
        """Retourne le nombre total de pages"""
        if not self.paginated or not self.data:
            return 1
        return max(1, (len(self.data) + self.rows_per_page - 1) // self.rows_per_page)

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
        if not self.data:
            return

        try:
            # Créer une copie pour trigger le binding
            sorted_data = sorted(
                self.data, key=lambda x: x.get(column_key, ""), reverse=reverse
            )
            self.data = sorted_data
            self._sort_column = column_key
            self._sort_reverse = reverse
        except (TypeError, KeyError):
            pass  # Ignore les erreurs de tri
    
    def _build_pagination(self):
        """Construit les contrôles de pagination"""
        pagination_container = self.ids.pagination_container
        pagination_container.clear_widgets()
        
        if not self.paginated or not self.data:
            pagination_container.height = 0
            pagination_container.opacity = 0
            return
        
        pagination_container.height = dp(50)
        pagination_container.opacity = 1
        
        total_pages = self._get_total_pages()
        
        # Info sur les lignes affichées
        start = (self.current_page - 1) * self.rows_per_page + 1
        end = min(self.current_page * self.rows_per_page, len(self.data))
        
        info_label = Label(
            text=f'{start}-{end} sur {len(self.data)}',
            size_hint_x=None,
            width=dp(120),
            color=(0.7, 0.7, 0.7, 1),
            font_size=dp(14)
        )
        pagination_container.add_widget(info_label)
        
        # Spacer
        pagination_container.add_widget(BoxLayout())
        
        # Bouton précédent
        prev_btn = PaginationButton(
            text='‹',
            font_size=dp(20),
            disabled=self.current_page <= 1
        )
        prev_btn.bind(on_release=lambda x: self._change_page(self.current_page - 1))
        pagination_container.add_widget(prev_btn)
        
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
            pagination_container.add_widget(page_btn)
        
        # Bouton suivant
        next_btn = PaginationButton(
            text='›',
            font_size=dp(20),
            disabled=self.current_page >= total_pages
        )
        next_btn.bind(on_release=lambda x: self._change_page(self.current_page + 1))
        pagination_container.add_widget(next_btn)
    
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

    # Événements
    def on_row_select(self, row_index, row_data):
        """Événement déclenché lors de la sélection d'une ligne"""
        pass

    def on_column_sort(self, column_key):
        """Événement déclenché lors du clic sur un en-tête"""
        pass
    
    def on_page_change(self, page):
        """Événement déclenché lors du changement de page"""
        pass


Builder.load_string(KV)
