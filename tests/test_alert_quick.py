"""
Test rapide du UAlert modernisé
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout

from kivyui.widgets.ualert import UAlert


class QuickAlertApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=16)
        
        # 1. Alert simple avec timeout
        layout.add_widget(UAlert(
            title="Auto-close dans 5s",
            description="Cette alert disparaîtra automatiquement",
            alert_type="info",
            timeout=5,
            on_close=lambda a: print("⏱️ Fermée par timeout!")
        ))
        
        # 2. Alert avec actions
        def confirm(alert):
            print("✓ Confirmé!")
            alert.dismiss()
        
        def cancel(alert):
            print("✗ Annulé!")
            alert.dismiss()
        
        layout.add_widget(UAlert(
            title="Action requise",
            description="Voulez-vous continuer?",
            alert_type="warning",
            variant="soft",
            actions=[
                {"label": "Confirmer", "callback": confirm},
                {"label": "Annuler", "callback": cancel}
            ]
        ))
        
        # 3. Alert solid
        layout.add_widget(UAlert(
            title="Succès!",
            description="Opération réussie avec variant solid",
            alert_type="success",
            variant="solid"
        ))
        
        # 4. Alert avec icône custom
        layout.add_widget(UAlert(
            title="Nouveau Feature",
            description="Découvrez notre nouvelle fonctionnalité!",
            icon="rocket",
            color="purple",
            variant="soft"
        ))
        
        # 5. Alert subtle
        layout.add_widget(UAlert(
            title="Info discrète",
            description="Notification très subtile",
            alert_type="info",
            variant="subtle"
        ))
        
        return layout


if __name__ == '__main__':
    QuickAlertApp().run()
