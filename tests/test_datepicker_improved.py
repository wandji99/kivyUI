#!/usr/bin/env python
"""Test des améliorations du DatePicker"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))


from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivyui.widgets import DatePicker, UButton



class TestDatePickerApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=30, spacing=20)

        # Titre
        layout.add_widget(
            Label(
                text="Test DatePicker Amélioré",
                size_hint_y=None,
                height=50,
                font_size="24sp",
                bold=True,
                color=(1, 1, 1, 1),
            )
        )

        # Instructions
        layout.add_widget(
            Label(
                text="Testez les améliorations :\n"
                "• Placeholder quand aucune date\n"
                "• Aujourd'hui mis en évidence (bleu)\n"
                "• Fermeture auto après sélection\n"
                "• Événement on_date_select",
                size_hint_y=None,
                height=100,
                font_size="14sp",
                color=(0.8, 0.8, 0.8, 1),
            )
        )

        # DatePicker 1 : Sans date par défaut
        picker_box1 = BoxLayout(
            orientation="vertical", size_hint_y=None, height=100, spacing=10
        )
        picker_box1.add_widget(
            Label(
                text="DatePicker sans date par défaut :",
                size_hint_y=None,
                height=30,
                color=(1, 1, 1, 1),
            )
        )

        self.datepicker1 = DatePicker(
            placeholder="Choisir une date", color="blue", variant="outline"
        )
        self.datepicker1.bind(on_date_select=self.on_date_select1)
        picker_box1.add_widget(self.datepicker1)
        layout.add_widget(picker_box1)

        # DatePicker 2 : Format personnalisé
        picker_box2 = BoxLayout(
            orientation="vertical", size_hint_y=None, height=100, spacing=10
        )
        picker_box2.add_widget(
            Label(
                text="DatePicker avec format personnalisé (DD/MM/YYYY) :",
                size_hint_y=None,
                height=30,
                color=(1, 1, 1, 1),
            )
        )

        self.datepicker2 = DatePicker(
            placeholder="JJ/MM/AAAA",
            date_format="%d/%m/%Y",
            color="green",
            variant="solid",
        )
        self.datepicker2.bind(on_date_select=self.on_date_select2)
        picker_box2.add_widget(self.datepicker2)
        layout.add_widget(picker_box2)

        # DatePicker 3 : Style différent
        picker_box3 = BoxLayout(
            orientation="vertical", size_hint_y=None, height=100, spacing=10
        )
        picker_box3.add_widget(
            Label(
                text="DatePicker avec style ghost :",
                size_hint_y=None,
                height=30,
                color=(1, 1, 1, 1),
            )
        )

        self.datepicker3 = DatePicker(
            placeholder="Sélectionner...", color="purple", variant="ghost"
        )
        self.datepicker3.bind(on_date_select=self.on_date_select3)
        picker_box3.add_widget(self.datepicker3)
        layout.add_widget(picker_box3)

        # Boutons de contrôle
        controls = BoxLayout(size_hint_y=None, height=60, spacing=10)

        btn_clear1 = UButton(
            text="Effacer #1",
            color="red",
            variant="outline",
            size_hint_x=None,
            width=120,
        )
        btn_clear1.bind(on_release=lambda x: self.datepicker1.clear_selection())
        controls.add_widget(btn_clear1)

        btn_clear2 = UButton(
            text="Effacer #2",
            color="red",
            variant="outline",
            size_hint_x=None,
            width=120,
        )
        btn_clear2.bind(on_release=lambda x: self.datepicker2.clear_selection())
        controls.add_widget(btn_clear2)

        btn_clear3 = UButton(
            text="Effacer #3",
            color="red",
            variant="outline",
            size_hint_x=None,
            width=120,
        )
        btn_clear3.bind(on_release=lambda x: self.datepicker3.clear_selection())
        controls.add_widget(btn_clear3)

        layout.add_widget(controls)

        # Label d'info
        self.info_label = Label(
            text="Sélectionnez une date pour voir l'événement",
            size_hint_y=None,
            height=60,
            font_size="14sp",
            color=(0.7, 0.7, 0.7, 1),
        )
        layout.add_widget(self.info_label)

        return layout

    def on_date_select1(self, instance, selected_date):
        """Callback pour le premier DatePicker"""
        if selected_date:
            self.info_label.text = (
                f"DatePicker #1 : {selected_date.strftime('%d/%m/%Y')}"
            )
            print(f"Date sélectionnée #1: {selected_date}")

    def on_date_select2(self, instance, selected_date):
        """Callback pour le deuxième DatePicker"""
        if selected_date:
            self.info_label.text = (
                f"DatePicker #2 : {selected_date.strftime('%d/%m/%Y')}"
            )
            print(f"Date sélectionnée #2: {selected_date}")

    def on_date_select3(self, instance, selected_date):
        """Callback pour le troisième DatePicker"""
        if selected_date:
            self.info_label.text = (
                f"DatePicker #3 : {selected_date.strftime('%d/%m/%Y')}"
            )
            print(f"Date sélectionnée #3: {selected_date}")


if __name__ == "__main__":
    TestDatePickerApp().run()
