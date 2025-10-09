"""
Data models for widget documentation system.

This module contains the dataclasses and utilities for representing
widget information extracted from the KivyUI codebase.
"""

from dataclasses import dataclass, field
from typing import List, Any, Optional, Dict
import json
from pathlib import Path


@dataclass
class ParameterInfo:
    """Information about a method parameter or event parameter."""
    name: str
    type: str
    description: str = ""
    default_value: Any = None
    required: bool = True


@dataclass
class PropertyInfo:
    """Information about a widget property."""
    name: str
    type: str
    description: str = ""
    default_value: Any = None
    possible_values: List[str] = field(default_factory=list)
    required: bool = False
    example_usage: str = ""
    
    def __post_init__(self):
        """Validate property information after initialization."""
        if not self.name:
            raise ValueError("Property name cannot be empty")
        if not self.type:
            raise ValueError("Property type cannot be empty")


@dataclass
class MethodInfo:
    """Information about a widget method."""
    name: str
    description: str = ""
    parameters: List[ParameterInfo] = field(default_factory=list)
    return_type: str = "None"
    return_description: str = ""
    example_usage: str = ""
    exceptions: List[str] = field(default_factory=list)
    
    def __post_init__(self):
        """Validate method information after initialization."""
        if not self.name:
            raise ValueError("Method name cannot be empty")


@dataclass
class EventInfo:
    """Information about a widget event."""
    name: str
    description: str = ""
    parameters: List[ParameterInfo] = field(default_factory=list)
    when_triggered: str = ""
    example_usage: str = ""
    
    def __post_init__(self):
        """Validate event information after initialization."""
        if not self.name:
            raise ValueError("Event name cannot be empty")


@dataclass
class ExampleInfo:
    """Information about a code example."""
    title: str
    description: str = ""
    code: str = ""
    category: str = "basic"  # 'basic', 'advanced', 'variant', 'event'
    dependencies: List[str] = field(default_factory=list)
    
    def __post_init__(self):
        """Validate example information after initialization."""
        if not self.title:
            raise ValueError("Example title cannot be empty")
        if self.category not in ['basic', 'advanced', 'variant', 'event']:
            raise ValueError(f"Invalid example category: {self.category}")


@dataclass
class WidgetInfo:
    """Complete information about a widget."""
    name: str
    class_name: str
    description: str = ""
    category: str = ""
    properties: List[PropertyInfo] = field(default_factory=list)
    methods: List[MethodInfo] = field(default_factory=list)
    events: List[EventInfo] = field(default_factory=list)
    variants: List[str] = field(default_factory=list)
    examples: List[ExampleInfo] = field(default_factory=list)
    limitations: List[str] = field(default_factory=list)
    best_practices: List[str] = field(default_factory=list)
    file_path: str = ""
    
    def __post_init__(self):
        """Validate widget information after initialization."""
        if not self.name:
            raise ValueError("Widget name cannot be empty")
        if not self.class_name:
            raise ValueError("Widget class name cannot be empty")
    
    def to_dict(self) -> Dict:
        """Convert widget info to dictionary for serialization."""
        def convert_dataclass(obj):
            if hasattr(obj, '__dataclass_fields__'):
                return {k: convert_dataclass(v) for k, v in obj.__dict__.items()}
            elif isinstance(obj, list):
                return [convert_dataclass(item) for item in obj]
            else:
                # Handle non-serializable objects
                try:
                    import json
                    json.dumps(obj)  # Test if serializable
                    return obj
                except (TypeError, ValueError):
                    # Convert non-serializable objects to string representation
                    return str(obj)
        
        return convert_dataclass(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'WidgetInfo':
        """Create widget info from dictionary."""
        # Convert nested dictionaries back to dataclasses
        properties = [PropertyInfo(**prop) for prop in data.get('properties', [])]
        
        methods = []
        for method_data in data.get('methods', []):
            parameters = [ParameterInfo(**param) for param in method_data.get('parameters', [])]
            method_data['parameters'] = parameters
            methods.append(MethodInfo(**method_data))
        
        events = []
        for event_data in data.get('events', []):
            parameters = [ParameterInfo(**param) for param in event_data.get('parameters', [])]
            event_data['parameters'] = parameters
            events.append(EventInfo(**event_data))
        
        examples = [ExampleInfo(**example) for example in data.get('examples', [])]
        
        # Update data with converted objects
        data.update({
            'properties': properties,
            'methods': methods,
            'events': events,
            'examples': examples
        })
        
        return cls(**data)
    
    def save_to_file(self, file_path: str) -> None:
        """Save widget info to JSON file."""
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(self.to_dict(), f, indent=2, ensure_ascii=False)
    
    @classmethod
    def load_from_file(cls, file_path: str) -> 'WidgetInfo':
        """Load widget info from JSON file."""
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return cls.from_dict(data)


class WidgetInfoValidator:
    """Utility class for validating widget information."""
    
    @staticmethod
    def validate_completeness(widget_info: WidgetInfo) -> List[str]:
        """Check if widget info is complete and return list of missing elements."""
        issues = []
        
        if not widget_info.description:
            issues.append("Missing widget description")
        
        if not widget_info.category:
            issues.append("Missing widget category")
        
        if not widget_info.properties:
            issues.append("No properties found")
        
        if not widget_info.examples:
            issues.append("No examples provided")
        
        # Check for properties without descriptions
        for prop in widget_info.properties:
            if not prop.description:
                issues.append(f"Property '{prop.name}' missing description")
        
        # Check for methods without descriptions
        for method in widget_info.methods:
            if not method.description:
                issues.append(f"Method '{method.name}' missing description")
        
        # Check for events without descriptions
        for event in widget_info.events:
            if not event.description:
                issues.append(f"Event '{event.name}' missing description")
        
        return issues
    
    @staticmethod
    def validate_examples(widget_info: WidgetInfo) -> List[str]:
        """Validate that examples are syntactically correct."""
        issues = []
        
        for example in widget_info.examples:
            if not example.code:
                issues.append(f"Example '{example.title}' has no code")
                continue
            
            try:
                compile(example.code, f"<example:{example.title}>", "exec")
            except SyntaxError as e:
                issues.append(f"Example '{example.title}' has syntax error: {e}")
        
        return issues


class WidgetInfoSerializer:
    """Utility class for serializing/deserializing widget information."""
    
    @staticmethod
    def serialize_to_json(widget_info: WidgetInfo, file_path: str) -> None:
        """Serialize widget info to JSON file."""
        widget_info.save_to_file(file_path)
    
    @staticmethod
    def deserialize_from_json(file_path: str) -> WidgetInfo:
        """Deserialize widget info from JSON file."""
        return WidgetInfo.load_from_file(file_path)
    
    @staticmethod
    def serialize_multiple(widget_infos: List[WidgetInfo], directory: str) -> None:
        """Serialize multiple widget infos to separate JSON files."""
        Path(directory).mkdir(parents=True, exist_ok=True)
        
        for widget_info in widget_infos:
            file_path = Path(directory) / f"{widget_info.class_name.lower()}.json"
            widget_info.save_to_file(str(file_path))
    
    @staticmethod
    def deserialize_multiple(directory: str) -> List[WidgetInfo]:
        """Deserialize multiple widget infos from JSON files in directory."""
        widget_infos = []
        directory_path = Path(directory)
        
        if not directory_path.exists():
            return widget_infos
        
        for json_file in directory_path.glob("*.json"):
            try:
                widget_info = WidgetInfo.load_from_file(str(json_file))
                widget_infos.append(widget_info)
            except Exception as e:
                print(f"Error loading {json_file}: {e}")
        
        return widget_infos