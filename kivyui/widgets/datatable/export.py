"""
Fonctionnalités d'export pour UDataTable
Support CSV, JSON, et sauvegarde dans des fichiers
"""

import json
import csv
from io import StringIO
from pathlib import Path
from datetime import datetime


class ExportMixin:
    """Mixin pour ajouter les fonctionnalités d'export à UDataTable"""
    
    def export_to_csv(self, filepath=None):
        """Exporte les données en CSV
        
        Args:
            filepath: Chemin du fichier de sortie (optionnel)
                     Si None, retourne le contenu CSV comme string
        
        Returns:
            str: Contenu CSV si filepath est None
            bool: True si sauvegarde réussie, False sinon
        """
        if not self._filtered_data or not self.columns:
            print("Aucune donnée à exporter")
            return None if filepath is None else False
        
        output = StringIO()
        fieldnames = [col['key'] for col in self.columns]
        writer = csv.DictWriter(output, fieldnames=fieldnames, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(self._filtered_data)
        
        csv_content = output.getvalue()
        output.close()
        
        # Si pas de filepath, retourner le contenu
        if filepath is None:
            print("Export CSV:")
            print(csv_content)
            return csv_content
        
        # Sauvegarder dans un fichier
        try:
            filepath = Path(filepath)
            filepath.parent.mkdir(parents=True, exist_ok=True)
            
            with open(filepath, 'w', encoding='utf-8', newline='') as f:
                f.write(csv_content)
            
            print(f"✓ Export CSV réussi: {filepath}")
            return True
        except Exception as e:
            print(f"✗ Erreur lors de l'export CSV: {e}")
            return False
    
    def export_to_json(self, filepath=None, indent=2):
        """Exporte les données en JSON
        
        Args:
            filepath: Chemin du fichier de sortie (optionnel)
                     Si None, retourne le contenu JSON comme string
            indent: Indentation du JSON (défaut: 2)
        
        Returns:
            str: Contenu JSON si filepath est None
            bool: True si sauvegarde réussie, False sinon
        """
        if not self._filtered_data:
            print("Aucune donnée à exporter")
            return None if filepath is None else False
        
        json_content = json.dumps(self._filtered_data, indent=indent, ensure_ascii=False)
        
        # Si pas de filepath, retourner le contenu
        if filepath is None:
            print("Export JSON:")
            print(json_content)
            return json_content
        
        # Sauvegarder dans un fichier
        try:
            filepath = Path(filepath)
            filepath.parent.mkdir(parents=True, exist_ok=True)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(json_content)
            
            print(f"✓ Export JSON réussi: {filepath}")
            return True
        except Exception as e:
            print(f"✗ Erreur lors de l'export JSON: {e}")
            return False
    
    def export_selected_to_csv(self, filepath=None):
        """Exporte uniquement les lignes sélectionnées en CSV
        
        Args:
            filepath: Chemin du fichier de sortie (optionnel)
        
        Returns:
            str ou bool: Contenu CSV ou statut de sauvegarde
        """
        if not self.multi_select or not self.selected_rows:
            print("Aucune ligne sélectionnée")
            return None if filepath is None else False
        
        # Sauvegarder les données filtrées actuelles
        original_filtered = self._filtered_data
        
        # Remplacer temporairement par les lignes sélectionnées
        self._filtered_data = self.get_selected_rows()
        
        # Exporter
        result = self.export_to_csv(filepath)
        
        # Restaurer les données filtrées
        self._filtered_data = original_filtered
        
        return result
    
    def export_selected_to_json(self, filepath=None, indent=2):
        """Exporte uniquement les lignes sélectionnées en JSON
        
        Args:
            filepath: Chemin du fichier de sortie (optionnel)
            indent: Indentation du JSON
        
        Returns:
            str ou bool: Contenu JSON ou statut de sauvegarde
        """
        if not self.multi_select or not self.selected_rows:
            print("Aucune ligne sélectionnée")
            return None if filepath is None else False
        
        # Sauvegarder les données filtrées actuelles
        original_filtered = self._filtered_data
        
        # Remplacer temporairement par les lignes sélectionnées
        self._filtered_data = self.get_selected_rows()
        
        # Exporter
        result = self.export_to_json(filepath, indent)
        
        # Restaurer les données filtrées
        self._filtered_data = original_filtered
        
        return result
    
    def auto_export_csv(self, directory='exports'):
        """Exporte automatiquement en CSV avec un nom de fichier horodaté
        
        Args:
            directory: Dossier de destination (défaut: 'exports')
        
        Returns:
            bool: True si succès, False sinon
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"datatable_export_{timestamp}.csv"
        filepath = Path(directory) / filename
        
        return self.export_to_csv(filepath)
    
    def auto_export_json(self, directory='exports'):
        """Exporte automatiquement en JSON avec un nom de fichier horodaté
        
        Args:
            directory: Dossier de destination (défaut: 'exports')
        
        Returns:
            bool: True si succès, False sinon
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"datatable_export_{timestamp}.json"
        filepath = Path(directory) / filename
        
        return self.export_to_json(filepath)
