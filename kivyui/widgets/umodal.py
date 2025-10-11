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
)
from kivy.animation import Animation
from kivy.clock import Clock
from kivyui.data.colors import colors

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

<UModalHeader>:
    size_hint_y: None
    height: self.minimum_height if self.children else 0
    orientation: 'vertical'
    padding: [24, 20, 24, 16]
    spacing: 8

<UModalHeaderTop>:
    size_hint_y: None
    height: self.minimum_height
    orientation: 'horizontal'
    spacing: 12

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
    padding: [24, 0, 24, 20]

<UModalFooter>:
    size_hint_y: None
    height: self.minimum_height if self.children else 0
    orientation: 'horizontal'
    padding: [24, 16, 24, 20]
    spacing: 10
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

    def _get_radius_value(self):
        return self.radius

    radius_value = AliasProperty(_get_radius_value, None, bind=["radius"])

    def _get_background_color(self):
        """Background color based on variant"""
        if self.variant == "filled":
            color_data = colors.get(self.color, colors["stone"])
            base = color_data.get("fill", [0.5, 0.5, 0.5, 1])
            return [base[0], base[1], base[2], 0.1]
        else:
            return [0.1, 0.1, 0.1, 1]  # Dark background

    background_color = AliasProperty(_get_background_color, None, bind=["color", "variant"])
    
    def _get_border_color(self):
        """Border color for outlined variant"""
        if self.variant == "outlined":
            color_data = colors.get(self.color, colors["stone"])
            return color_data.get("fill", [0.5, 0.5, 0.5, 1])
        return [0, 0, 0, 0]
    
    border_color = AliasProperty(_get_border_color, None, bind=["color", "variant"])


class UModal(ModalView):
    """
    Modal moderne inspiré de NuxtUI
    
    Features:
    - Tailles prédéfinies (small, medium, large, full)
    - Variants (elevated, filled, outlined)
    - Animations d'ouverture/fermeture
    - Description optionnelle
    - Scroll automatique
    - Événements on_open, on_dismiss
    - Prevent dismiss
    """
    
    # Style
    color = StringProperty("stone")
    variant = OptionProperty("elevated", options=["elevated", "filled", "outlined"])
    size_preset = OptionProperty("medium", options=["small", "medium", "large", "full", "custom"])
    
    # Taille (utilisé si size_preset='custom')
    modal_width = NumericProperty(400)
    modal_height = NumericProperty(300)
    
    # Contenu
    title = StringProperty("")
    description = StringProperty("")
    
    # Comportement
    closable = BooleanProperty(True)
    prevent_dismiss = BooleanProperty(False)
    scrollable = BooleanProperty(False)
    
    # Animation
    animation_duration = NumericProperty(0.25)
    
    # Events
    __events__ = ('on_modal_open', 'on_modal_dismiss')
    
    def __init__(self, **kwargs):
        # Extraire size_preset avant super().__init__
        size_preset = kwargs.pop('size', kwargs.get('size_preset', 'medium'))
        if size_preset != 'custom':
            kwargs['size_preset'] = size_preset
        
        # Configurer l'overlay avant l'initialisation
        if "overlay_color" not in kwargs:
            kwargs["overlay_color"] = [0, 0, 0, 0.5]
        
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
        self.content_widget.add_widget(self.footer)
        
        # Bindings
        self.bind(title=self._update_title)
        self.bind(description=self._update_description)
        self.bind(color=self._update_color)
        self.bind(variant=self._update_variant)
        self.bind(size_preset=self._apply_size_preset)
    
    def _apply_size_preset(self, *args):
        """Apply predefined size"""
        sizes = {
            'small': (300, 200),
            'medium': (400, 300),
            'large': (600, 400),
            'full': (None, None),  # Will be set to window size
        }
        
        if self.size_preset in sizes:
            width, height = sizes[self.size_preset]
            if self.size_preset == 'full':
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
        """Fade and scale in animation"""
        # Fade in overlay
        anim_overlay = Animation(
            opacity=1,
            duration=self.animation_duration,
            t='out_cubic'
        )
        anim_overlay.start(self)
        
        # Fade in content
        if hasattr(self, 'content_widget'):
            anim_content = Animation(
                opacity=1,
                duration=self.animation_duration,
                t='out_cubic'
            )
            anim_content.start(self.content_widget)
    
    def _animate_out(self):
        """Fade out animation then dismiss"""
        # Fade out
        anim_overlay = Animation(
            opacity=0,
            duration=self.animation_duration * 0.7,
            t='in_cubic'
        )
        
        if hasattr(self, 'content_widget'):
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
    
    # Event handlers (can be overridden)
    def on_modal_open(self):
        """Called when modal opens"""
        pass
    
    def on_modal_dismiss(self):
        """Called when modal dismisses"""
        pass


Builder.load_string(KV)
