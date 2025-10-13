"""
Démo interactive du système d'icônes KivyUI
Affiche toutes les fonctionnalités des icônes Lucide
"""

import sys
from pathlib import Path

# Ajouter le dossier parent au PYTHONPATH
sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.icons import Icon, IconFont
from kivyui.widgets import UButton, UTabs, UCard, UTextInput
from kivyui.widgets import (
    create_success_alert,
    create_error_alert,
    create_warning_alert,
    create_info_alert,
)


class IconsDemoApp(App):
    def build(self):
        # Charger les icônes
        IconFont.load()

        main_layout = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(20))

        # Header
        header = BoxLayout(size_hint_y=None, height=dp(80), spacing=dp(20))

        header.add_widget(
            Label(
                text="🎨 KivyUI Icons Demo",
                size_hint_y=None,
                height=dp(50),
                font_size="28sp",
                bold=True,
            )
        )

        # Info
        info_box = BoxLayout(orientation="vertical", size_hint_x=0.3)
        info_box.add_widget(
            Label(
                text=f"{IconFont.count()} icônes disponibles",
                size_hint_y=None,
                height=dp(30),
                font_size="14sp",
                color=(0.7, 0.7, 0.7, 1),
            )
        )
        info_box.add_widget(
            Label(
                text="Lucide Icons",
                size_hint_y=None,
                height=dp(20),
                font_size="12sp",
                color=(0.5, 0.5, 0.5, 1),
            )
        )
        header.add_widget(info_box)

        main_layout.add_widget(header)

        # Tabs pour différentes sections
        tabs = UTabs(variant="pill", color="blue")

        # Tab 1: Galerie d'icônes
        tabs.add_tab("gallery", "Galerie", self.create_gallery_tab(), icon="grid")

        # Tab 2: Widgets
        tabs.add_tab("widgets", "Widgets", self.create_widgets_tab(), icon="layout")

        # Tab 3: Recherche
        tabs.add_tab("search", "Recherche", self.create_search_tab(), icon="search")

        # Tab 4: Exemples
        tabs.add_widget(self.create_examples_tab(), icon="code")

        main_layout.add_widget(tabs)

        return main_layout

    def create_gallery_tab(self):
        """Tab avec galerie d'icônes"""
        layout = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(15))

        layout.add_widget(
            Label(
                text="Galerie d'icônes populaires",
                size_hint_y=None,
                height=dp(30),
                font_size="18sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        # ScrollView pour la grille
        scroll = ScrollView()

        grid = GridLayout(cols=10, spacing=dp(15), size_hint_y=None)
        grid.bind(minimum_height=grid.setter("height"))

        # Icônes populaires
        popular_icons = [
            "home",
            "user",
            "users",
            "settings",
            "search",
            "filter",
            "bell",
            "mail",
            "message-circle",
            "phone",
            "send",
            "heart",
            "star",
            "bookmark",
            "share",
            "thumbs-up",
            "check",
            "x",
            "plus",
            "minus",
            "edit",
            "trash",
            "save",
            "download",
            "upload",
            "copy",
            "clipboard",
            "eye",
            "eye-off",
            "lock",
            "unlock",
            "key",
            "calendar",
            "clock",
            "map",
            "map-pin",
            "globe",
            "image",
            "file",
            "folder",
            "camera",
            "video",
            "play",
            "pause",
            "skip-back",
            "skip-forward",
            "volume",
            "arrow-left",
            "arrow-right",
            "arrow-up",
            "arrow-down",
            "chevron-left",
            "chevron-right",
            "chevron-up",
            "chevron-down",
            "menu",
            "more-horizontal",
            "more-vertical",
            "maximize",
            "minimize",
        ]

        for icon_name in popular_icons:
            container = BoxLayout(
                orientation="vertical", spacing=dp(5), size_hint_y=None, height=dp(70)
            )

            # Icône
            icon = Icon(icon_name, size=32, color=(1, 1, 1, 1))
            container.add_widget(icon)

            # Nom
            container.add_widget(
                Label(
                    text=icon_name,
                    size_hint_y=None,
                    height=dp(20),
                    font_size="9sp",
                    color=(0.6, 0.6, 0.6, 1),
                )
            )

            grid.add_widget(container)

        scroll.add_widget(grid)
        layout.add_widget(scroll)

        return layout

    def create_widgets_tab(self):
        """Tab avec exemples de widgets"""
        scroll = ScrollView()
        layout = BoxLayout(
            orientation="vertical", padding=dp(20), spacing=dp(20), size_hint_y=None
        )
        layout.bind(minimum_height=layout.setter("height"))

        # UButton
        layout.add_widget(
            Label(
                text="UButton avec icônes",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))
        buttons.add_widget(UButton(text="Save", icon="save", color="green"))
        buttons.add_widget(UButton(text="Edit", icon="edit", color="blue"))
        buttons.add_widget(UButton(text="Delete", icon="trash", color="red"))
        layout.add_widget(buttons)

        # Icon-only buttons
        icon_buttons = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))
        for icon_name in ["home", "user", "settings", "search", "bell", "mail"]:
            icon_buttons.add_widget(
                UButton(
                    icon=icon_name,
                    color="purple",
                    variant="ghost",
                    size_hint_x=None,
                    width=dp(50),
                )
            )
        layout.add_widget(icon_buttons)

        # UAlert
        layout.add_widget(
            Label(
                text="UAlert avec icônes automatiques",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        layout.add_widget(
            create_success_alert(
                title="Succès",
                description="Icône check-circle automatique",
                closable=False,
            )
        )

        layout.add_widget(
            create_info_alert(
                title="Information",
                description="Icône info automatique",
                closable=False,
            )
        )

        layout.add_widget(
            create_warning_alert(
                title="Attention",
                description="Icône alert-triangle automatique",
                closable=False,
            )
        )

        layout.add_widget(
            create_error_alert(
                title="Erreur", description="Icône x-circle automatique", closable=False
            )
        )

        scroll.add_widget(layout)
        return scroll

    def create_search_tab(self):
        """Tab avec recherche d'icônes"""
        layout = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(15))

        layout.add_widget(
            Label(
                text="Rechercher des icônes",
                size_hint_y=None,
                height=dp(30),
                font_size="18sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        # Champ de recherche
        search_input = UTextInput(
            hint_text="Tapez pour rechercher (ex: user, arrow, mail)...",
            color="blue",
            size_hint_y=None,
            height=dp(50),
        )
        layout.add_widget(search_input)

        # Résultats
        self.search_results_label = Label(
            text="",
            size_hint_y=None,
            height=dp(30),
            font_size="14sp",
            color=(0.7, 0.7, 0.7, 1),
        )
        layout.add_widget(self.search_results_label)

        # Grille de résultats
        scroll = ScrollView()
        self.search_grid = GridLayout(cols=8, spacing=dp(15), size_hint_y=None)
        self.search_grid.bind(minimum_height=self.search_grid.setter("height"))
        scroll.add_widget(self.search_grid)
        layout.add_widget(scroll)

        # Bind search
        search_input.bind(text=self.on_search)

        # Afficher quelques icônes par défaut
        self.display_search_results(["home", "user", "settings", "search"])

        return layout

    def on_search(self, instance, value):
        """Recherche d'icônes"""
        if not value or len(value) < 2:
            self.search_results_label.text = ""
            self.display_search_results([])
            return

        results = IconFont.search(value)
        self.search_results_label.text = f"{len(results)} résultat(s) trouvé(s)"
        self.display_search_results(results[:40])  # Limiter à 40 résultats

    def display_search_results(self, icon_names):
        """Affiche les résultats de recherche"""
        self.search_grid.clear_widgets()

        for icon_name in icon_names:
            container = BoxLayout(
                orientation="vertical", spacing=dp(5), size_hint_y=None, height=dp(70)
            )

            icon = Icon(icon_name, size=32, color=(1, 1, 1, 1))
            container.add_widget(icon)

            container.add_widget(
                Label(
                    text=icon_name,
                    size_hint_y=None,
                    height=dp(20),
                    font_size="9sp",
                    color=(0.6, 0.6, 0.6, 1),
                )
            )

            self.search_grid.add_widget(container)

    def create_examples_tab(self):
        """Tab avec exemples de code"""
        scroll = ScrollView()
        layout = BoxLayout(
            orientation="vertical", padding=dp(20), spacing=dp(20), size_hint_y=None
        )
        layout.bind(minimum_height=layout.setter("height"))

        examples = [
            ("Widget Icon", "Icon('home', size=32, color=(1,1,1,1))"),
            ("Helper function", "icon('user')"),
            ("UButton", "UButton(text='Save', icon='save', color='green')"),
            ("UTabs", "tabs.add_tab('home', 'Home', content, icon='home')"),
            ("UAlert", "create_success_alert(title='Succès', description='...')"),
            ("Recherche", "IconFont.search('user')"),
            ("Liste", "IconFont.list_icons()"),
        ]

        for title, code in examples:
            card = UCard(variant="elevated", color="stone")
            card_content = BoxLayout(
                orientation="vertical", padding=dp(15), spacing=dp(10)
            )

            card_content.add_widget(
                Label(
                    text=title,
                    size_hint_y=None,
                    height=dp(25),
                    font_size="14sp",
                    bold=True,
                    color=(1, 1, 1, 1),
                )
            )

            card_content.add_widget(
                Label(
                    text=code,
                    size_hint_y=None,
                    height=dp(40),
                    font_size="11sp",
                    color=(0.7, 0.7, 0.7, 1),
                    font_name="RobotoMono-Regular",
                )
            )

            card.add_widget(card_content)
            layout.add_widget(card)

        scroll.add_widget(layout)
        return scroll


if __name__ == "__main__":
    IconsDemoApp().run()
