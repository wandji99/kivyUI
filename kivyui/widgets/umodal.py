from kivy.lang import Builder
from kivy.uix.modalview import ModalView
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.properties import (
    StringProperty,
    BooleanProperty,
    AliasProperty,
    NumericProperty,
    OptionProperty,
    ListProperty,
    ObjectProperty,
)
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.metrics import dp
from kivyui.data.colors import colors, get_color_for_variant

KV = """
<UModal>:
    size_hint: None, None
    size: root.modal_width, root.modal_height
    auto_dismiss: root.auto_dismiss and not root.prevent_dismiss
    background_color: 0, 0, 0, 0
    opacity: 0  # Start invisible for animation

<UModalContent>:
    orientation: 'vertical'
    spacing: 0
    canvas.before:
        PushMatrix:
        Scale:
            origin: self.center_x, self.center_y
            x: self.scale_x if hasattr(self, 'scale_x') else 1
            y: self.scale_y if hasattr(self, 'scale_y') else 1
        Color:
            rgba: root.background_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [root.radius_value]
        # Border for outlined variant (only drawn if show_border is True)
        Color:
            rgba: root.border_color if root.show_border else (0, 0, 0, 0)
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, root.radius_value) if root.show_border else (0, 0, 0, 0, 0)
            width: 1
    canvas.after:
        PopMatrix:

<UModalHeader>:
    size_hint_y: None
    height: self.minimum_height if self.children else 0
    orientation: 'vertical'
    padding: [dp(24), dp(20), dp(24), dp(16)]
    spacing: dp(8)

<UModalHeaderTop>:
    size_hint_y: None
    height: self.minimum_height
    orientation: 'horizontal'
    spacing: dp(12)

<UModalTitle>:
    size_hint_y: None
    height: self.texture_size[1]
    text_size: self.width, None
    font_size: '20sp'
    bold: True
    color: root.title_color

<UModalDescription>:
    size_hint_y: None
    height: self.texture_size[1] if self.text else 0
    text_size: self.width, None
    font_size: '14sp'
    color: root.description_color

<UModalBody>:
    orientation: 'vertical'
    padding: [dp(24), 0, dp(24), dp(20)]

<UModalFooter>:
    size_hint_y: None
    height: self.minimum_height if self.children else 0
    orientation: 'horizontal'
    padding: [dp(24), dp(16), dp(24), dp(20)]
    spacing: dp(10)
"""


class UModalTitle(Label):
    title_color = [1, 1, 1, 1]


class UModalDescription(Label):
    description_color = [0.7, 0.7, 0.7, 1]


class UModalHeaderTop(BoxLayout):
    """Container for title and close button"""
    pass


class UModalCloseButton(BoxLayout):
    def __init__(self, modal=None, **kwargs):
        super().__init__(**kwargs)
        self.modal = modal
        # Import local pour éviter les imports circulaires
        from kivyui.widgets.ubutton import UButton

        # Utiliser l'icône Lucide 'x' au lieu du caractère '×'
        self.close_btn = UButton(
            size_hint_x=None,
            width=32,
            color="stone",
            variant="ghost",
            icon="x",  # Icône Lucide
            text="",
            font_size="20sp",
        )
        self.close_btn.bind(on_release=self._close_modal)
        self.add_widget(self.close_btn)

    def _close_modal(self, *args):
        if self.modal:
            self.modal.dismiss()


class UModalHeader(BoxLayout):
    def __init__(self, modal=None, **kwargs):
        super().__init__(**kwargs)
        self.modal = modal


class UModalBody(BoxLayout):
    pass


class UModalFooter(BoxLayout):
    pass


class UModalContent(BoxLayout):
    color = StringProperty("stone")
    variant = StringProperty("elevated")
    radius = NumericProperty(12)
    show_border = BooleanProperty(False)
    scale_x = NumericProperty(1.0)
    scale_y = NumericProperty(1.0)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Create scale properties for animation
        from kivy.properties import NumericProperty
        if not hasattr(self, 'scale_x'):
            self.scale_x = 1.0
        if not hasattr(self, 'scale_y'):
            self.scale_y = 1.0

    def _get_radius_value(self):
        return self.radius

    radius_value = AliasProperty(_get_radius_value, None, bind=["radius"])

    def _get_background_color(self):
        """Background color with V2 color system"""
        color_dict = get_color_for_variant(self.color, self.variant)
        
        if self.variant == "outlined":
            # Outlined has dark background
            return [0.08, 0.08, 0.08, 1]
        elif self.variant == "elevated":
            # Elevated has slightly lighter background
            return [0.12, 0.12, 0.12, 1]
        else:
            # Soft and filled use system colors
            return color_dict.get('bg', [0.1, 0.1, 0.1, 1])

    background_color = AliasProperty(_get_background_color, None, bind=["color", "variant"])
    
    def _get_border_color(self):
        """Border color with V2 color system"""
        if self.variant == "outlined":
            color_dict = get_color_for_variant(self.color, 'solid')
            return color_dict.get('bg', [0.5, 0.5, 0.5, 1])
        return [0, 0, 0, 0]
    
    border_color = AliasProperty(_get_border_color, None, bind=["color", "variant"])


