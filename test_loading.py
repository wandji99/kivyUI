"""
Test du ULoading - Widget de chargement moderne
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label

from kivyui.widgets.uloading import ULoading


class TestLoadingApp(App):
    def build(self):
        # Container principal
        main_layout = BoxLayout(orientation="vertical", padding=20, spacing=20)

        # Titre
        title = Label(
            text="ULoading - Tests",
            size_hint_y=None,
            height=40,
            font_size=20,
            bold=True,
        )
        main_layout.add_widget(title)

        # ScrollView pour les loadings
        scroll = ScrollView()
        content = BoxLayout(
            orientation="vertical", spacing=30, size_hint_y=None, padding=[10, 10]
        )
        content.bind(minimum_height=content.setter("height"))

        # Section: Variants
        content.add_widget(self._create_section_title("1. Variants"))

        # Spinner
        # section = BoxLayout(orientation="vertical", size_hint_y=None, height=120, spacing=10)
        # section.add_widget(Label(text="Spinner (défaut)", size_hint_y=None, height=20))
        # section.add_widget(
        #     ULoading(variant="spinner", text="Chargement...", color="blue")
        # )
        # content.add_widget(section)

        # Dots
        # section = BoxLayout(orientation="vertical", size_hint_y=None, height=120, spacing=10)
        # section.add_widget(Label(text="Dots", size_hint_y=None, height=20))
        # section.add_widget(
        #     ULoading(variant="dots", text="Veuillez patienter...", color="purple")
        # )
        # content.add_widget(section)

        # Bar
        section = BoxLayout(orientation="vertical", size_hint_y=None, height=120, spacing=10)
        section.add_widget(Label(text="Bar", size_hint_y=None, height=20))
        section.add_widget(
            ULoading(variant="bar", text="Chargement des données...", color="green")
        )
        content.add_widget(section)

        # Section: Tailles
        # content.add_widget(self._create_section_title("2. Tailles"))

        # sizes_layout = BoxLayout(orientation="horizontal", size_hint_y=None, height=150, spacing=20)

        # for size in ["xs", "sm", "md", "lg", "xl"]:
        #     size_box = BoxLayout(orientation="vertical", spacing=10)
        #     size_box.add_widget(
        #         Label(text=size.upper(), size_hint_y=None, height=20)
        #     )
        #     size_box.add_widget(
        #         ULoading(size_variant=size, show_text=False, color="blue")
        #     )
        #     sizes_layout.add_widget(size_box)

        # content.add_widget(sizes_layout)

        # Section: Couleurs
        # content.add_widget(self._create_section_title("3. Couleurs"))

        # colors_layout = BoxLayout(orientation="horizontal", size_hint_y=None, height=150, spacing=20)

        # for color in ["blue", "green", "red", "purple", "orange"]:
        #     color_box = BoxLayout(orientation="vertical", spacing=10)
        #     color_box.add_widget(
        #         Label(text=color.capitalize(), size_hint_y=None, height=20)
        #     )
        #     color_box.add_widget(
        #         ULoading(color=color, show_text=False)
        #     )
        #     colors_layout.add_widget(color_box)

        # content.add_widget(colors_layout)

        # Section: Avec/Sans Texte
        content.add_widget(self._create_section_title("4. Avec/Sans Texte"))

        text_layout = BoxLayout(orientation="horizontal", size_hint_y=None, height=150, spacing=40)

        # Avec texte
        with_text = BoxLayout(orientation="vertical", spacing=10)
        with_text.add_widget(Label(text="Avec texte", size_hint_y=None, height=20))
        with_text.add_widget(
            ULoading(text="Chargement en cours...", color="blue")
        )
        text_layout.add_widget(with_text)

        # Sans texte
        without_text = BoxLayout(orientation="vertical", spacing=10)
        without_text.add_widget(Label(text="Sans texte", size_hint_y=None, height=20))
        without_text.add_widget(
            ULoading(show_text=False, color="blue")
        )
        text_layout.add_widget(without_text)

        content.add_widget(text_layout)

        # Section: Cas d'usage
        content.add_widget(self._create_section_title("5. Cas d'Usage"))

        # Chargement de page
        section = BoxLayout(orientation="vertical", size_hint_y=None, height=120, spacing=10)
        section.add_widget(Label(text="Chargement de page", size_hint_y=None, height=20))
        section.add_widget(
            ULoading(
                variant="spinner",
                text="Chargement de la page...",
                size_variant="lg",
                color="blue",
            )
        )
        content.add_widget(section)

        # Upload
        section = BoxLayout(orientation="vertical", size_hint_y=None, height=120, spacing=10)
        section.add_widget(Label(text="Upload de fichier", size_hint_y=None, height=20))
        section.add_widget(
            ULoading(
                variant="bar", text="Upload en cours...", color="green"
            )
        )
        content.add_widget(section)

        # Traitement
        section = BoxLayout(orientation="vertical", size_hint_y=None, height=120, spacing=10)
        section.add_widget(Label(text="Traitement", size_hint_y=None, height=20))
        section.add_widget(
            ULoading(variant="dots", text="Traitement...", color="purple")
        )
        content.add_widget(section)

        # Loading inline (petit)
        section = BoxLayout(orientation="vertical", size_hint_y=None, height=120, spacing=10)
        section.add_widget(Label(text="Loading inline", size_hint_y=None, height=20))
        inline_box = BoxLayout(orientation="horizontal", spacing=10, size_hint_y=None, height=40)
        inline_box.add_widget(Label(text="Chargement", size_hint_x=None, width=100))
        inline_box.add_widget(
            ULoading(size_variant="xs", show_text=False, color="gray")
        )
        section.add_widget(inline_box)
        content.add_widget(section)

        scroll.add_widget(content)
        main_layout.add_widget(scroll)

        return main_layout

    def _create_section_title(self, text):
        """Crée un titre de section"""
        return Label(
            text=text,
            size_hint_y=None,
            height=30,
            font_size=16,
            bold=True,
            color=[0.3, 0.6, 1, 1],
        )


if __name__ == "__main__":
    TestLoadingApp().run()
