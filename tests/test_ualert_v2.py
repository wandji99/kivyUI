"""
Test UAlert V2 - Nouvelles fonctionnalités
Test de la mise à jour dynamique et des améliorations
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.metrics import dp
from kivy.clock import Clock
from kivyui.widgets import UAlert, UButton


class TestUAlertV2App(App):
    def build(self):
        # Layout principal avec scroll
        scroll = ScrollView()
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15,
            size_hint_y=None
        )
        layout.bind(minimum_height=layout.setter('height'))

        # Titre
        title = Label(
            text="🎨 UAlert V2 - Test des nouvelles fonctionnalités",
            size_hint_y=None,
            height=dp(50),
            font_size=dp(24),
            bold=True,
            color=(0.2, 0.2, 0.2, 1)
        )
        layout.add_widget(title)

        # Instructions
        instructions = Label(
            text="✨ Nouvelles fonctionnalités V2:\n"
                 "• Mise à jour dynamique du contenu\n"
                 "• Changement de type dynamique\n"
                 "• Gestion d'erreurs améliorée\n"
                 "• Documentation complète",
            size_hint_y=None,
            height=dp(100),
            font_size=dp(13),
            color=(0.4, 0.4, 0.4, 1),
            halign='left',
            valign='top'
        )
        instructions.bind(size=instructions.setter('text_size'))
        layout.add_widget(instructions)

        # Section 1 : Mise à jour dynamique du contenu
        section1 = Label(
            text="1️⃣ Mise à jour dynamique du contenu",
            size_hint_y=None,
            height=dp(40),
            font_size=dp(18),
            bold=True,
            color=(0.3, 0.3, 0.3, 1),
            halign='left'
        )
        section1.bind(size=section1.setter('text_size'))
        layout.add_widget(section1)

        # Alert 1 : Mise à jour du contenu
        self.alert1 = UAlert(
            alert_type='info',
            title='Titre initial',
            description='Description initiale',
            variant='soft',
            closable=True
        )
        layout.add_widget(self.alert1)

        # Boutons pour mettre à jour l'alert 1
        buttons1 = BoxLayout(
            size_hint_y=None,
            height=dp(40),
            spacing=dp(10)
        )
        
        update_content_btn = UButton(
            text='Mettre à jour le contenu',
            color='blue',
            variant='outline',
            size_hint_x=None,
            width=dp(200)
        )
        update_content_btn.bind(on_release=self.update_alert1_content)
        buttons1.add_widget(update_content_btn)
        
        buttons1.add_widget(BoxLayout())  # Spacer
        layout.add_widget(buttons1)

        # Section 2 : Changement de type dynamique
        section2 = Label(
            text="2️⃣ Changement de type dynamique",
            size_hint_y=None,
            height=dp(40),
            font_size=dp(18),
            bold=True,
            color=(0.3, 0.3, 0.3, 1),
            halign='left'
        )
        section2.bind(size=section2.setter('text_size'))
        layout.add_widget(section2)

        # Alert 2 : Changement de type
        self.alert2 = UAlert(
            alert_type='info',
            title='Statut : En attente',
            description='Cliquez sur un bouton pour changer le statut',
            variant='soft',
            closable=False
        )
        layout.add_widget(self.alert2)

        # Boutons pour changer le type
        buttons2 = BoxLayout(
            size_hint_y=None,
            height=dp(40),
            spacing=dp(10)
        )
        
        for alert_type, label, color in [
            ('success', 'Succès', 'green'),
            ('error', 'Erreur', 'red'),
            ('warning', 'Attention', 'orange'),
            ('info', 'Info', 'blue')
        ]:
            btn = UButton(
                text=label,
                color=color,
                variant='solid',
                size_hint_x=None,
                width=dp(100)
            )
            btn.bind(on_release=lambda x, t=alert_type, l=label: self.change_alert2_type(t, l))
            buttons2.add_widget(btn)
        
        layout.add_widget(buttons2)

        # Section 3 : Simulation de progression
        section3 = Label(
            text="3️⃣ Simulation de progression",
            size_hint_y=None,
            height=dp(40),
            font_size=dp(18),
            bold=True,
            color=(0.3, 0.3, 0.3, 1),
            halign='left'
        )
        section3.bind(size=section3.setter('text_size'))
        layout.add_widget(section3)

        # Alert 3 : Progression
        self.alert3 = UAlert(
            alert_type='info',
            title='Téléchargement',
            description='Prêt à démarrer',
            variant='soft',
            closable=False
        )
        layout.add_widget(self.alert3)

        # Bouton pour démarrer la progression
        buttons3 = BoxLayout(
            size_hint_y=None,
            height=dp(40),
            spacing=dp(10)
        )
        
        start_progress_btn = UButton(
            text='Démarrer le téléchargement',
            color='purple',
            variant='solid',
            size_hint_x=None,
            width=dp(220)
        )
        start_progress_btn.bind(on_release=self.start_progress)
        buttons3.add_widget(start_progress_btn)
        
        buttons3.add_widget(BoxLayout())  # Spacer
        layout.add_widget(buttons3)

        # Section 4 : Tous les types et variants
        section4 = Label(
            text="4️⃣ Tous les types et variants",
            size_hint_y=None,
            height=dp(40),
            font_size=dp(18),
            bold=True,
            color=(0.3, 0.3, 0.3, 1),
            halign='left'
        )
        section4.bind(size=section4.setter('text_size'))
        layout.add_widget(section4)

        # Créer des alerts pour chaque type
        for alert_type in ['success', 'error', 'warning', 'info']:
            alert = UAlert(
                alert_type=alert_type,
                title=f'Alert {alert_type.capitalize()}',
                description=f'Ceci est une alert de type {alert_type}',
                variant='soft',
                closable=True
            )
            layout.add_widget(alert)

        # Section 5 : Alert avec actions
        section5 = Label(
            text="5️⃣ Alert avec actions",
            size_hint_y=None,
            height=dp(40),
            font_size=dp(18),
            bold=True,
            color=(0.3, 0.3, 0.3, 1),
            halign='left'
        )
        section5.bind(size=section5.setter('text_size'))
        layout.add_widget(section5)

        # Alert avec actions
        alert_actions = UAlert(
            alert_type='warning',
            title='Confirmation requise',
            description='Voulez-vous vraiment continuer ?',
            variant='soft',
            actions=[
                {'label': 'Confirmer', 'callback': self.on_confirm},
                {'label': 'Annuler', 'callback': self.on_cancel}
            ],
            closable=True
        )
        layout.add_widget(alert_actions)

        # Section 6 : Alert avec timeout
        section6 = Label(
            text="6️⃣ Alert avec timeout (5 secondes)",
            size_hint_y=None,
            height=dp(40),
            font_size=dp(18),
            bold=True,
            color=(0.3, 0.3, 0.3, 1),
            halign='left'
        )
        section6.bind(size=section6.setter('text_size'))
        layout.add_widget(section6)

        # Bouton pour créer une alert avec timeout
        buttons6 = BoxLayout(
            size_hint_y=None,
            height=dp(40),
            spacing=dp(10)
        )
        
        timeout_btn = UButton(
            text='Créer alert avec timeout',
            color='cyan',
            variant='outline',
            size_hint_x=None,
            width=dp(220)
        )
        timeout_btn.bind(on_release=self.create_timeout_alert)
        buttons6.add_widget(timeout_btn)
        
        buttons6.add_widget(BoxLayout())  # Spacer
        layout.add_widget(buttons6)

        # Container pour les alerts temporaires
        self.temp_alerts_container = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=dp(10)
        )
        self.temp_alerts_container.bind(minimum_height=self.temp_alerts_container.setter('height'))
        layout.add_widget(self.temp_alerts_container)

        scroll.add_widget(layout)
        return scroll

    def update_alert1_content(self, instance):
        """Met à jour le contenu de l'alert 1"""
        import random
        titles = [
            "Contenu mis à jour !",
            "Nouveau titre",
            "Titre modifié",
            "Mise à jour réussie"
        ]
        descriptions = [
            "La description a été changée dynamiquement",
            "Ceci est une nouvelle description",
            "Le contenu a été actualisé",
            "Mise à jour effectuée avec succès"
        ]
        
        self.alert1.update_content(
            title=random.choice(titles),
            description=random.choice(descriptions)
        )
        print("✅ Alert 1 : Contenu mis à jour")

    def change_alert2_type(self, alert_type, label):
        """Change le type de l'alert 2"""
        self.alert2.update_type(alert_type)
        self.alert2.update_content(
            title=f'Statut : {label}',
            description=f'Le type a été changé en {alert_type}'
        )
        print(f"✅ Alert 2 : Type changé en {alert_type}")

    def start_progress(self, instance):
        """Démarre une simulation de progression"""
        self.alert3.update_content(
            title='Téléchargement en cours...',
            description='0%'
        )
        self.progress = 0
        Clock.schedule_interval(self.update_progress, 0.3)
        print("🚀 Progression démarrée")

    def update_progress(self, dt):
        """Met à jour la progression"""
        self.progress += 10
        
        if self.progress <= 100:
            self.alert3.update_content(description=f'{self.progress}%')
            
            if self.progress == 100:
                # Terminer
                Clock.schedule_once(self.finish_progress, 0.5)
                return False  # Arrêter le schedule
        
        return True  # Continuer le schedule

    def finish_progress(self, dt):
        """Termine la progression"""
        self.alert3.update_type('success')
        self.alert3.update_content(
            title='Téléchargement terminé !',
            description='Le fichier a été téléchargé avec succès'
        )
        print("✅ Progression terminée")

    def on_confirm(self, alert):
        """Callback pour le bouton Confirmer"""
        print("✅ Action : Confirmé")
        alert.update_type('success')
        alert.update_content(
            title='Confirmé',
            description='Action confirmée avec succès'
        )

    def on_cancel(self, alert):
        """Callback pour le bouton Annuler"""
        print("❌ Action : Annulé")
        alert.dismiss()

    def create_timeout_alert(self, instance):
        """Crée une alert avec timeout"""
        alert = UAlert(
            alert_type='info',
            title='Alert temporaire',
            description='Cette alert se fermera automatiquement dans 5 secondes',
            variant='soft',
            timeout=5,
            closable=True,
            on_close=lambda a: print("⏱️  Alert fermée (timeout)")
        )
        self.temp_alerts_container.add_widget(alert)
        print("⏱️  Alert avec timeout créée")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("🎨 UAlert V2 - Test des nouvelles fonctionnalités")
    print("="*60)
    print("Fonctionnalités testées:")
    print("  1. Mise à jour dynamique du contenu")
    print("  2. Changement de type dynamique")
    print("  3. Simulation de progression")
    print("  4. Tous les types et variants")
    print("  5. Alert avec actions")
    print("  6. Alert avec timeout")
    print("="*60 + "\n")
    
    TestUAlertV2App().run()
