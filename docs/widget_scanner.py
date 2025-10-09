"""
Widget scanner for automatically discovering and analyzing all KivyUI widgets.

This module provides functionality to scan the kivyui/widgets directory,
discover all widget files, and extract metadata from each widget.
"""

import os
import sys
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import traceback
import json

# Add the project root to Python path to import kivyui modules
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from docs.widget_analyzer import WidgetAnalyzer
from docs.widget_models import WidgetInfo, WidgetInfoSerializer


class WidgetScanner:
    """Scans and analyzes all widgets in the KivyUI library."""
    
    def __init__(self, widgets_directory: str = "kivyui/widgets"):
        """
        Initialize the widget scanner.
        
        Args:
            widgets_directory: Path to the widgets directory relative to project root
        """
        self.widgets_directory = Path(project_root) / widgets_directory
        self.analyzer = WidgetAnalyzer()
        self.scan_results = {}
        self.errors = []
    
    def discover_widget_files(self) -> List[Path]:
        """
        Discover all Python files in the widgets directory.
        
        Returns:
            List of Path objects for widget files
        """
        widget_files = []
        
        if not self.widgets_directory.exists():
            self.errors.append(f"Widgets directory not found: {self.widgets_directory}")
            return widget_files
        
        # Find all .py files except __init__.py
        for file_path in self.widgets_directory.glob("*.py"):
            if file_path.name != "__init__.py":
                widget_files.append(file_path)
        
        return sorted(widget_files)
    
    def analyze_all_widgets(self) -> Dict[str, WidgetInfo]:
        """
        Analyze all discovered widget files.
        
        Returns:
            Dictionary mapping widget names to WidgetInfo objects
        """
        widget_files = self.discover_widget_files()
        analyzed_widgets = {}
        
        print(f"Discovered {len(widget_files)} widget files to analyze...")
        
        for file_path in widget_files:
            try:
                print(f"Analyzing {file_path.name}...")
                widget_info = self.analyzer.analyze_widget_file(str(file_path))
                
                if widget_info:
                    analyzed_widgets[widget_info.class_name] = widget_info
                    self.scan_results[file_path.name] = {
                        'status': 'success',
                        'widget_name': widget_info.class_name,
                        'properties_count': len(widget_info.properties),
                        'methods_count': len(widget_info.methods),
                        'events_count': len(widget_info.events)
                    }
                    print(f"  ✓ Successfully analyzed {widget_info.class_name}")
                else:
                    self.scan_results[file_path.name] = {
                        'status': 'no_widget_found',
                        'error': 'No main widget class found in file'
                    }
                    print(f"  ⚠ No main widget class found in {file_path.name}")
                    
            except Exception as e:
                error_msg = f"Error analyzing {file_path.name}: {str(e)}"
                self.errors.append(error_msg)
                self.scan_results[file_path.name] = {
                    'status': 'error',
                    'error': str(e),
                    'traceback': traceback.format_exc()
                }
                print(f"  ✗ Error analyzing {file_path.name}: {e}")
        
        print(f"\nAnalysis complete. Successfully analyzed {len(analyzed_widgets)} widgets.")
        if self.errors:
            print(f"Encountered {len(self.errors)} errors during analysis.")
        
        return analyzed_widgets
    
    def validate_widget_analysis(self, widget_info: WidgetInfo) -> List[str]:
        """
        Validate the completeness and quality of widget analysis.
        
        Args:
            widget_info: The widget information to validate
            
        Returns:
            List of validation issues found
        """
        issues = []
        
        # Check basic information
        if not widget_info.description or len(widget_info.description) < 10:
            issues.append("Description is missing or too short")
        
        if not widget_info.category:
            issues.append("Category is not assigned")
        
        # Check properties
        if not widget_info.properties:
            issues.append("No properties found - this might indicate analysis issues")
        else:
            for prop in widget_info.properties:
                if not prop.description:
                    issues.append(f"Property '{prop.name}' has no description")
        
        # Check methods
        public_methods = [m for m in widget_info.methods if not m.name.startswith('_')]
        if not public_methods:
            issues.append("No public methods found")
        
        # Check examples
        if not widget_info.examples:
            issues.append("No examples generated")
        
        return issues
    
    def generate_analysis_report(self) -> Dict:
        """
        Generate a comprehensive analysis report.
        
        Returns:
            Dictionary containing analysis statistics and results
        """
        total_files = len(self.scan_results)
        successful = len([r for r in self.scan_results.values() if r['status'] == 'success'])
        errors = len([r for r in self.scan_results.values() if r['status'] == 'error'])
        no_widgets = len([r for r in self.scan_results.values() if r['status'] == 'no_widget_found'])
        
        report = {
            'summary': {
                'total_files_scanned': total_files,
                'successful_analyses': successful,
                'errors': errors,
                'files_with_no_widgets': no_widgets,
                'success_rate': f"{(successful/total_files*100):.1f}%" if total_files > 0 else "0%"
            },
            'detailed_results': self.scan_results,
            'errors': self.errors
        }
        
        return report
    
    def save_analysis_results(self, widgets: Dict[str, WidgetInfo], output_dir: str = "docs/analysis_results"):
        """
        Save analysis results to files.
        
        Args:
            widgets: Dictionary of analyzed widgets
            output_dir: Directory to save results
        """
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Save individual widget analyses
        widget_infos = list(widgets.values())
        WidgetInfoSerializer.serialize_multiple(widget_infos, str(output_path / "widgets"))
        
        # Save analysis report
        report = self.generate_analysis_report()
        with open(output_path / "analysis_report.json", 'w') as f:
            json.dump(report, f, indent=2)
        
        # Save summary
        self._save_analysis_summary(widgets, output_path / "analysis_summary.md")
        
        print(f"Analysis results saved to {output_path}")
    
    def _save_analysis_summary(self, widgets: Dict[str, WidgetInfo], file_path: Path):
        """Save a markdown summary of the analysis."""
        with open(file_path, 'w') as f:
            f.write("# Widget Analysis Summary\n\n")
            
            # Overall statistics
            f.write("## Overall Statistics\n\n")
            f.write(f"- **Total widgets analyzed:** {len(widgets)}\n")
            f.write(f"- **Total properties found:** {sum(len(w.properties) for w in widgets.values())}\n")
            f.write(f"- **Total methods found:** {sum(len(w.methods) for w in widgets.values())}\n")
            f.write(f"- **Total events found:** {sum(len(w.events) for w in widgets.values())}\n\n")
            
            # Widget categories
            categories = {}
            for widget in widgets.values():
                cat = widget.category or "Uncategorized"
                if cat not in categories:
                    categories[cat] = []
                categories[cat].append(widget.name)
            
            f.write("## Widgets by Category\n\n")
            for category, widget_names in sorted(categories.items()):
                f.write(f"### {category}\n")
                for name in sorted(widget_names):
                    f.write(f"- {name}\n")
                f.write("\n")
            
            # Detailed widget information
            f.write("## Detailed Widget Information\n\n")
            for widget_name, widget in sorted(widgets.items()):
                f.write(f"### {widget_name}\n\n")
                f.write(f"- **Category:** {widget.category}\n")
                f.write(f"- **Properties:** {len(widget.properties)}\n")
                f.write(f"- **Methods:** {len(widget.methods)}\n")
                f.write(f"- **Events:** {len(widget.events)}\n")
                f.write(f"- **Examples:** {len(widget.examples)}\n")
                
                if widget.properties:
                    f.write(f"- **Property names:** {', '.join(p.name for p in widget.properties)}\n")
                
                f.write("\n")


def main():
    """Main function to run widget analysis."""
    print("Starting KivyUI Widget Analysis...")
    
    # Create scanner and analyze all widgets
    scanner = WidgetScanner()
    widgets = scanner.analyze_all_widgets()
    
    # Save results
    scanner.save_analysis_results(widgets)
    
    # Print summary
    report = scanner.generate_analysis_report()
    print("\n" + "="*50)
    print("ANALYSIS SUMMARY")
    print("="*50)
    print(f"Total files scanned: {report['summary']['total_files_scanned']}")
    print(f"Successful analyses: {report['summary']['successful_analyses']}")
    print(f"Errors: {report['summary']['errors']}")
    print(f"Success rate: {report['summary']['success_rate']}")
    
    if scanner.errors:
        print("\nErrors encountered:")
        for error in scanner.errors:
            print(f"  - {error}")
    
    print(f"\nDetailed results saved to docs/analysis_results/")


if __name__ == "__main__":
    main()