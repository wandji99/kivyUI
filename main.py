from kivy.app import App
from kivy.clock import Clock
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp

from kivyui.widgets import *
from kivyui.widgets.udatepicker_v2 import UDatePickerV2
from datetime import datetime, timedelta

# Interface KV pour la démo complète
KV_STRING = """
#:import Window kivy.core.window.Window

<DemoSection@BoxLayout>:
    orientation: 'vertical'
    spacing: 15
    size_hint_y: None
    height: self.minimum_height
    padding: [20, 15, 20, 15]
    canvas.before:
        Color:
            rgba: 0.15, 0.15, 0.15, 1
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [12]

<SectionTitle@Label>:
    size_hint_y: None
    height: 40
    font_size: '24sp'
    bold: True
    color: 1, 1, 1, 1
    text_size: self.width, None
    halign: 'left'
    valign: 'middle'

<SectionSubtitle@Label>:
    size_hint_y: None
    height: 30
    font_size: '16sp'
    bold: True
    color: 0.8, 0.8, 0.8, 1
    text_size: self.width, None
    halign: 'left'
    valign: 'middle'

<DemoLabel@Label>:
    size_hint_y: None
    height: self.texture_size[1] + 10
    font_size: '14sp'
    color: 0.9, 0.9, 0.9, 1
    text_size: self.width, None
    halign: 'left'
    valign: 'top'

BoxLayout:
    orientation: 'vertical'
    canvas.before:
        Color:
            rgba: 0.05, 0.05, 0.05, 1
        Rectangle:
            size: self.size
            pos: self.pos

    # Header
    BoxLayout:
        size_hint_y: None
        height: 80
        padding: [30, 20, 30, 20]
        canvas.before:
            Color:
                rgba: 0.1, 0.1, 0.1, 1
            Rectangle:
                size: self.size
                pos: self.pos

        Label:
            text: '🎨 KivyUI - Démo Interactive'
            font_size: '28sp'
            bold: True
            color: 1, 1, 1, 1
            halign: 'left'
            valign: 'middle'
            text_size: self.width, None

        UButton:
            text: 'GitHub'
            color: 'blue'
            variant: 'outline'
            size_hint_x: None
            width: 120
            trailing_icon: 'external-link'
            size_variant: 'md'

    # Content avec ScrollView
    ScrollView:
        do_scroll_x: False
        bar_width: 10
        bar_color: 0.3, 0.3, 0.3, 1
        bar_inactive_color: 0.2, 0.2, 0.2, 1

        BoxLayout:
            id: main_content
            orientation: 'vertical'
            padding: [30, 20, 30, 20]
            spacing: 30
            size_hint_y: None
            height: self.minimum_height
"""


