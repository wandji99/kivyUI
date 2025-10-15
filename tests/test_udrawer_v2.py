"""
Test for UDrawer v2 - Modern drawer widget
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp

from kivyui.widgets.udrawer import UDrawer
from kivyui.widgets.ubutton import UButton
from kivyui.widgets.ucard import UCard


class TestUDrawerApp(App):
    def build(self):
        # Main layout
        root = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(16))
        
        # Title
        title = Label(
            text='UDrawer v2 - Modern Drawer Widget',
            size_hint_y=None,
            height=dp(40),
            font_size='20sp',
            bold=True
        )
        root.add_widget(title)
        
        # Test buttons grid
        grid = BoxLayout(orientation='vertical', spacing=dp(12))
        
        # Row 1: Position tests
        row1 = BoxLayout(spacing=dp(8), size_hint_y=None, height=dp(48))
        row1.add_widget(UButton(
            text="Left Drawer",
            icon="panel-left",
            color="blue",
            on_release=lambda x: self.show_drawer("left")
        ))
        row1.add_widget(UButton(
            text="Right Drawer",
            icon="panel-right",
            color="green",
            on_release=lambda x: self.show_drawer("right")
        ))
        row1.add_widget(UButton(
            text="Top Drawer",
            icon="panel-top",
            color="purple",
            on_release=lambda x: self.show_drawer("top")
        ))
        row1.add_widget(UButton(
            text="Bottom Drawer",
            icon="panel-bottom",
            color="orange",
            on_release=lambda x: self.show_drawer("bottom")
        ))
        grid.add_widget(row1)
        
        # Row 2: Theme tests
        row2 = BoxLayout(spacing=dp(8), size_hint_y=None, height=dp(48))
        row2.add_widget(UButton(
            text="Light Theme",
            icon="sun",
            variant="outline",
            color="amber",
            on_release=lambda x: self.show_drawer("right", ui="light")
        ))
        row2.add_widget(UButton(
            text="Dark Theme",
            icon="moon",
            variant="outline",
            color="indigo",
            on_release=lambda x: self.show_drawer("right", ui="dark")
        ))
        grid.add_widget(row2)
        
        # Row 3: Size tests
        row3 = BoxLayout(spacing=dp(8), size_hint_y=None, height=dp(48))
        row3.add_widget(UButton(
            text="Small (240dp)",
            icon="minimize-2",
            variant="soft",
            color="cyan",
            on_release=lambda x: self.show_drawer("right", width=240)
        ))
        row3.add_widget(UButton(
            text="Medium (320dp)",
            icon="square",
            variant="soft",
            color="teal",
            on_release=lambda x: self.show_drawer("right", width=320)
        ))
        row3.add_widget(UButton(
            text="Large (480dp)",
            icon="maximize-2",
            variant="soft",
            color="emerald",
            on_release=lambda x: self.show_drawer("right", width=480)
        ))
        grid.add_widget(row3)
        
        # Row 4: Feature tests
        row4 = BoxLayout(spacing=dp(8), size_hint_y=None, height=dp(48))
        row4.add_widget(UButton(
            text="No Overlay",
            icon="eye-off",
            variant="ghost",
            color="gray",
            on_release=lambda x: self.show_drawer("right", overlay=False)
        ))
        row4.add_widget(UButton(
            text="No Close Button",
            icon="x-circle",
            variant="ghost",
            color="red",
            on_release=lambda x: self.show_drawer("right", show_close_button=False)
        ))
        row4.add_widget(UButton(
            text="With Footer",
            icon="layout-panel-bottom",
            variant="ghost",
            color="violet",
            on_release=lambda x: self.show_drawer_with_footer()
        ))
        grid.add_widget(row4)
        
        # Row 5: Rich content test
        row5 = BoxLayout(spacing=dp(8), size_hint_y=None, height=dp(48))
        row5.add_widget(UButton(
            text="Rich Content Drawer",
            icon="layout-dashboard",
            color="pink",
            block=True,
            on_release=lambda x: self.show_rich_drawer()
        ))
        grid.add_widget(row5)
        
        root.add_widget(grid)
        
        # Info
        info = Label(
            text='Click buttons to test different drawer configurations\nPress ESC to close drawers',
            size_hint_y=None,
            height=dp(60),
            font_size='14sp',
            color=(0.6, 0.6, 0.6, 1)
        )
        root.add_widget(info)
        
        return root
    
    def show_drawer(self, side="right", **kwargs):
        """Show a basic drawer"""
        drawer = UDrawer(
            side=side,
            title=f"{side.capitalize()} Drawer",
            description="This is a test drawer with basic content",
            icon="menu",
            **kwargs
        )
        
        # Add some content
        content = BoxLayout(orientation='vertical', spacing=dp(12), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        for i in range(10):
            label = Label(
                text=f"Item {i + 1}",
                size_hint_y=None,
                height=dp(40),
                color=(0.3, 0.3, 0.3, 1) if kwargs.get('ui') == 'light' else (0.9, 0.9, 0.9, 1)
            )
            content.add_widget(label)
        
        drawer.add_content(content)
        drawer.open()
    
    def show_drawer_with_footer(self):
        """Show drawer with footer buttons"""
        drawer = UDrawer(
            side="right",
            title="Drawer with Footer",
            description="This drawer has action buttons in the footer",
            icon="settings",
            width=360
        )
        
        # Content
        content = Label(
            text="This is the main content area.\nThe footer contains action buttons.",
            size_hint_y=None,
            height=dp(100),
            color=(0.9, 0.9, 0.9, 1)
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
            on_release=lambda x: self.on_save(drawer)
        )
        
        drawer.add_footer(cancel_btn, save_btn)
        drawer.open()
    
    def show_rich_drawer(self):
        """Show drawer with rich content"""
        drawer = UDrawer(
            side="right",
            title="Dashboard",
            description="Overview of your account",
            icon="layout-dashboard",
            width=400,
            ui="dark"
        )
        
        # Rich content with cards
        content = BoxLayout(orientation='vertical', spacing=dp(16), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # Stats cards
        stats = [
            ("Users", "1,234", "user", "blue"),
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
            text="Close",
            variant="ghost",
            color="gray",
            block=True,
            on_release=lambda x: drawer.dismiss()
        )
        drawer.add_footer(close_btn)
        
        drawer.open()
    
    def on_save(self, drawer):
        """Handle save action"""
        print("Save clicked!")
        drawer.dismiss()


if __name__ == '__main__':
    TestUDrawerApp().run()
