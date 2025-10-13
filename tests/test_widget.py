#!/usr/bin/env python
"""
Script de test rapide pour un widget spécifique
Usage: python test_widget.py <widget_name>

Exemples:
  python test_widget.py button
  python test_widget.py card
  python test_widget.py modal
"""

import sys
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivyui.widgets import *


class WidgetTester(App):
    def __init__(self, widget_name='button', **kwargs):
        super().__init__(**kwargs)
        self.widget_name = widget_name.lower()
    
    def build(self):
        layout = BoxLayout(
            orientation='vertical',
            padding=50,
            spacing=20
        )
        
        # Titre
        title = Label(
            text=f'Test: {self.widget_name.upper()}',
            size_hint_y=None,
            height=50,
            font_size='24sp',
            bold=True,
            color=(1, 1, 1, 1)
        )
        layout.add_widget(title)
        
        # Tester le widget demandé
        test_method = getattr(self, f'test_{self.widget_name}', None)
        if test_method:
            test_method(layout)
        else:
            layout.add_widget(Label(
                text=f'Widget "{self.widget_name}" non trouvé.\n\n'
                     f'Widgets disponibles:\n'
                     f'button, card, input, toggle, checkbox, slider,\n'
                     f'select, badge, alert, modal, tabs, table',
                color=(1, 0.5, 0.5, 1)
            ))
        
        return layout
    
    def test_button(self, layout):
        """Test UButton"""
        # Variants
        variants_box = BoxLayout(size_hint_y=None, height=60, spacing=10)
        for variant in ['solid', 'outline', 'ghost', 'soft']:
            btn = UButton(
                text=variant.capitalize(),
                color='blue',
                variant=variant,
                size_hint_x=None,
                width=120
            )
            btn.bind(on_release=lambda x, v=variant: print(f'Clicked: {v}'))
            variants_box.add_widget(btn)
        layout.add_widget(variants_box)
        
        # Couleurs
        colors_box = BoxLayout(size_hint_y=None, height=60, spacing=10)
        for color in ['green', 'blue', 'red', 'purple']:
            btn = UButton(
                text=color.capitalize(),
                color=color,
                size_hint_x=None,
                width=120
            )
            colors_box.add_widget(btn)
        layout.add_widget(colors_box)
    
    def test_card(self, layout):
        """Test UCard"""
        card = UCard(variant='elevated', color='blue')
        
        header = UCardHeader()
        header.add_widget(UCardTitle(text='Test Card'))
        header.add_widget(UCardDescription(text='Description de test'))
        card.add_widget(header)
        
        content = UCardContent()
        content.add_widget(Label(
            text='Contenu de la carte de test',
            color=(1, 1, 1, 1)
        ))
        card.add_widget(content)
        
        footer = UCardFooter()
        footer.add_widget(UButton(
            text='Action',
            color='blue',
            size_hint_x=None,
            width=100
        ))
        card.add_widget(footer)
        
        layout.add_widget(card)
    
    def test_input(self, layout):
        """Test UTextInput"""
        input1 = UTextInput(
            color='blue',
            hint_text='Entrez du texte',
            size_hint_y=None,
            height=50
        )
        layout.add_widget(input1)
        
        input2 = UTextInput(
            color='green',
            hint_text='Email',
            size_hint_y=None,
            height=50
        )
        layout.add_widget(input2)
    
    def test_toggle(self, layout):
        """Test UToggle"""
        toggles_box = BoxLayout(size_hint_y=None, height=80, spacing=20)
        
        for size, color in [('small', 'blue'), ('medium', 'green'), ('large', 'purple')]:
            container = BoxLayout(orientation='vertical', spacing=5)
            container.add_widget(Label(
                text=size.capitalize(),
                size_hint_y=None,
                height=20,
                font_size='12sp',
                color=(0.8, 0.8, 0.8, 1)
            ))
            toggle = UToggle(size_variant=size, color=color)
            toggle.bind(active=lambda instance, value, s=size: print(f'{s}: {value}'))
            container.add_widget(toggle)
            toggles_box.add_widget(container)
        
        layout.add_widget(toggles_box)
    
    def test_checkbox(self, layout):
        """Test UCheckbox"""
        checkboxes_box = BoxLayout(size_hint_y=None, height=100, spacing=15)
        
        for color in ['blue', 'green', 'red', 'purple']:
            container, checkbox = create_checkbox_with_label(
                text=color.capitalize(),
                color=color,
                checked=False
            )
            checkbox.bind(checked=lambda instance, value, c=color: print(f'{c}: {value}'))
            checkboxes_box.add_widget(container)
        
        layout.add_widget(checkboxes_box)
    
    def test_slider(self, layout):
        """Test USlider"""
        container1, slider1 = create_slider_with_label(
            label_text='Volume',
            color='blue',
            min_value=0,
            max_value=100,
            value=50
        )
        slider1.bind(value=lambda instance, value: print(f'Volume: {value:.0f}'))
        layout.add_widget(container1)
        
        container2, slider2 = create_slider_with_label(
            label_text='Luminosité',
            color='orange',
            min_value=0,
            max_value=100,
            value=75
        )
        slider2.bind(value=lambda instance, value: print(f'Luminosité: {value:.0f}'))
        layout.add_widget(container2)
    
    def test_select(self, layout):
        """Test USelect"""
        container, select = create_select_with_label(
            label_text='Langage',
            color='blue',
            placeholder='Choisissez un langage'
        )
        select.options = [
            {'text': 'Python', 'value': 'python'},
            {'text': 'JavaScript', 'value': 'js'},
            {'text': 'Rust', 'value': 'rust'}
        ]
        select.bind(selected_value=lambda instance, value: print(f'Sélectionné: {value}'))
        layout.add_widget(container)
    
    def test_badge(self, layout):
        """Test UBadge"""
        badges_box = BoxLayout(size_hint_y=None, height=60, spacing=15)
        
        for color in ['blue', 'green', 'red', 'orange', 'purple']:
            badge = UBadge(
                text=color.capitalize(),
                color_theme=color,
                size_hint_x=None,
                width=100
            )
            badges_box.add_widget(badge)
        
        layout.add_widget(badges_box)
    
    def test_alert(self, layout):
        """Test UAlert"""
        alert_success = create_success_alert(
            title='Succès',
            description='Opération réussie',
            closable=True
        )
        layout.add_widget(alert_success)
        
        alert_error = create_error_alert(
            title='Erreur',
            description='Une erreur est survenue',
            closable=True
        )
        layout.add_widget(alert_error)
    
    def test_modal(self, layout):
        """Test UModal"""
        btn = UButton(
            text='Ouvrir Modal',
            color='purple',
            size_hint_y=None,
            height=60
        )
        btn.bind(on_release=self.open_test_modal)
        layout.add_widget(btn)
    
    def open_test_modal(self, instance):
        modal = UModal(
            title='Test Modal',
            modal_width=400,
            modal_height=250,
            closable=True
        )
        
        content = Label(
            text='Ceci est un modal de test',
            color=(1, 1, 1, 1)
        )
        modal.add_content(content)
        
        close_btn = UButton(
            text='Fermer',
            color='stone',
            size_hint_x=None,
            width=100
        )
        close_btn.bind(on_release=lambda x: modal.dismiss())
        modal.add_footer_button(close_btn)
        
        modal.open()
    
    def test_tabs(self, layout):
        """Test UTabs"""
        tabs = UTabs(size_hint_y=None, height=300)
        
        for i in range(1, 4):
            content = BoxLayout(orientation='vertical', padding=20)
            content.add_widget(Label(
                text=f'Contenu de l\'onglet {i}',
                color=(1, 1, 1, 1)
            ))
            tabs.add_tab(f'tab{i}', f'Onglet {i}', content)
        
        layout.add_widget(tabs)
    
    def test_table(self, layout):
        """Test UDataTable"""
        columns = [
            {'key': 'id', 'title': 'ID', 'width': 60, 'align': 'center'},
            {'key': 'name', 'title': 'Nom', 'width': 150},
            {'key': 'email', 'title': 'Email', 'width': 200}
        ]
        
        data = [
            {'id': 1, 'name': 'Alice', 'email': 'alice@example.com'},
            {'id': 2, 'name': 'Bob', 'email': 'bob@example.com'},
            {'id': 3, 'name': 'Claire', 'email': 'claire@example.com'}
        ]
        
        table = UDataTable(
            columns=columns,
            data=data,
            selectable=True,
            sortable=True,
            striped=True,
            size_hint_y=None,
            height=250
        )
        
        table.bind(on_row_select=lambda table, idx, row: print(f'Sélectionné: {row["name"]}'))
        layout.add_widget(table)


def main():
    if len(sys.argv) > 1:
        widget_name = sys.argv[1]
    else:
        print("Usage: python test_widget.py <widget_name>")
        print("\nWidgets disponibles:")
        print("  button, card, input, toggle, checkbox, slider,")
        print("  select, badge, alert, modal, tabs, table")
        print("\nExemple: python test_widget.py button")
        sys.exit(1)
    
    WidgetTester(widget_name).run()


if __name__ == '__main__':
    main()
