"""
UDrawer v2 Showcase - Démonstration des fonctionnalités
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets.udrawer import UDrawer
from kivyui.widgets.ubutton import UButton
from kivyui.widgets.ucard import UCard


class UDrawerShowcaseApp(App):
    """Showcase app for UDrawer v2"""
    
    def build(self):
        # Main container
        root = BoxLayout(orientation='vertical', padding=dp(24), spacing=dp(20))
        
        # Title section
        title_box = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(80), spacing=dp(8))
        title = Label(
            text='UDrawer v2 Showcase',
            size_hint_y=None,
            height=dp(40),
            font_size='24sp',
            bold=True,
            color=(0.1, 0.1, 0.1, 1)
        )
        subtitle = Label(
            text='Modern drawer/sidebar widget inspired by NuxtUI',
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            color=(0.5, 0.5, 0.5, 1)
        )
        title_box.add_widget(title)
        title_box.add_widget(subtitle)
        root.add_widget(title_box)
        
        # Demo sections
        sections = BoxLayout(orientation='vertical', spacing=dp(16))
        
        # Section 1: Positions
        sections.add_widget(self._create_section(
            "Positions",
            "Drawers can appear from any side",
            [
                ("Left", "panel-left", "blue", lambda: self.show_position_drawer("left")),
                ("Right", "panel-right", "green", lambda: self.show_position_drawer("right")),
                ("Top", "panel-top", "purple", lambda: self.show_position_drawer("top")),
                ("Bottom", "panel-bottom", "orange", lambda: self.show_position_drawer("bottom")),
            ]
        ))
        
        # Section 2: Themes
        sections.add_widget(self._create_section(
            "Themes",
            "Light and dark mode support",
            [
                ("Light Theme", "sun", "amber", lambda: self.show_theme_drawer("light")),
                ("Dark Theme", "moon", "indigo", lambda: self.show_theme_drawer("dark")),
            ]
        ))
        
        # Section 3: Sizes
        sections.add_widget(self._create_section(
            "Sizes",
            "Configurable width and height",
            [
                ("Small (240dp)", "minimize-2", "cyan", lambda: self.show_size_drawer(240)),
                ("Medium (320dp)", "square", "teal", lambda: self.show_size_drawer(320)),
                ("Large (480dp)", "maximize-2", "emerald", lambda: self.show_size_drawer(480)),
            ]
        ))
        
        # Section 4: Features
        sections.add_widget(self._create_section(
            "Features",
            "Advanced functionality",
            [
                ("With Footer", "layout-panel-bottom", "violet", self.show_footer_drawer),
                ("No Overlay", "eye-off", "gray", self.show_no_overlay_drawer),
                ("Rich Content", "layout-dashboard", "pink", self.show_rich_drawer),
            ]
        ))
        
        root.add_widget(sections)
        
        # Footer info
        info = Label(
            text='Press ESC to close drawers • Click overlay to dismiss',
            size_hint_y=None,
            height=dp(40),
            font_size='14sp',
            color=(0.6, 0.6, 0.6, 1)
        )
        root.add_widget(info)
        
        return root
    
    def _create_section(self, title, description, buttons):
        """Create a demo section"""
        section = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(120),
            spacing=dp(8)
        )
        
        # Section header
        header = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(50), spacing=dp(4))
        header.add_widget(Label(
            text=title,
            size_hint_y=None,
            height=dp(24),
            font_size='18sp',
            bold=True,
            color=(0.2, 0.2, 0.2, 1),
            halign='left',
            text_size=(None, None)
        ))
        header.add_widget(Label(
            text=description,
            size_hint_y=None,
            height=dp(20),
            font_size='14sp',
            color=(0.5, 0.5, 0.5, 1),
            halign='left',
            text_size=(None, None)
        ))
        section.add_widget(header)
        
        # Buttons
        btn_row = GridLayout(cols=len(buttons), spacing=dp(8), size_hint_y=None, height=dp(48))
        for text, icon, color, callback in buttons:
            btn = UButton(
                text=text,
                icon=icon,
                color=color,
                variant="outline",
                on_release=lambda x, cb=callback: cb()
            )
            btn_row.add_widget(btn)
        section.add_widget(btn_row)
        
        return section
    
    def show_position_drawer(self, side):
        """Show drawer from specific side"""
        drawer = UDrawer(
            side=side,
            title=f"{side.capitalize()} Drawer",
            description=f"Drawer sliding from the {side}",
            icon="arrow-right" if side == "left" else "arrow-left" if side == "right" else "arrow-down" if side == "top" else "arrow-up",
            width=320 if side in ["left", "right"] else 800,
            height=400 if side in ["top", "bottom"] else 600
        )
        
        content = self._create_sample_content(f"This drawer slides from the {side} side.")
        drawer.add_content(content)
        drawer.open()
    
    def show_theme_drawer(self, theme):
        """Show drawer with specific theme"""
        drawer = UDrawer(
            side="right",
            title=f"{theme.capitalize()} Theme",
            description="Theme demonstration",
            icon="sun" if theme == "light" else "moon",
            ui=theme,
            width=360
        )
        
        content = self._create_sample_content(
            f"This drawer uses the {theme} theme.\n\n"
            f"Notice the different colors for:\n"
            f"• Background\n"
            f"• Text\n"
            f"• Dividers\n"
            f"• Icons"
        )
        drawer.add_content(content)
        drawer.open()
    
    def show_size_drawer(self, width):
        """Show drawer with specific width"""
        drawer = UDrawer(
            side="right",
            title=f"Width: {width}dp",
            description="Custom size demonstration",
            icon="ruler",
            width=width
        )
        
        content = self._create_sample_content(
            f"This drawer has a width of {width}dp.\n\n"
            f"You can customize the width for left/right drawers\n"
            f"and height for top/bottom drawers."
        )
        drawer.add_content(content)
        drawer.open()
    
    def show_footer_drawer(self):
        """Show drawer with footer buttons"""
        drawer = UDrawer(
            side="right",
            title="Drawer with Footer",
            description="Action buttons in footer",
            icon="layout-panel-bottom",
            width=380
        )
        
        content = self._create_sample_content(
            "This drawer has action buttons in the footer.\n\n"
            "This is useful for forms, confirmations,\n"
            "or any action that requires user input."
        )
        drawer.add_content(content)
        
        # Footer buttons
        cancel_btn = UButton(
            text="Cancel",
            variant="outline",
            color="gray",
            on_release=lambda x: drawer.dismiss()
        )
        save_btn = UButton(
            text="Save Changes",
            icon="check",
            color="green",
            on_release=lambda x: self._on_save(drawer)
        )
        
        drawer.add_footer(cancel_btn, save_btn)
        drawer.open()
    
    def show_no_overlay_drawer(self):
        """Show drawer without overlay"""
        drawer = UDrawer(
            side="right",
            title="No Overlay",
            description="Drawer without backdrop",
            icon="eye-off",
            overlay=False,
            width=320
        )
        
        content = self._create_sample_content(
            "This drawer has no backdrop overlay.\n\n"
            "You can still interact with the content behind it.\n\n"
            "Use close_on_overlay=False to prevent\n"
            "closing when clicking outside."
        )
        drawer.add_content(content)
        drawer.open()
    
    def show_rich_drawer(self):
        """Show drawer with rich content"""
        drawer = UDrawer(
            side="right",
            title="Dashboard",
            description="Rich content example",
            icon="layout-dashboard",
            width=420,
            ui="dark"
        )
        
        # Rich content with cards
        content = BoxLayout(orientation='vertical', spacing=dp(16), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # Stats section
        stats_label = Label(
            text="Statistics",
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(0.9, 0.9, 0.9, 1),
            halign='left',
            text_size=(None, None)
        )
        content.add_widget(stats_label)
        
        # Stats cards
        stats = [
            ("Total Users", "1,234", "users", "blue"),
            ("Revenue", "$12.5K", "dollar-sign", "green"),
            ("Orders", "456", "shopping-cart", "purple"),
            ("Growth", "+23%", "trending-up", "emerald"),
        ]
        
        for title, value, icon, color in stats:
            card = UCard(
                title=title,
                description=value,
                color=color,
                size_hint_y=None,
                height=dp(80)
            )
            content.add_widget(card)
        
        # Actions section
        actions_label = Label(
            text="Quick Actions",
            size_hint_y=None,
            height=dp(30),
            font_size='16sp',
            bold=True,
            color=(0.9, 0.9, 0.9, 1),
            halign='left',
            text_size=(None, None)
        )
        content.add_widget(actions_label)
        
        # Action buttons
        actions = BoxLayout(spacing=dp(8), size_hint_y=None, height=dp(48))
        actions.add_widget(UButton(
            text="View Details",
            icon="eye",
            variant="outline",
            color="blue",
            block=True
        ))
        actions.add_widget(UButton(
            text="Export",
            icon="download",
            variant="outline",
            color="green",
            block=True
        ))
        content.add_widget(actions)
        
        drawer.add_content(content)
        
        # Footer
        close_btn = UButton(
            text="Close Dashboard",
            variant="ghost",
            color="gray",
            block=True,
            on_release=lambda x: drawer.dismiss()
        )
        drawer.add_footer(close_btn)
        
        drawer.open()
    
    def _create_sample_content(self, text):
        """Create sample content for drawer"""
        content = BoxLayout(orientation='vertical', spacing=dp(12), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        label = Label(
            text=text,
            size_hint_y=None,
            height=dp(200),
            font_size='15sp',
            color=(0.3, 0.3, 0.3, 1),
            halign='left',
            valign='top',
            text_size=(None, None),
            padding=(dp(10), dp(10))
        )
        content.add_widget(label)
        
        return content
    
    def _on_save(self, drawer):
        """Handle save action"""
        print("✓ Changes saved!")
        drawer.dismiss()


if __name__ == '__main__':
    UDrawerShowcaseApp().run()
