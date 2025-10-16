"""
Test du UAlert modernisé avec toutes les nouvelles fonctionnalités
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label

from kivyui.widgets.ualert import (
    UAlert,
    create_success_alert,
    create_error_alert,
    create_warning_alert,
    create_info_alert
)


class TestAlertApp(App):
    def build(self):
        # Container principal
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Titre
        title = Label(
            text="UAlert - Tests Modernes (NuxtUI Style)",
            size_hint_y=None,
            height=40,
            font_size=20,
            bold=True
        )
        main_layout.add_widget(title)
        
        # ScrollView pour les alerts
        scroll = ScrollView()
        content = BoxLayout(
            orientation='vertical',
            spacing=16,
            size_hint_y=None,
            padding=[10, 10]
        )
        content.bind(minimum_height=content.setter('height'))
        
        # Section: Variants
        content.add_widget(self._create_section_title("1. Variants"))
        
        # Solid
        content.add_widget(UAlert(
            title="Variant Solid",
            description="Fond plein avec texte blanc",
            alert_type="success",
            variant="solid"
        ))
        
        # Outline
        content.add_widget(UAlert(
            title="Variant Outline",
            description="Bordure colorée, fond transparent",
            alert_type="info",
            variant="outline"
        ))
        
        # Soft (défaut)
        content.add_widget(UAlert(
            title="Variant Soft (défaut)",
            description="Fond coloré léger avec bordure subtile",
            alert_type="warning",
            variant="soft"
        ))
        
        # Subtle
        content.add_widget(UAlert(
            title="Variant Subtle",
            description="Fond très léger, bordure subtile",
            alert_type="error",
            variant="subtle"
        ))
        
        # Section: Actions
        content.add_widget(self._create_section_title("2. Actions Personnalisées"))
        
        def handle_confirm(alert):
            print("✓ Confirmé!")
            alert.dismiss()
        
        def handle_cancel(alert):
            print("✗ Annulé!")
            alert.dismiss()
        
        content.add_widget(UAlert(
            title="Action requise",
            description="Voulez-vous continuer cette opération?",
            alert_type="warning",
            actions=[
                {"label": "Confirmer", "callback": handle_confirm},
                {"label": "Annuler", "callback": handle_cancel}
            ]
        ))
        
        # Section: Callbacks
        content.add_widget(self._create_section_title("3. Callbacks d'Événements"))
        
        def on_close_handler(alert):
            print("🔔 Alert fermée!")
        
        def on_action_handler(alert, action_data):
            print(f"🎯 Action cliquée: {action_data['label']}")
        
        content.add_widget(UAlert(
            title="Avec callbacks",
            description="Fermez-moi ou cliquez sur une action (voir console)",
            alert_type="info",
            actions=[
                {"label": "Action 1", "callback": lambda a: print("Action 1")},
                {"label": "Action 2", "callback": lambda a: print("Action 2")}
            ],
            on_close=on_close_handler,
            on_action=on_action_handler
        ))
        
        # Section: Timeout
        content.add_widget(self._create_section_title("4. Timeout Automatique"))
        
        content.add_widget(UAlert(
            title="Timeout 5 secondes",
            description="Cette alert disparaîtra automatiquement dans 5 secondes",
            alert_type="info",
            timeout=5,
            on_close=lambda a: print("⏱️ Alert fermée par timeout!")
        ))
        
        # Section: Icônes Custom
        content.add_widget(self._create_section_title("5. Icônes Personnalisées"))
        
        content.add_widget(UAlert(
            title="Icône Rocket",
            description="Utilise l'icône 'rocket' de Lucide",
            icon="rocket",
            color="purple"
        ))
        
        content.add_widget(UAlert(
            title="Icône Heart",
            description="Utilise l'icône 'heart' de Lucide",
            icon="heart",
            color="pink"
        ))
        
        # Section: Couleurs Custom
        content.add_widget(self._create_section_title("6. Couleurs Custom"))
        
        for color in ["purple", "pink", "cyan", "teal"]:
            content.add_widget(UAlert(
                title=f"Couleur {color.capitalize()}",
                description=f"Alert avec la couleur {color}",
                color=color,
                variant="soft"
            ))
        
        # Section: Types Standard
        content.add_widget(self._create_section_title("7. Types Standard"))
        
        content.add_widget(create_success_alert(
            title="Succès!",
            description="Votre opération a réussi"
        ))
        
        content.add_widget(create_error_alert(
            title="Erreur!",
            description="Une erreur s'est produite"
        ))
        
        content.add_widget(create_warning_alert(
            title="Attention!",
            description="Veuillez vérifier vos données"
        ))
        
        content.add_widget(create_info_alert(
            title="Information",
            description="Voici une information importante"
        ))
        
        # Section: Sans fermeture
        content.add_widget(self._create_section_title("8. Non-Closable"))
        
        content.add_widget(UAlert(
            title="Chargement en cours...",
            description="Veuillez patienter",
            closable=False,
            alert_type="info"
        ))
        
        # Section: Combinaisons avancées
        content.add_widget(self._create_section_title("9. Combinaisons Avancées"))
        
        content.add_widget(UAlert(
            title="Alert Complète",
            description="Avec icône custom, actions, timeout et callbacks",
            icon="zap",
            color="orange",
            variant="soft",
            timeout=10,
            actions=[
                {"label": "OK", "callback": lambda a: a.dismiss()}
            ],
            on_close=lambda a: print("🎉 Alert complète fermée!")
        ))
        
        # Section: Tous les variants d'un type
        content.add_widget(self._create_section_title("10. Success - Tous Variants"))
        
        for variant in ["solid", "outline", "soft", "subtle"]:
            content.add_widget(UAlert(
                title=f"Success - {variant.capitalize()}",
                description=f"Alert de succès avec variant {variant}",
                alert_type="success",
                variant=variant
            ))
        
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
            color=[0.3, 0.6, 1, 1]
        )


if __name__ == '__main__':
    TestAlertApp().run()
