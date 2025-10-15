"""
Test UModal V2 - Améliorations avec système de couleurs V2
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets.umodal import UModal
from kivyui.widgets.ubutton import UButton


class UModalV2TestApp(App):
    def build(self):
        root = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(20))

        # Title
        root.add_widget(
            Label(
                text="🪟 UModal V2 - Améliorations",
                size_hint_y=None,
                height=dp(50),
                font_size="24sp",
                bold=True,
            )
        )

        # Section 1: Tailles
        root.add_widget(
            Label(
                text="1. Différentes tailles",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        sizes_box = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))

        for size in ["small", "medium", "large"]:
            btn = UButton(
                text=size.capitalize(),
                color="primary",
                variant="outline",
                size_variant="md",
            )

            modal = UModal(
                title=f"Modal {size}",
                description=f"Ceci est un modal de taille {size}",
                size_preset=size,
                color="primary",
                variant="elevated",
            )

            content = Label(
                text=f"Contenu du modal {size}\navec plusieurs lignes",
                size_hint_y=None,
                height=dp(80),
            )
            modal.add_content(content)

            btn.bind(on_release=lambda x, m=modal: m.open())
            sizes_box.add_widget(btn)

        root.add_widget(sizes_box)

        # Section 2: Variants
        root.add_widget(
            Label(
                text="2. Variants avec couleurs V2",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        variants_box = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))

        modal_variants = ["elevated", "outlined", "soft"]
        button_variants = ["solid", "outline", "ghost"]

        for i, (modal_var, btn_var) in enumerate(zip(modal_variants, button_variants)):
            btn = UButton(
                text=modal_var.capitalize(),
                color="blue",
                variant=btn_var,
                size_variant="md",
            )

            modal = UModal(
                title=f"Variant {modal_variants}",
                description="Système de couleurs V2",
                size_preset="medium",
                color="blue",
                variant=modal_var,
            )

            content = Label(
                text=f"Modal avec variant {modal_variants}",
                size_hint_y=None,
                height=dp(60),
            )
            modal.add_content(content)

            btn.bind(on_release=lambda x, m=modal: m.open())
            variants_box.add_widget(btn)

        root.add_widget(variants_box)

        # Section 3: Avec icône
        root.add_widget(
            Label(
                text="3. Avec icône dans le header",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        icons_box = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))

        icons = [
            ("circle-alert", "Alerte", "orange"),
            ("circle-check", "Succès", "green"),
            ("circle-plus", "Information", "blue"),
        ]

        for icon, title, color in icons:
            btn = UButton(
                text=title,
                color=color,
                variant="soft",
                size_variant="md",
            )

            modal = UModal(
                title=title,
                description=f"Modal avec icône {icon}",
                icon=icon,
                size_preset="medium",
                color=color,
                variant="elevated",
            )

            content = Label(
                text=f"Contenu du modal {title}",
                size_hint_y=None,
                height=dp(60),
            )
            modal.add_content(content)

            btn.bind(on_release=lambda x, m=modal: m.open())
            icons_box.add_widget(btn)

        root.add_widget(icons_box)

        # Section 4: Avec actions
        root.add_widget(
            Label(
                text="4. Avec boutons d'action (Confirm/Cancel)",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        actions_box = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))

        btn_confirm = UButton(
            text="Modal avec actions",
            color="purple",
            variant="solid",
            size_variant="md",
        )

        modal_confirm = UModal(
            title="Confirmer l'action",
            description="Êtes-vous sûr de vouloir continuer ?",
            icon="circle-question-mark",
            size_preset="medium",
            color="purple",
            variant="elevated",
            show_actions=True,
            confirm_text="Oui, continuer",
            cancel_text="Annuler",
            confirm_color="purple",
            on_confirm=lambda m: print("✅ Confirmé!"),
            on_cancel=lambda m: print("❌ Annulé!"),
        )

        content_confirm = Label(
            text="Cette action est irréversible.\nVoulez-vous vraiment continuer ?",
            size_hint_y=None,
            height=dp(60),
        )
        modal_confirm.add_content(content_confirm)

        btn_confirm.bind(on_release=lambda x: modal_confirm.open())
        actions_box.add_widget(btn_confirm)

        root.add_widget(actions_box)

        # Section 5: Animations
        root.add_widget(
            Label(
                text="5. Animations améliorées (scale + fade)",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        anim_box = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))

        btn_scale_on = UButton(
            text="Avec scale",
            color="cyan",
            variant="outline",
            size_variant="md",
        )

        modal_scale_on = UModal(
            title="Animation avec scale",
            description="Fade + Scale animation",
            icon="zap",
            size_preset="medium",
            color="cyan",
            variant="elevated",
            enable_scale_animation=True,
        )

        content_scale = Label(
            text="Animation fluide avec effet de zoom",
            size_hint_y=None,
            height=dp(60),
        )
        modal_scale_on.add_content(content_scale)

        btn_scale_on.bind(on_release=lambda x: modal_scale_on.open())
        anim_box.add_widget(btn_scale_on)

        btn_scale_off = UButton(
            text="Sans scale",
            color="pink",
            variant="outline",
            size_variant="md",
        )

        modal_scale_off = UModal(
            title="Animation sans scale",
            description="Fade only animation",
            icon="minimize",
            size_preset="medium",
            color="pink",
            variant="elevated",
            enable_scale_animation=False,
        )

        content_fade = Label(
            text="Animation simple avec fade uniquement",
            size_hint_y=None,
            height=dp(60),
        )
        modal_scale_off.add_content(content_fade)

        btn_scale_off.bind(on_release=lambda x: modal_scale_off.open())
        anim_box.add_widget(btn_scale_off)

        root.add_widget(anim_box)

        # Instructions
        root.add_widget(
            Label(
                text="Améliorations V2:\n"
                "• Système de couleurs V2\n"
                "• Icônes Lucide dans le header\n"
                "• Actions prédéfinies (confirm/cancel)\n"
                "• Animations scale + fade\n"
                "• Padding avec tokens (dp)\n"
                "• Overlay configurable",
                size_hint_y=None,
                height=dp(140),
                font_size="12sp",
                color=(0.6, 0.6, 0.6, 1),
                halign="left",
            )
        )

        return root


if __name__ == "__main__":
    UModalV2TestApp().run()