class UModal(ModalView):
    """
    Modal moderne inspiré de NuxtUI - V2
    
    Features:
    - Système de couleurs V2
    - Tailles prédéfinies (small, medium, large, full, fullscreen)
    - Variants (elevated, filled, outlined, soft)
    - Animations améliorées (fade + scale)
    - Icône dans le header
    - Actions prédéfinies (confirm/cancel)
    - Description optionnelle
    - Scroll automatique
    - Overlay configurable
    - Événements on_open, on_dismiss, on_confirm, on_cancel
    - Prevent dismiss
    """
    
    # Style
    color = StringProperty("primary")
    variant = OptionProperty("elevated", options=["elevated", "filled", "outlined", "soft"])
    size_preset = OptionProperty("medium", options=["small", "medium", "large", "full", "fullscreen", "custom"])
    
    # Taille (utilisé si size_preset='custom')
    modal_width = NumericProperty(400)
    modal_height = NumericProperty(300)
    
    # Contenu
    title = StringProperty("")
    description = StringProperty("")
    icon = StringProperty("")  # Icône Lucide dans le header
    
    # Comportement
    closable = BooleanProperty(True)
    prevent_dismiss = BooleanProperty(False)
    scrollable = BooleanProperty(False)
    
    # Actions
    show_actions = BooleanProperty(False)  # Afficher les boutons confirm/cancel
    confirm_text = StringProperty("Confirmer")
    cancel_text = StringProperty("Annuler")
    confirm_color = StringProperty("primary")
    
    # Animation
    animation_duration = NumericProperty(0.25)
    enable_scale_animation = BooleanProperty(True)
    
    # Overlay
    overlay_color = ListProperty([0, 0, 0, 0.6])
    
    # Callbacks
    on_confirm = ObjectProperty(None, allownone=True)
    on_cancel = ObjectProperty(None, allownone=True)
    
    # Events
    __events__ = ('on_modal_open', 'on_modal_dismiss', 'on_modal_confirm', 'on_modal_cancel')
    
    def __init__(self, **kwargs):
        # Extraire callbacks avant super().__init__
        self.on_confirm = kwargs.pop('on_confirm', None)
        self.on_cancel = kwargs.pop('on_cancel', None)
        
        # Extraire size_preset avant super().__init__
        size_preset = kwargs.pop('size', kwargs.get('size_preset', 'medium'))
        if size_preset != 'custom':
            kwargs['size_preset'] = size_preset
        
        # Configurer l'overlay avec la couleur personnalisée
        if "overlay_color" not in kwargs:
            kwargs["overlay_color"] = self.overlay_color
        
        super().__init__(**kwargs)
        
        # Appliquer la taille prédéfinie
        self._apply_size_preset()
        
        # Créer le contenu
        self.content_widget = UModalContent(color=self.color, variant=self.variant)
        self.content_widget.show_border = (self.variant == "outlined")
        self.add_widget(self.content_widget)
        
        # Header
        self.header = UModalHeader(modal=self)
        self.header_top = UModalHeaderTop()
        
        # Icône optionnelle
        if self.icon:
            from kivyui.widgets.ubutton import UButton
            icon_widget = UButton(
                left_icon=self.icon,
                text="",
                color=self.color,
                variant="ghost",
                size_hint_x=None,
                width=dp(40),
                disabled=True,  # Juste décoratif
            )
            self.header_top.add_widget(icon_widget)
        
        if self.title:
            self.title_label = UModalTitle(text=self.title)
            self.header_top.add_widget(self.title_label)
        
        if self.closable:
            self.close_button = UModalCloseButton(modal=self)
            self.header_top.add_widget(self.close_button)
        
        self.header.add_widget(self.header_top)
        
        # Description
        if self.description:
            self.description_label = UModalDescription(text=self.description)
            self.header.add_widget(self.description_label)
        
        self.content_widget.add_widget(self.header)
        
        # Body (avec scroll optionnel)
        if self.scrollable:
            self.body_scroll = ScrollView(do_scroll_x=False)
            self.body = UModalBody()
            self.body_scroll.add_widget(self.body)
            self.content_widget.add_widget(self.body_scroll)
        else:
            self.body = UModalBody()
            self.content_widget.add_widget(self.body)
        
        # Footer
        self.footer = UModalFooter()
        
        # Ajouter les boutons d'action si demandé
        if self.show_actions:
            from kivyui.widgets.ubutton import UButton
            
            # Bouton Cancel
            self.cancel_button = UButton(
                text=self.cancel_text,
                color=self.color,
                variant="ghost",
                size_variant="md",
            )
            self.cancel_button.bind(on_release=self._on_cancel_click)
            self.footer.add_widget(self.cancel_button)
            
            # Bouton Confirm
            self.confirm_button = UButton(
                text=self.confirm_text,
                color=self.confirm_color,
                variant="solid",
                size_variant="md",
            )
            self.confirm_button.bind(on_release=self._on_confirm_click)
            self.footer.add_widget(self.confirm_button)
        
        self.content_widget.add_widget(self.footer)
        
        # Bindings
        self.bind(title=self._update_title)
        self.bind(description=self._update_description)
        self.bind(color=self._update_color)
        self.bind(variant=self._update_variant)
        self.bind(size_preset=self._apply_size_preset)
    
    def _apply_size_preset(self, *args):
        """Apply predefined size with V2 presets"""
        sizes = {
            'small': (dp(320), dp(240)),
            'medium': (dp(480), dp(360)),
            'large': (dp(640), dp(480)),
            'full': (None, None),  # 95% of window
            'fullscreen': (None, None),  # 100% of window
        }
        
        if self.size_preset in sizes:
            width, height = sizes[self.size_preset]
            if self.size_preset == 'fullscreen':
                from kivy.core.window import Window
                self.modal_width = Window.width
                self.modal_height = Window.height
            elif self.size_preset == 'full':
                from kivy.core.window import Window
                self.modal_width = Window.width * 0.95
                self.modal_height = Window.height * 0.95
            else:
                self.modal_width = width
                self.modal_height = height
    
    def _update_title(self, *args):
        if hasattr(self, "title_label"):
            self.title_label.text = self.title
    
    def _update_description(self, *args):
        if hasattr(self, "description_label"):
            self.description_label.text = self.description
    
    def _update_color(self, *args):
        if hasattr(self, "content_widget"):
            self.content_widget.color = self.color
    
    def _update_variant(self, *args):
        if hasattr(self, "content_widget"):
            self.content_widget.variant = self.variant
            self.content_widget.show_border = (self.variant == "outlined")
    
    def open(self, *largs, **kwargs):
        """Open with animation"""
        # Set initial opacity
        self.opacity = 0
        if hasattr(self, 'content_widget'):
            self.content_widget.opacity = 0
        
        # Open the modal
        super().open(*largs, **kwargs)
        
        # Animate in
        Clock.schedule_once(lambda dt: self._animate_in(), 0)
        
        # Dispatch event
        self.dispatch('on_modal_open')
    
    def dismiss(self, *largs, **kwargs):
        """Dismiss with animation"""
        if self.animation_duration > 0:
            self._animate_out()
        else:
            super().dismiss(*largs, **kwargs)
            self.dispatch('on_modal_dismiss')
    
    def _animate_in(self):
        """Fade and scale in animation with V2 improvements"""
        # Fade in overlay
        anim_overlay = Animation(
            opacity=1,
            duration=self.animation_duration,
            t='out_cubic'
        )
        anim_overlay.start(self)
        
        # Fade in content with optional scale
        if hasattr(self, 'content_widget'):
            if self.enable_scale_animation:
                # Start from 95% scale
                self.content_widget.scale_x = 0.95
                self.content_widget.scale_y = 0.95
                anim_content = Animation(
                    opacity=1,
                    scale_x=1.0,
                    scale_y=1.0,
                    duration=self.animation_duration,
                    t='out_cubic'
                )
            else:
                anim_content = Animation(
                    opacity=1,
                    duration=self.animation_duration,
                    t='out_cubic'
                )
            anim_content.start(self.content_widget)
    
    def _animate_out(self):
        """Fade out animation with optional scale then dismiss"""
        # Fade out
        anim_overlay = Animation(
            opacity=0,
            duration=self.animation_duration * 0.7,
            t='in_cubic'
        )
        
        if hasattr(self, 'content_widget'):
            if self.enable_scale_animation:
                # Scale down to 95%
                anim_content = Animation(
                    opacity=0,
                    scale_x=0.95,
                    scale_y=0.95,
                    duration=self.animation_duration * 0.7,
                    t='in_cubic'
                )
            else:
                anim_content = Animation(
                    opacity=0,
                    duration=self.animation_duration * 0.7,
                    t='in_cubic'
                )
            anim_content.start(self.content_widget)
        
        anim_overlay.bind(on_complete=lambda *args: self._complete_dismiss())
        anim_overlay.start(self)
    
    def _complete_dismiss(self):
        """Complete the dismiss after animation"""
        super().dismiss()
        self.dispatch('on_modal_dismiss')
    
    def add_content(self, widget):
        """Ajouter du contenu au corps du modal"""
        self.body.add_widget(widget)
    
    def add_footer_button(self, button):
        """Ajouter un bouton au pied du modal"""
        self.footer.add_widget(button)
    
    def _on_confirm_click(self, *args):
        """Handle confirm button click"""
        self.dispatch('on_modal_confirm')
        if self.on_confirm and callable(self.on_confirm):
            self.on_confirm(self)
        self.dismiss()
    
    def _on_cancel_click(self, *args):
        """Handle cancel button click"""
        self.dispatch('on_modal_cancel')
        if self.on_cancel and callable(self.on_cancel):
            self.on_cancel(self)
        self.dismiss()
    
    # Event handlers (can be overridden)
    def on_modal_open(self):
        """Called when modal opens"""
        pass
    
    def on_modal_dismiss(self):
        """Called when modal dismisses"""
        pass
    
    def on_modal_confirm(self):
        """Called when confirm button is clicked"""
        pass
    
    def on_modal_cancel(self):
        """Called when cancel button is clicked"""
        pass


Builder.load_string(KV)
