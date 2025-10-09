"""
Widget analyzer for extracting metadata from KivyUI widget classes.

This module provides the WidgetAnalyzer class that inspects widget source code
to extract properties, methods, events, and other metadata.
"""

import ast
import inspect
import importlib.util
import sys
from pathlib import Path
from typing import List, Dict, Any, Optional, Type, Union
import re

from kivy.properties import (
    StringProperty, NumericProperty, BooleanProperty, 
    ListProperty, DictProperty, AliasProperty, ObjectProperty,
    OptionProperty, ReferenceListProperty, VariableListProperty
)

from widget_models import (
    WidgetInfo, PropertyInfo, MethodInfo, EventInfo, 
    ParameterInfo, ExampleInfo
)


class WidgetAnalyzer:
    """Analyzes widget classes to extract documentation metadata."""
    
    # Map Kivy property types to string representations
    PROPERTY_TYPE_MAP = {
        StringProperty: "StringProperty",
        NumericProperty: "NumericProperty", 
        BooleanProperty: "BooleanProperty",
        ListProperty: "ListProperty",
        DictProperty: "DictProperty",
        AliasProperty: "AliasProperty",
        ObjectProperty: "ObjectProperty",
        OptionProperty: "OptionProperty",
        ReferenceListProperty: "ReferenceListProperty",
        VariableListProperty: "VariableListProperty"
    }
    
    def __init__(self):
        self.widget_categories = {
            'UButton': 'Form Controls',
            'UTextInput': 'Form Controls', 
            'USelect': 'Form Controls',
            'UCheckbox': 'Form Controls',
            'USlider': 'Form Controls',
            'UToggle': 'Form Controls',
            'UCard': 'Layout',
            'UModal': 'Layout',
            'UTabs': 'Layout',
            'UAlert': 'Feedback',
            'UBadge': 'Feedback',
            'UDataTable': 'Data Display',
            'DatePicker': 'Data Display',
            'UDropDown': 'Navigation'
        }
    
    def analyze_widget_file(self, file_path: str) -> Optional[WidgetInfo]:
        """Analyze a widget file and extract all widget information."""
        try:
            # Load the module
            spec = importlib.util.spec_from_file_location("widget_module", file_path)
            if spec is None or spec.loader is None:
                return None
                
            module = importlib.util.module_from_spec(spec)
            sys.modules["widget_module"] = module
            spec.loader.exec_module(module)
            
            # Find the main widget class (usually the one that starts with 'U' and doesn't have 'Header', 'Footer', etc.)
            widget_classes = []
            for name, obj in inspect.getmembers(module, inspect.isclass):
                if (name.startswith('U') and 
                    not any(suffix in name for suffix in ['Header', 'Footer', 'Content', 'Title', 'Description']) and
                    hasattr(obj, '__module__') and obj.__module__ == module.__name__):
                    widget_classes.append((name, obj))
            
            if not widget_classes:
                return None
            
            # Take the first main widget class found
            class_name, widget_class = widget_classes[0]
            
            return self.analyze_widget_class(widget_class, file_path)
            
        except Exception as e:
            print(f"Error analyzing widget file {file_path}: {e}")
            return None
    
    def analyze_widget_class(self, widget_class: Type, file_path: str = "") -> WidgetInfo:
        """Analyze a widget class and extract all information."""
        class_name = widget_class.__name__
        
        # Extract basic information
        widget_info = WidgetInfo(
            name=class_name,
            class_name=class_name,
            description=self._extract_class_description(widget_class),
            category=self.widget_categories.get(class_name, "Other"),
            file_path=file_path
        )
        
        # Extract properties
        widget_info.properties = self.extract_properties(widget_class)
        
        # Extract methods
        widget_info.methods = self.extract_methods(widget_class)
        
        # Extract events
        widget_info.events = self.extract_events(widget_class)
        
        # Extract variants from properties or source code
        widget_info.variants = self._extract_variants(widget_class)
        
        # Generate basic examples
        widget_info.examples = self._generate_basic_examples(widget_info)
        
        return widget_info
    
    def extract_properties(self, widget_class: Type) -> List[PropertyInfo]:
        """Extract Kivy properties from widget class."""
        properties = []
        
        # Get all class attributes
        for name, value in inspect.getmembers(widget_class):
            if name.startswith('_'):
                continue
                
            # Check if it's a Kivy property
            property_type = self._get_property_type(value)
            if property_type:
                prop_info = PropertyInfo(
                    name=name,
                    type=property_type,
                    description=self._extract_property_description(widget_class, name),
                    default_value=self._get_property_default(value),
                    possible_values=self._get_property_options(value),
                    example_usage=self._generate_property_example(name, property_type)
                )
                properties.append(prop_info)
        
        return properties
    
    def extract_methods(self, widget_class: Type) -> List[MethodInfo]:
        """Extract public methods from widget class."""
        methods = []
        
        for name, method in inspect.getmembers(widget_class, inspect.ismethod):
            if name.startswith('_') or name in ['bind', 'unbind', 'dispatch']:
                continue
            
            method_info = MethodInfo(
                name=name,
                description=self._extract_method_description(method),
                parameters=self._extract_method_parameters(method),
                return_type=self._extract_return_type(method),
                example_usage=self._generate_method_example(name, method)
            )
            methods.append(method_info)
        
        # Also check for callable functions (not just methods)
        for name, func in inspect.getmembers(widget_class, inspect.isfunction):
            if name.startswith('_'):
                continue
                
            method_info = MethodInfo(
                name=name,
                description=self._extract_method_description(func),
                parameters=self._extract_method_parameters(func),
                return_type=self._extract_return_type(func),
                example_usage=self._generate_method_example(name, func)
            )
            methods.append(method_info)
        
        return methods
    
    def extract_events(self, widget_class: Type) -> List[EventInfo]:
        """Extract events and callbacks from widget class."""
        events = []
        
        # Look for event-related methods and properties
        for name, value in inspect.getmembers(widget_class):
            if name.startswith('on_'):
                event_info = EventInfo(
                    name=name,
                    description=self._extract_event_description(widget_class, name),
                    parameters=self._extract_event_parameters(value),
                    when_triggered=self._extract_event_trigger_condition(name),
                    example_usage=self._generate_event_example(name)
                )
                events.append(event_info)
        
        # Add common Kivy events if not already present
        common_events = ['on_press', 'on_release', 'on_touch_down', 'on_touch_up']
        existing_event_names = [e.name for e in events]
        
        for event_name in common_events:
            if event_name not in existing_event_names and hasattr(widget_class, event_name):
                event_info = EventInfo(
                    name=event_name,
                    description=f"Triggered when {event_name.replace('on_', '').replace('_', ' ')} occurs",
                    parameters=[ParameterInfo(name="widget", type="Widget", description="The widget instance")],
                    when_triggered=f"When {event_name.replace('on_', '').replace('_', ' ')} occurs",
                    example_usage=self._generate_event_example(event_name)
                )
                events.append(event_info)
        
        return events
    
    def _get_property_type(self, value: Any) -> Optional[str]:
        """Determine if a value is a Kivy property and return its type."""
        for prop_class, type_name in self.PROPERTY_TYPE_MAP.items():
            if isinstance(value, prop_class):
                return type_name
        return None
    
    def _get_property_default(self, prop: Any) -> Any:
        """Extract default value from a Kivy property."""
        try:
            if hasattr(prop, 'defaultvalue'):
                return prop.defaultvalue
            elif hasattr(prop, 'default'):
                return prop.default
        except:
            pass
        return None
    
    def _get_property_options(self, prop: Any) -> List[str]:
        """Extract possible values from OptionProperty."""
        if hasattr(prop, 'options'):
            return list(prop.options)
        return []
    
    def _extract_class_description(self, widget_class: Type) -> str:
        """Extract description from class docstring."""
        doc = inspect.getdoc(widget_class)
        if doc:
            # Take first line or paragraph
            return doc.split('\n\n')[0].strip()
        return f"A {widget_class.__name__} widget for KivyUI applications."
    
    def _extract_property_description(self, widget_class: Type, prop_name: str) -> str:
        """Extract property description from docstring or comments."""
        # Try to find property documentation in class docstring
        doc = inspect.getdoc(widget_class)
        if doc and prop_name in doc:
            # Simple extraction - could be improved with better parsing
            lines = doc.split('\n')
            for i, line in enumerate(lines):
                if prop_name in line and ':' in line:
                    return line.split(':', 1)[1].strip()
        
        # Generate default description based on property name
        return f"The {prop_name} property of the widget."
    
    def _extract_method_description(self, method: Any) -> str:
        """Extract method description from docstring."""
        doc = inspect.getdoc(method)
        if doc:
            return doc.split('\n\n')[0].strip()
        return f"Method {method.__name__}."
    
    def _extract_method_parameters(self, method: Any) -> List[ParameterInfo]:
        """Extract method parameters."""
        parameters = []
        try:
            sig = inspect.signature(method)
            for param_name, param in sig.parameters.items():
                if param_name == 'self':
                    continue
                    
                param_info = ParameterInfo(
                    name=param_name,
                    type=str(param.annotation) if param.annotation != inspect.Parameter.empty else "Any",
                    default_value=param.default if param.default != inspect.Parameter.empty else None,
                    required=param.default == inspect.Parameter.empty
                )
                parameters.append(param_info)
        except Exception:
            pass
        
        return parameters
    
    def _extract_return_type(self, method: Any) -> str:
        """Extract method return type."""
        try:
            sig = inspect.signature(method)
            if sig.return_annotation != inspect.Signature.empty:
                return str(sig.return_annotation)
        except Exception:
            pass
        return "None"
    
    def _extract_event_description(self, widget_class: Type, event_name: str) -> str:
        """Extract event description."""
        return f"Event triggered {event_name.replace('on_', 'when ').replace('_', ' ')}."
    
    def _extract_event_parameters(self, event_method: Any) -> List[ParameterInfo]:
        """Extract event callback parameters."""
        parameters = [
            ParameterInfo(name="widget", type="Widget", description="The widget instance")
        ]
        
        # Add common event parameters based on event name
        if hasattr(event_method, '__name__'):
            event_name = event_method.__name__
            if 'touch' in event_name:
                parameters.append(
                    ParameterInfo(name="touch", type="Touch", description="Touch event information")
                )
        
        return parameters
    
    def _extract_event_trigger_condition(self, event_name: str) -> str:
        """Generate when the event is triggered."""
        triggers = {
            'on_press': 'When the widget is pressed',
            'on_release': 'When the widget is released after being pressed',
            'on_touch_down': 'When a touch event begins on the widget',
            'on_touch_up': 'When a touch event ends on the widget',
            'on_enter': 'When the mouse cursor enters the widget area',
            'on_leave': 'When the mouse cursor leaves the widget area'
        }
        return triggers.get(event_name, f"When {event_name.replace('on_', '').replace('_', ' ')} occurs")
    
    def _extract_variants(self, widget_class: Type) -> List[str]:
        """Extract widget variants from properties or source code."""
        variants = []
        
        # Check for variant property
        if hasattr(widget_class, 'variant'):
            variant_prop = getattr(widget_class, 'variant')
            if hasattr(variant_prop, 'options'):
                variants = list(variant_prop.options)
        
        # Common variants for UI widgets
        if not variants:
            variants = ['solid', 'outline', 'ghost', 'soft']
        
        return variants
    
    def _generate_property_example(self, prop_name: str, prop_type: str) -> str:
        """Generate example usage for a property."""
        examples = {
            'StringProperty': f'widget.{prop_name} = "example_value"',
            'BooleanProperty': f'widget.{prop_name} = True',
            'NumericProperty': f'widget.{prop_name} = 42',
            'ListProperty': f'widget.{prop_name} = [1, 2, 3]'
        }
        return examples.get(prop_type, f'widget.{prop_name} = value')
    
    def _generate_method_example(self, method_name: str, method: Any) -> str:
        """Generate example usage for a method."""
        return f'widget.{method_name}()'
    
    def _generate_event_example(self, event_name: str) -> str:
        """Generate example usage for an event."""
        return f'''def callback(widget, *args):
    print(f"{event_name} triggered")

widget.bind({event_name}=callback)'''
    
    def _generate_basic_examples(self, widget_info: WidgetInfo) -> List[ExampleInfo]:
        """Generate basic examples for the widget."""
        examples = []
        
        # Basic usage example
        basic_code = f"""from kivyui.widgets import {widget_info.class_name}

# Create widget instance
widget = {widget_info.class_name}()"""
        
        # Add property examples if available
        if widget_info.properties:
            basic_code += "\n\n# Set properties"
            for prop in widget_info.properties[:3]:  # First 3 properties
                if prop.default_value is not None:
                    basic_code += f"\nwidget.{prop.name} = {repr(prop.default_value)}"
        
        examples.append(ExampleInfo(
            title="Basic Usage",
            description=f"Basic example of creating and using {widget_info.name}",
            code=basic_code,
            category="basic"
        ))
        
        return examples