class KivyUIDemo(App):
    def build(self):
        self.root = Builder.load_string(KV_STRING)
        self.main_content = self.root.ids.main_content

        # Construire toutes les sections de démo
        self.build_intro_section()
        self.build_buttons_section()
        self.build_buttons_v2_section()  # Nouvelles fonctionnalités V2
        self.build_cards_section()
        self.build_inputs_section()
        self.build_toggles_section()
        self.build_checkboxes_section()
        self.build_sliders_section()
        self.build_selects_section()
        self.build_badges_section()
        self.build_alerts_section()
        self.build_modals_section()
        self.build_tabs_section()
        self.build_datatable_section()
        self.build_popover_section()
        self.build_datepicker_section()
        self.build_card_section()
        self.build_toast_section()
        self.build_slideover_section()

        return self.root

    def build_popover_section(self):
        """Section for UPopover"""
        section = self.create_section()
        section.add_widget(self.create_title("UPopover - Popovers modernes"))

        section.add_widget(
            self.create_subtitle("Cliquez pour ouvrir un popover avec flèche")
        )

        # Ligne 1: Modes de base
        modes_box = BoxLayout(size_hint_y=None, height=50, spacing=10)

        for mode in ["top", "bottom", "left", "right"]:
            btn = UButton(
                text=mode.capitalize(),
                color="blue",
                variant="outline",
                size_hint_x=None,
                width=110,
            )

            popover = UPopover(
                trigger=btn,
                mode=mode,
                arrow=True,
                color="blue",
                variant="elevated",
                card_size=(dp(220), dp(120)),
            )

            content = BoxLayout(orientation="vertical", spacing=dp(8))
            content.add_widget(
                Label(
                    text=f"Popover en mode {mode}",
                    color=(1, 1, 1, 1),
                    size_hint_y=None,
                    height=dp(30),
                )
            )
            content.add_widget(
                Label(
                    text="Avec fallback automatique",
                    color=(0.8, 0.8, 0.8, 1),
                    font_size="12sp",
                    size_hint_y=None,
                    height=dp(25),
                )
            )

            close_btn = UButton(
                text="Fermer",
                color="blue",
                variant="ghost",
                size_hint_y=None,
                height=dp(35),
            )
            close_btn.bind(on_release=popover.dismiss)
            content.add_widget(close_btn)

            popover.body.add_widget(content)
            # Use lambda to capture popover in closure
            btn.bind(on_release=lambda instance, p=popover: p.open())

            modes_box.add_widget(btn)

        section.add_widget(modes_box)

        # Ligne 2: Différents styles
        section.add_widget(self.create_subtitle("Styles et couleurs"))

        styles_box = BoxLayout(size_hint_y=None, height=50, spacing=10)

        styles = [
            ("green", "solid"),
            ("purple", "soft"),
            ("orange", "outline"),
        ]

        for color, variant in styles:
            btn = UButton(
                text=f"{color}\n{variant}",
                color=color,
                variant=variant,
                size_hint_x=None,
                width=110,
                size_variant='sm'
            )

            popover = UPopover(
                trigger=btn,
                mode="top",
                arrow=True,
                color=color,
                variant=variant,
                card_size=(dp(200), dp(100)),
            )

            content = BoxLayout(orientation="vertical", spacing=dp(8))
            content.add_widget(
                Label(
                    text=f"Style {variant}",
                    color=(1, 1, 1, 1),
                    size_hint_y=None,
                    height=dp(30),
                )
            )

            close_btn = UButton(
                text="OK", color=color, variant="ghost", size_hint_y=None, height=dp(35)
            )
            close_btn.bind(on_release=popover.dismiss)
            content.add_widget(close_btn)

            popover.body.add_widget(content)
            # Use lambda to capture popover in closure
            btn.bind(on_release=lambda instance, p=popover: p.open())

            styles_box.add_widget(btn)

        # Bouton sans flèche
        btn_no_arrow = UButton(
            text="Sans flèche",
            color="stone",
            variant="outline",
            size_hint_x=None,
            width=110,
        )

        popover_no_arrow = UPopover(
            trigger=btn_no_arrow,
            mode="top",
            arrow=False,
            color="stone",
            variant="elevated",
            card_size=(dp(180), dp(80)),
        )

        content_no_arrow = BoxLayout(orientation="vertical", spacing=dp(8))
        content_no_arrow.add_widget(
            Label(
                text="Sans flèche",
                color=(1, 1, 1, 1),
                size_hint_y=None,
                height=dp(30),
            )
        )
        close_btn_no_arrow = UButton(
            text="Fermer", color="stone", size_hint_y=None, height=dp(35)
        )
        close_btn_no_arrow.bind(on_release=popover_no_arrow.dismiss)
        content_no_arrow.add_widget(close_btn_no_arrow)

        popover_no_arrow.body.add_widget(content_no_arrow)
        btn_no_arrow.bind(on_release=popover_no_arrow.open)

        styles_box.add_widget(btn_no_arrow)

        section.add_widget(styles_box)

        self.main_content.add_widget(section)

    def build_datepicker_section(self):
        """Section for UDatePicker V2"""
        section = self.create_section()
        section.add_widget(self.create_title("UDatePicker V2 - Sélecteur de dates moderne"))

        section.add_widget(
            self.create_subtitle("Inspiré de NuxtUI Calendar avec mode single et range")
        )

        # Row 1: Single date selection
        row1 = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(10))

        # Simple date picker
        picker_simple = UDatePickerV2(
            color="primary",
            mode="single",
            placeholder="Sélectionner une date",
        )
        
        def on_date_select(instance, selected_date):
            print(f"Date sélectionnée: {selected_date}")
        
        picker_simple.bind(on_date_select=on_date_select)
        row1.add_widget(picker_simple)

        # With different color
        picker_blue = UDatePickerV2(
            color="blue",
            mode="single",
            placeholder="Date (bleu)",
        )
        picker_blue.bind(on_date_select=on_date_select)
        row1.add_widget(picker_blue)

        section.add_widget(row1)

        # Row 2: Range selection
        section.add_widget(self.create_subtitle("Sélection de plage"))

        row2 = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(10))

        picker_range = UDatePickerV2(
            color="green",
            mode="range",
            placeholder="Sélectionner une plage",
        )
        
        def on_range_select(instance, start_date, end_date):
            days = (end_date - start_date).days + 1
            print(f"Plage: {start_date} à {end_date} ({days} jours)")
        
        picker_range.bind(on_range_select=on_range_select)
        row2.add_widget(picker_range)

        # Range with different color
        picker_range_purple = UDatePickerV2(
            color="purple",
            mode="range",
            placeholder="Plage (violet)",
        )
        picker_range_purple.bind(on_range_select=on_range_select)
        row2.add_widget(picker_range_purple)

        section.add_widget(row2)

        # Row 3: With constraints
        section.add_widget(self.create_subtitle("Avec contraintes min/max"))

        row3 = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(10))

        today = datetime.now()
        min_date = today - timedelta(days=7)
        max_date = today + timedelta(days=30)

        picker_constrained = UDatePickerV2(
            color="orange",
            mode="single",
            placeholder="7 derniers jours à 30 prochains",
            min_date=min_date,
            max_date=max_date,
        )
        picker_constrained.bind(on_date_select=on_date_select)
        row3.add_widget(picker_constrained)

        # Future dates only
        picker_future = UDatePickerV2(
            color="cyan",
            mode="single",
            placeholder="Dates futures uniquement",
            min_date=today,
        )
        picker_future.bind(on_date_select=on_date_select)
        row3.add_widget(picker_future)

        section.add_widget(row3)

        self.main_content.add_widget(section)

    def build_card_section(self):
        """Section for UCard V2"""
        section = self.create_section()
        section.add_widget(self.create_title("UCard V2 - Cards modernes"))

        section.add_widget(
            self.create_subtitle("Système de couleurs V2, loading avec spinner, animations fluides")
        )

        # Row 1: Variants
        row1 = BoxLayout(size_hint_y=None, height=dp(180), spacing=dp(10))

        for variant in ["elevated", "outlined", "soft", "filled"]:
            card = UCard(
                color="primary",
                variant=variant,
                title=variant.capitalize(),
                description=f"Variant {variant}",
                icon="layers",
                size_hint_x=0.25,
            )
            row1.add_widget(card)

        section.add_widget(row1)

        # Row 2: Couleurs
        section.add_widget(self.create_subtitle("Différentes couleurs"))

        row2 = BoxLayout(size_hint_y=None, height=dp(180), spacing=dp(10))

        for color in ["blue", "green", "purple", "orange"]:
            card = UCard(
                color=color,
                variant="soft",
                title=color.capitalize(),
                description=f"Card {color}",
                icon="palette",
                badge=color.upper(),
                size_hint_x=0.25,
            )
            row2.add_widget(card)

        section.add_widget(row2)

        # Row 3: Interactive
        section.add_widget(self.create_subtitle("Interactivité"))

        row3 = BoxLayout(size_hint_y=None, height=dp(200), spacing=dp(10))

        # Clickable
        card_click = UCard(
            color="blue",
            variant="elevated",
            title="Clickable",
            description="Cliquez-moi !",
            icon="mouse-pointer",
            clickable=True,
            on_click=lambda card: print("Card clicked!"),
            size_hint_x=0.33,
        )
        row3.add_widget(card_click)

        # Selectable
        card_select = UCard(
            color="green",
            variant="outlined",
            title="Selectable",
            description="Sélectionnez-moi !",
            icon="square-check",
            selectable=True,
            on_select=lambda card, selected: print(f"Selected: {selected}"),
            size_hint_x=0.33,
        )
        row3.add_widget(card_select)

        # Loading
        self.card_loading = UCard(
            color="orange",
            variant="elevated",
            title="Loading",
            description="Avec spinner",
            icon="loader",
            loading=True,
            size_hint_x=0.33,
        )
        row3.add_widget(self.card_loading)

        section.add_widget(row3)

        # Toggle loading button
        toggle_btn = UButton(
            text="Toggle Loading",
            color="orange",
            variant="outline",
            size_hint_y=None,
            height=dp(40),
            on_release=lambda x: setattr(
                self.card_loading, "loading", not self.card_loading.loading
            ),
        )
        section.add_widget(toggle_btn)

        self.main_content.add_widget(section)

    def build_slideover_section(self):
        """Section for USlideover panels"""
        section = self.create_section()
        section.add_widget(self.create_title("USlideover - Panneaux latéraux"))

        section.add_widget(self.create_subtitle("Cliquez pour ouvrir un panneau"))

        buttons_box = BoxLayout(size_hint_y=None, height=50, spacing=10)

        for side in ["left", "right", "top", "bottom"]:
            btn = UButton(
                text=f"Depuis la {side.replace('right', 'droite').replace('left', 'gauche')}",
                color="purple",
                variant="outline",
                size_hint_x=None,
                width=150,
            )
            btn.bind(on_release=lambda x, s=side: self.open_slideover(s))
            buttons_box.add_widget(btn)

        section.add_widget(buttons_box)
        self.main_content.add_widget(section)

    def open_slideover(self, side):
        """Creates and opens a USlideover"""
        slideover = USlideover(
            side=side,
            title=f"Panneau latéral ({side})"
        )

        # Add content to body
        body_content = BoxLayout(orientation="vertical", spacing=dp(10), size_hint_y=None)
        body_content.bind(minimum_height=body_content.setter('height'))
        
        body_content.add_widget(
            Label(
                text="Vous pouvez placer n'importe quel widget ici.",
                color=(0.9, 0.9, 0.9, 1),
                size_hint_y=None,
                height=dp(40)
            )
        )
        body_content.add_widget(UTextInput(hint_text="Un champ de texte..."))
        slideover.body.add_widget(body_content)

        # Add footer buttons
        footer_content = BoxLayout(spacing=dp(10), size_hint_y=None, height=dp(50))
        footer_content.add_widget(UButton(text="Confirmer", color="green", size_variant='md'))
        footer_content.add_widget(
            UButton(
                text="Annuler",
                color="stone",
                variant="ghost",
                size_variant='md',
                on_release=slideover.dismiss,
            )
        )
        slideover.footer.add_widget(footer_content)

        slideover.open()

    def build_toast_section(self):
        """Section for UToast notifications"""
        section = self.create_section()
        section.add_widget(self.create_title("UToast - Notifications"))

        section.add_widget(
            self.create_subtitle("Cliquez pour déclencher une notification")
        )

        buttons_box = BoxLayout(size_hint_y=None, height=50, spacing=10)

        toast_types = {
            "Success": "green",
            "Info": "blue",
            "Warning": "orange",
            "Error": "red",
        }

        for text, color in toast_types.items():
            btn = UButton(
                text=text, color=color, variant="solid", size_hint_x=None, width=120
            )
            btn.bind(
                on_release=lambda x, t=text, c=color: toast(
                    f"This is a {t.lower()} message.", color=c
                )
            )
            buttons_box.add_widget(btn)

        section.add_widget(buttons_box)
        self.main_content.add_widget(section)

    def build_intro_section(self):
        """Section d'introduction"""
        section = self.create_section()

        title = Label(
            text="Bienvenue dans KivyUI",
            size_hint_y=None,
            height=50,
            font_size="28sp",
            bold=True,
            color=(1, 1, 1, 1),
        )
        section.add_widget(title)

        desc = Label(
            text="Une bibliothèque de widgets modernes pour Kivy, inspirée de NuxtUI.\n"
            "Explorez tous les composants disponibles ci-dessous.",
            size_hint_y=None,
            height=60,
            font_size="16sp",
            color=(0.8, 0.8, 0.8, 1),
            text_size=(None, None),
            halign="left",
        )
        section.add_widget(desc)

        self.main_content.add_widget(section)

    def build_buttons_section(self):
        """Section des boutons"""
        section = self.create_section()
        section.add_widget(self.create_title("UButton - Boutons"))

        # Variants
        section.add_widget(self.create_subtitle("Variants (5 types)"))
        variants_box = BoxLayout(size_hint_y=None, height=50, spacing=10)
        for variant in ["solid", "outline", "soft", "ghost", "link"]:
            btn = UButton(
                text=variant.capitalize(),
                color="blue",
                variant=variant,
                size_hint_x=None,
                width=120,
                size_variant='md',
                icon='check' if variant == 'solid' else ''
            )
            btn.bind(on_release=lambda x, v=variant: print(f"Clicked {v}"))
            variants_box.add_widget(btn)
        section.add_widget(variants_box)

        # Couleurs
        section.add_widget(self.create_subtitle("Couleurs"))
        colors_box = BoxLayout(size_hint_y=None, height=50, spacing=10)
        for color in ["green", "blue", "red", "purple", "orange"]:
            btn = UButton(
                text=color.capitalize(),
                color=color,
                size_hint_x=None,
                width=110,
                size_variant='md'
            )
            colors_box.add_widget(btn)
        section.add_widget(colors_box)

        self.main_content.add_widget(section)

    def build_buttons_v2_section(self):
        """Section des nouvelles fonctionnalités UButton V2"""
        section = self.create_section()
        section.add_widget(self.create_title("UButton V2 - Nouvelles fonctionnalités"))

        # Tailles
        section.add_widget(self.create_subtitle("Tailles (xs, sm, md, lg, xl)"))
        sizes_box = BoxLayout(size_hint_y=None, height=60, spacing=10)
        for size in ["xs", "sm", "md", "lg", "xl"]:
            btn = UButton(
                text=size.upper(),
                color="green",
                size_variant=size,
                icon='star',
                size_hint_x=None
            )
            sizes_box.add_widget(btn)
        section.add_widget(sizes_box)

        # Icônes
        section.add_widget(self.create_subtitle("Icônes (leading, trailing, both)"))
        icons_box = BoxLayout(size_hint_y=None, height=50, spacing=10)
        
        btn1 = UButton(
            text="Leading",
            icon="arrow-left",
            color="blue",
            variant="outline",
            size_variant="md",
            size_hint_x=None,
            width=130
        )
        icons_box.add_widget(btn1)
        
        btn2 = UButton(
            text="Trailing",
            trailing_icon="arrow-right",
            color="purple",
            variant="outline",
            size_variant="md",
            size_hint_x=None,
            width=130
        )
        icons_box.add_widget(btn2)
        
        btn3 = UButton(
            text="Both",
            icon="chevron-left",
            trailing_icon="chevron-right",
            color="orange",
            variant="soft",
            size_variant="md",
            size_hint_x=None,
            width=130
        )
        icons_box.add_widget(btn3)
        
        btn4 = UButton(
            icon="heart",
            square=True,
            color="red",
            size_variant="md",
            size_hint_x=None
        )
        icons_box.add_widget(btn4)
        
        section.add_widget(icons_box)

        # Loading state
        section.add_widget(self.create_subtitle("Loading State"))
        loading_box = BoxLayout(size_hint_y=None, height=50, spacing=10)
        
        self.demo_loading_btn = UButton(
            text="Click to Load",
            color="blue",
            size_variant="md",
            icon="download",
            size_hint_x=None,
            width=150
        )
        self.demo_loading_btn.bind(on_release=self.demo_loading)
        loading_box.add_widget(self.demo_loading_btn)
        
        btn_loading = UButton(
            text="Loading...",
            color="green",
            loading=True,
            size_variant="md",
            size_hint_x=None,
            width=150
        )
        loading_box.add_widget(btn_loading)
        
        section.add_widget(loading_box)

        # Disabled & Block
        section.add_widget(self.create_subtitle("Disabled & Block"))
        misc_box = BoxLayout(orientation='vertical', size_hint_y=None, height=110, spacing=10)
        
        disabled_box = BoxLayout(size_hint_y=None, height=50, spacing=10)
        btn_disabled = UButton(
            text="Disabled",
            disabled=True,
            color="blue",
            size_variant="md",
            icon="x",
            size_hint_x=None,
            width=150
        )
        disabled_box.add_widget(btn_disabled)
        
        btn_rounded = UButton(
            text="Rounded",
            rounded=True,
            color="purple",
            size_variant="md",
            size_hint_x=None,
            width=150
        )
        disabled_box.add_widget(btn_rounded)
        misc_box.add_widget(disabled_box)
        
        btn_block = UButton(
            text="Block Button (Full Width)",
            block=True,
            color="green",
            size_variant="lg",
            icon="maximize",
            size_hint_y=None,
            height=50
        )
        misc_box.add_widget(btn_block)
        
        section.add_widget(misc_box)

        self.main_content.add_widget(section)
    
    def demo_loading(self, instance):
        """Démo du loading state"""
        instance.loading = True
        instance.loading_text = "Downloading..."
        Clock.schedule_once(lambda dt: self.stop_demo_loading(instance), 3)
    
    def stop_demo_loading(self, instance):
        """Arrête le loading"""
        instance.loading = False
        instance.text = "Done!"
        instance.icon = "circle-check"
        Clock.schedule_once(lambda dt: self.reset_demo_loading(instance), 2)
    
    def reset_demo_loading(self, instance):
        """Reset le bouton"""
        instance.text = "Click to Load"
        instance.icon = "download"

    def build_cards_section(self):
        """Section des cartes"""
        section = self.create_section()
        section.add_widget(self.create_title("UCard - Cartes"))

        cards_box = BoxLayout(size_hint_y=None, height=250, spacing=20)

        # Card Elevated
        card1 = UCard(variant="elevated", color="blue")
        header1 = UCardHeader()
        header1.add_widget(UCardTitle(text="Card Elevated"))
        header1.add_widget(UCardDescription(text="Carte avec effet d'élévation"))
        card1.add_widget(header1)

        content1 = UCardContent()
        content1.add_widget(
            Label(text="Contenu de la carte elevated", color=(1, 1, 1, 1))
        )
        card1.add_widget(content1)

        footer1 = UCardFooter()
        footer1.add_widget(
            UButton(text="Action", color="blue", size_hint_x=None, width=100)
        )
        card1.add_widget(footer1)
        cards_box.add_widget(card1)

        # Card Outlined
        card2 = UCard(variant="outlined", color="green")
        header2 = UCardHeader()
        header2.add_widget(UCardTitle(text="Card Outlined"))
        header2.add_widget(UCardDescription(text="Carte avec bordure"))
        card2.add_widget(header2)

        content2 = UCardContent()
        content2.add_widget(
            Label(text="Contenu de la carte outlined", color=(1, 1, 1, 1))
        )
        card2.add_widget(content2)

        footer2 = UCardFooter()
        footer2.add_widget(
            UButton(
                text="Voir plus",
                color="green",
                variant="outline",
                size_hint_x=None,
                width=120,
            )
        )
        card2.add_widget(footer2)
        cards_box.add_widget(card2)

        # Card Filled
        card3 = UCard(variant="filled", color="purple")
        header3 = UCardHeader()
        header3.add_widget(UCardTitle(text="Card Filled"))
        header3.add_widget(UCardDescription(text="Carte avec fond coloré"))
        card3.add_widget(header3)

        content3 = UCardContent()
        content3.add_widget(
            Label(text="Contenu de la carte filled", color=(1, 1, 1, 1))
        )
        card3.add_widget(content3)

        footer3 = UCardFooter()
        footer3.add_widget(
            UButton(text="Confirmer", color="purple", size_hint_x=None, width=120)
        )
        card3.add_widget(footer3)
        cards_box.add_widget(card3)

        section.add_widget(cards_box)
        self.main_content.add_widget(section)

    def build_inputs_section(self):
        """Section des inputs"""
        section = self.create_section()
        section.add_widget(self.create_title("UTextInput - Champs de texte"))

        inputs_box = BoxLayout(
            orientation="vertical", size_hint_y=None, height=200, spacing=15
        )

        input1 = UTextInput(color="blue", hint_text="Entrez votre nom", text="")
        inputs_box.add_widget(input1)

        input2 = UTextInput(color="green", hint_text="Entrez votre email", text="")
        inputs_box.add_widget(input2)

        section.add_widget(inputs_box)
        self.main_content.add_widget(section)

    def build_toggles_section(self):
        """Section des toggles"""
        section = self.create_section()
        section.add_widget(self.create_title("UToggle - Interrupteurs"))

        toggles_box = BoxLayout(size_hint_y=None, height=80, spacing=20)

        for size, color in [
            ("small", "blue"),
            ("medium", "green"),
            ("large", "purple"),
        ]:
            container = BoxLayout(orientation="vertical", spacing=5)
            container.add_widget(
                Label(
                    text=size.capitalize(),
                    size_hint_y=None,
                    height=20,
                    font_size="12sp",
                    color=(0.8, 0.8, 0.8, 1),
                )
            )
            toggle = UToggle(size_variant=size, color=color, active=False)
            toggle.bind(active=lambda instance, value, s=size: print(f"{s}: {value}"))
            container.add_widget(toggle)
            toggles_box.add_widget(container)

        section.add_widget(toggles_box)
        self.main_content.add_widget(section)

    def build_checkboxes_section(self):
        """Section des checkboxes"""
        section = self.create_section()
        section.add_widget(self.create_title("UCheckbox - Cases à cocher"))

        checkboxes_box = BoxLayout(size_hint_y=None, height=100, spacing=15)

        for color in ["blue", "green", "red", "purple"]:
            container, checkbox = create_checkbox_with_label(
                text=color.capitalize(), color=color, checked=False
            )
            checkbox.bind(
                checked=lambda instance, value, c=color: print(f"{c}: {value}")
            )
            checkboxes_box.add_widget(container)

        section.add_widget(checkboxes_box)
        self.main_content.add_widget(section)

    def build_sliders_section(self):
        """Section des sliders"""
        section = self.create_section()
        section.add_widget(self.create_title("USlider - Curseurs"))

        sliders_box = BoxLayout(
            orientation="vertical", size_hint_y=None, height=150, spacing=20
        )

        container1, slider1 = create_slider_with_label(
            text="Volume", color="blue", min_value=0, max_value=100, value=50
        )
        slider1.bind(value=lambda instance, value: print(f"Volume: {value:.0f}"))
        sliders_box.add_widget(container1)

        container2, slider2 = create_slider_with_label(
            text="Luminosité", color="orange", min_value=0, max_value=100, value=75
        )
        slider2.bind(value=lambda instance, value: print(f"Luminosité: {value:.0f}"))
        sliders_box.add_widget(container2)

        section.add_widget(sliders_box)
        self.main_content.add_widget(section)

    def build_selects_section(self):
        """Section des selects"""
        section = self.create_section()
        section.add_widget(self.create_title("USelect - Listes déroulantes"))

        selects_box = BoxLayout(
            orientation="vertical", size_hint_y=None, height=200, spacing=15
        )

        container1, select1 = create_select_with_label(
            text="Langage de programmation",
            color="blue",
            placeholder="Choisissez un langage",
        )
        select1.options = [
            {"text": "Python", "value": "python"},
            {"text": "JavaScript", "value": "js"},
            {"text": "Rust", "value": "rust"},
            {"text": "Go", "value": "go"},
        ]
        select1.bind(selected_value=lambda instance, value: print(f"Langage: {value}"))
        selects_box.add_widget(container1)

        container2, select2 = create_select_with_label(
            text="Niveau", color="green", placeholder="Sélectionnez votre niveau"
        )
        select2.options = ["Débutant", "Intermédiaire", "Avancé", "Expert"]
        select2.bind(selected_value=lambda instance, value: print(f"Niveau: {value}"))
        selects_box.add_widget(container2)

        section.add_widget(selects_box)
        self.main_content.add_widget(section)

    def build_badges_section(self):
        """Section des badges"""
        section = self.create_section()
        section.add_widget(self.create_title("UBadge - Badges et indicateurs"))

        badges_box = BoxLayout(size_hint_y=None, height=60, spacing=15)

        for color in ["blue", "green", "red", "orange", "purple"]:
            badge = UBadge(
                text=color.capitalize(), color_theme=color, size_hint_x=None, width=100
            )
            badges_box.add_widget(badge)

        section.add_widget(badges_box)
        self.main_content.add_widget(section)

    def build_alerts_section(self):
        """Section des alertes"""
        section = self.create_section()
        section.add_widget(self.create_title("UAlert - Alertes et notifications"))

        alert_success = create_success_alert(
            title="Succès !",
            description="Votre opération a été effectuée avec succès.",
            closable=True,
        )
        section.add_widget(alert_success)

        alert_info = create_info_alert(
            title="Information",
            description="Voici une information importante à prendre en compte.",
            closable=True,
        )
        section.add_widget(alert_info)

        alert_warning = create_warning_alert(
            title="Attention",
            description="Cette action nécessite votre attention.",
            closable=True,
        )
        section.add_widget(alert_warning)

        alert_error = create_error_alert(
            title="Erreur",
            description="Une erreur s'est produite lors du traitement.",
            closable=True,
        )
        section.add_widget(alert_error)

        self.main_content.add_widget(section)

    def build_modals_section(self):
        """Section des modals"""
        section = self.create_section()
        section.add_widget(self.create_title("UModal - Fenêtres modales"))

        modals_box = BoxLayout(size_hint_y=None, height=60, spacing=15)

        btn_simple = UButton(
            text="Modal Simple", color="blue", size_hint_x=None, width=150
        )
        btn_simple.bind(on_release=lambda x: self.open_simple_modal())
        modals_box.add_widget(btn_simple)

        btn_form = UButton(
            text="Modal Formulaire", color="green", size_hint_x=None, width=180
        )
        btn_form.bind(on_release=lambda x: self.open_form_modal())
        modals_box.add_widget(btn_form)

        section.add_widget(modals_box)
        self.main_content.add_widget(section)

    def build_tabs_section(self):
        """Section des tabs"""
        section = self.create_section()
        section.add_widget(self.create_title("UTabs - Navigation par onglets"))

        tabs = UTabs(size_hint_y=None, height=300)

        content1 = BoxLayout(orientation="vertical", padding=20, spacing=10)
        content1.add_widget(
            Label(text="Contenu de l'onglet Vue d'ensemble", color=(1, 1, 1, 1))
        )
        tabs.add_tab("overview", "Vue d'ensemble", content1)

        content2 = BoxLayout(orientation="vertical", padding=20, spacing=10)
        content2.add_widget(
            Label(text="Contenu de l'onglet Composants", color=(1, 1, 1, 1))
        )
        tabs.add_tab("components", "Composants", content2, badge_text="10")

        content3 = BoxLayout(orientation="vertical", padding=20, spacing=10)
        content3.add_widget(
            Label(text="Contenu de l'onglet Configuration", color=(1, 1, 1, 1))
        )
        tabs.add_tab("config", "Configuration", content3)

        section.add_widget(tabs)
        self.main_content.add_widget(section)

    def build_datatable_section(self):
        """Section du DataTable"""
        section = self.create_section()
        section.add_widget(self.create_title("UDataTable - Tableau de données"))

        Clock.schedule_once(lambda dt: self.setup_datatable(section), 0.1)

        self.main_content.add_widget(section)

    def setup_datatable(self, section):
        """Configure le DataTable"""
        # Boutons de contrôle
        controls = BoxLayout(size_hint_y=None, height=40, spacing=10)
        
        btn_pagination = UButton(
            text='Activer pagination',
            color='blue',
            variant='outline',
            size_hint_x=None,
            width=160
        )
        btn_pagination.bind(on_release=lambda x: self.toggle_datatable_pagination())
        controls.add_widget(btn_pagination)
        
        btn_load = UButton(
            text='Simuler chargement',
            color='green',
            variant='outline',
            size_hint_x=None,
            width=170
        )
        btn_load.bind(on_release=lambda x: self.simulate_datatable_loading())
        controls.add_widget(btn_load)
        
        controls.add_widget(BoxLayout())  # Spacer
        section.add_widget(controls)
        
        columns = [
            {"key": "id", "title": "ID", "width": 60, "align": "center"},
            {"key": "name", "title": "Nom", "width": 140},
            {"key": "email", "title": "Email", "width": 180},
            {"key": "status", "title": "Statut", "width": 100, "align": "center"},
        ]

        data = [
            {"id": 1, "name": "Alice Martin", "email": "alice@example.com", "status": "Actif"},
            {"id": 2, "name": "Bob Dupont", "email": "bob@example.com", "status": "Inactif"},
            {"id": 3, "name": "Claire Bernard", "email": "claire@example.com", "status": "Actif"},
            {"id": 4, "name": "David Moreau", "email": "david@example.com", "status": "Actif"},
            {"id": 5, "name": "Emma Petit", "email": "emma@example.com", "status": "Inactif"},
            {"id": 6, "name": "François Leroy", "email": "francois@example.com", "status": "Actif"},
            {"id": 7, "name": "Gabrielle Roux", "email": "gabrielle@example.com", "status": "Actif"},
        ]

        self.demo_datatable = UDataTable(
            columns=columns,
            data=data,
            selectable=True,
            sortable=True,
            striped=True,
            paginated=False,
            rows_per_page=4,
            size_hint_y=None,
            height=280,
        )

        self.demo_datatable.bind(
            on_row_select=lambda table, idx, row: print(f"Sélectionné: {row['name']}")
        )
        self.demo_datatable.bind(
            on_column_sort=lambda table, key: print(f"Tri par: {key}")
        )

        section.add_widget(self.demo_datatable)
    
    def toggle_datatable_pagination(self):
        """Active/désactive la pagination du datatable de démo"""
        self.demo_datatable.paginated = not self.demo_datatable.paginated
        print(f"Pagination: {'activée' if self.demo_datatable.paginated else 'désactivée'}")
    
    def simulate_datatable_loading(self):
        """Simule un chargement du datatable"""
        self.demo_datatable.loading = True
        Clock.schedule_once(lambda dt: setattr(self.demo_datatable, 'loading', False), 2)

    # Méthodes utilitaires
    def create_section(self):
        """Crée une section de démo"""
        section = BoxLayout(
            orientation="vertical",
            spacing=15,
            size_hint_y=None,
            padding=[20, 15, 20, 15],
        )
        section.bind(minimum_height=section.setter("height"))

        # Background
        from kivy.graphics import Color, RoundedRectangle

        with section.canvas.before:
            Color(0.15, 0.15, 0.15, 1)
            section.bg_rect = RoundedRectangle(
                size=section.size, pos=section.pos, radius=[12]
            )

        section.bind(pos=lambda *args: setattr(section.bg_rect, "pos", section.pos))
        section.bind(size=lambda *args: setattr(section.bg_rect, "size", section.size))

        return section

    def create_title(self, text):
        """Crée un titre de section"""
        return Label(
            text=text,
            size_hint_y=None,
            height=40,
            font_size="24sp",
            bold=True,
            color=(1, 1, 1, 1),
            text_size=(None, None),
            halign="left",
        )

    def create_subtitle(self, text):
        """Crée un sous-titre"""
        return Label(
            text=text,
            size_hint_y=None,
            height=30,
            font_size="16sp",
            bold=True,
            color=(0.8, 0.8, 0.8, 1),
            text_size=(None, None),
            halign="left",
        )

    # Méthodes pour les modals
    def open_simple_modal(self):
        """Ouvre un modal simple"""
        modal = UModal(
            title="Modal Simple", modal_width=400, modal_height=250, closable=True
        )

        content = Label(
            text="Ceci est un modal simple.\nVous pouvez le fermer en cliquant sur X ou à l'extérieur.",
            text_size=(350, None),
            halign="center",
            color=(1, 1, 1, 1),
        )
        modal.add_content(content)

        close_btn = UButton(text="Fermer", color="stone", size_hint_x=None, width=100)
        close_btn.bind(on_release=lambda x: modal.dismiss())
        modal.add_footer_button(close_btn)

        modal.open()

    def open_form_modal(self):
        """Ouvre un modal avec formulaire"""
        modal = UModal(
            title="Formulaire", modal_width=450, modal_height=350, closable=True
        )

        form = BoxLayout(orientation="vertical", spacing=15, padding=[10, 10, 10, 10])

        form.add_widget(
            Label(text="Nom:", size_hint_y=None, height=30, color=(1, 1, 1, 1))
        )
        name_input = UTextInput(color="blue", hint_text="Entrez votre nom")
        form.add_widget(name_input)

        form.add_widget(
            Label(text="Email:", size_hint_y=None, height=30, color=(1, 1, 1, 1))
        )
        email_input = UTextInput(color="green", hint_text="Entrez votre email")
        form.add_widget(email_input)

        modal.add_content(form)

        cancel_btn = UButton(
            text="Annuler",
            color="stone",
            variant="outline",
            size_hint_x=None,
            width=100,
        )
        cancel_btn.bind(on_release=lambda x: modal.dismiss())

        save_btn = UButton(
            text="Sauvegarder", color="green", size_hint_x=None, width=130
        )
        save_btn.bind(
            on_release=lambda x: self.save_form(
                modal, name_input.text, email_input.text
            )
        )

        modal.add_footer_button(cancel_btn)
        modal.add_footer_button(save_btn)

        modal.open()

    def save_form(self, modal, name, email):
        """Sauvegarde le formulaire"""
        print(f"Formulaire sauvegardé: Nom={name}, Email={email}")
        modal.dismiss()


if __name__ == "__main__":
    KivyUIDemo().run()
