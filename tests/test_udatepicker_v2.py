"""
Test UDatePicker V2 - Modern date picker with NuxtUI inspiration
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp
from datetime import datetime, timedelta

from kivyui.widgets.udatepicker_v2 import UDatePickerV2


class UDatePickerV2TestApp(App):
    def build(self):
        root = BoxLayout(orientation="vertical", padding=dp(30), spacing=dp(20))

        # Title
        root.add_widget(
            Label(
                text="🗓️ UDatePicker V2 - Modern Calendar",
                size_hint_y=None,
                height=dp(50),
                font_size="24sp",
                bold=True,
            )
        )

        # Section 1: Single date selection
        root.add_widget(
            Label(
                text="1. Single Date Selection",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        picker_single = UDatePickerV2(
            color="primary",
            mode="single",
            placeholder="Select a date",
        )

        def on_date_select(instance, selected_date):
            print(f"✅ Date selected: {selected_date}")
            self.result_label.text = f"Selected: {selected_date.strftime('%d %B %Y')}"

        picker_single.bind(on_date_select=on_date_select)
        root.add_widget(picker_single)

        # Section 2: Range selection
        root.add_widget(
            Label(
                text="2. Date Range Selection",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        picker_range = UDatePickerV2(
            color="blue",
            mode="range",
            placeholder="Select date range",
        )

        def on_range_select(instance, start_date, end_date):
            print(f"✅ Range selected: {start_date} to {end_date}")
            days = (end_date - start_date).days + 1
            self.result_label.text = (
                f"Range: {start_date.strftime('%d %b')} - "
                f"{end_date.strftime('%d %b %Y')} ({days} days)"
            )

        picker_range.bind(on_range_select=on_range_select)
        root.add_widget(picker_range)

        # Section 3: With constraints
        root.add_widget(
            Label(
                text="3. With Min/Max Constraints",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        today = datetime.now()
        min_date = today - timedelta(days=7)
        max_date = today + timedelta(days=30)

        picker_constrained = UDatePickerV2(
            color="green",
            mode="single",
            placeholder="Last 7 days to next 30 days",
            min_date=min_date,
            max_date=max_date,
        )

        picker_constrained.bind(on_date_select=on_date_select)
        root.add_widget(picker_constrained)

        # Section 4: Different colors
        root.add_widget(
            Label(
                text="4. Different Colors",
                size_hint_y=None,
                height=dp(30),
                font_size="16sp",
                bold=True,
                halign="left",
            )
        )

        colors_box = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(10))

        for color in ["purple", "orange", "pink"]:
            picker = UDatePickerV2(
                color=color,
                mode="single",
                placeholder=color.capitalize(),
            )
            picker.bind(on_date_select=on_date_select)
            colors_box.add_widget(picker)

        root.add_widget(colors_box)

        # Result label
        self.result_label = Label(
            text="Select a date to see the result",
            size_hint_y=None,
            height=dp(40),
            font_size="14sp",
            color=(0.7, 0.7, 0.7, 1),
        )
        root.add_widget(self.result_label)

        # Instructions
        root.add_widget(
            Label(
                text="Features:\n"
                "• Click month/year to switch views\n"
                "• Use arrows to navigate\n"
                "• Range mode: click start, then end date\n"
                "• Today is highlighted with outline",
                size_hint_y=None,
                height=dp(100),
                font_size="12sp",
                color=(0.6, 0.6, 0.6, 1),
                halign="left",
            )
        )

        return root


if __name__ == "__main__":
    UDatePickerV2TestApp().run()
