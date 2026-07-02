"""
Utility functions for the maintenance agent
"""

import json
import csv
from typing import List, Dict, Any, Optional
from datetime import datetime
from pathlib import Path
import logging

from machine_models import MachineData, MaintenanceReport, MachineType

logger = logging.getLogger(__name__)


class DataImporter:
    """Import machine data from various formats"""
    
    @staticmethod
    def from_json(file_path: str) -> List[MachineData]:
        """Import machines from JSON file"""
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
            
            machines = []
            if isinstance(data, list):
                machines = [MachineData(**item) for item in data]
            elif isinstance(data, dict) and 'machines' in data:
                machines = [MachineData(**item) for item in data['machines']]
            else:
                raise ValueError("Invalid JSON format")
            
            logger.info(f"Loaded {len(machines)} machines from {file_path}")
            return machines
        except Exception as e:
            logger.error(f"Error importing JSON: {e}")
            raise
    
    @staticmethod
    def from_csv(file_path: str) -> List[MachineData]:
        """Import machines from CSV file"""
        try:
            machines = []
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    # Convert numeric strings to appropriate types
                    row['operating_hours'] = float(row.get('operating_hours', 0))
                    row['temperature_celsius'] = float(row.get('temperature_celsius', 0))
                    row['vibration_level_mm_s'] = float(row.get('vibration_level_mm_s', 0))
                    row['noise_level_db'] = float(row.get('noise_level_db', 0))
                    row['efficiency_percentage'] = float(row.get('efficiency_percentage', 0))
                    row['error_count'] = int(row.get('error_count', 0))
                    row['warning_count'] = int(row.get('warning_count', 0))
                    row['last_maintenance_hours'] = float(row.get('last_maintenance_hours', 0))
                    row['maintenance_interval_hours'] = float(row.get('maintenance_interval_hours', 1000))
                    row['previous_failures'] = int(row.get('previous_failures', 0))
                    row['ambient_temperature'] = float(row.get('ambient_temperature', 25))
                    
                    # Optional fields
                    if 'pressure_bar' in row and row['pressure_bar']:
                        row['pressure_bar'] = float(row['pressure_bar'])
                    if 'rpm' in row and row['rpm']:
                        row['rpm'] = float(row['rpm'])
                    if 'current_amperage' in row and row['current_amperage']:
                        row['current_amperage'] = float(row['current_amperage'])
                    if 'humidity_percentage' in row and row['humidity_percentage']:
                        row['humidity_percentage'] = float(row['humidity_percentage'])
                    
                    machines.append(MachineData(**row))
            
            logger.info(f"Loaded {len(machines)} machines from CSV: {file_path}")
            return machines
        except Exception as e:
            logger.error(f"Error importing CSV: {e}")
            raise


class ReportExporter:
    """Export maintenance reports in various formats"""
    
    @staticmethod
    def to_json(reports: Dict[str, MaintenanceReport], file_path: str) -> str:
        """Export reports to JSON"""
        try:
            export_data = {
                "timestamp": datetime.now().isoformat(),
                "total_machines": len(reports),
                "reports": {}
            }
            
            for machine_id, report in reports.items():
                export_data["reports"][machine_id] = json.loads(report.json())
            
            with open(file_path, 'w') as f:
                json.dump(export_data, f, indent=2, default=str)
            
            logger.info(f"Exported {len(reports)} reports to {file_path}")
            return file_path
        except Exception as e:
            logger.error(f"Error exporting to JSON: {e}")
            raise
    
    @staticmethod
    def to_csv(reports: Dict[str, MaintenanceReport], file_path: str) -> str:
        """Export reports summary to CSV"""
        try:
            with open(file_path, 'w', newline='', encoding='utf-8') as f:
                fieldnames = [
                    'machine_id', 'maintenance_level', 'recommendation',
                    'estimated_downtime_hours', 'confidence_score',
                    'temperature_status', 'vibration_status', 'efficiency_status',
                    'error_status', 'next_inspection_hours'
                ]
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                
                for machine_id, report in reports.items():
                    writer.writerow({
                        'machine_id': report.machine_id,
                        'maintenance_level': report.maintenance_level.value,
                        'recommendation': report.recommendation[:100],
                        'estimated_downtime_hours': report.estimated_downtime_hours,
                        'confidence_score': report.confidence_score,
                        'temperature_status': report.temperature_status,
                        'vibration_status': report.vibration_status,
                        'efficiency_status': report.efficiency_status,
                        'error_status': report.error_status,
                        'next_inspection_hours': report.next_inspection_hours,
                    })
            
            logger.info(f"Exported {len(reports)} reports to CSV: {file_path}")
            return file_path
        except Exception as e:
            logger.error(f"Error exporting to CSV: {e}")
            raise
    
    @staticmethod
    def to_html(reports: Dict[str, MaintenanceReport], file_path: str) -> str:
        """Export reports to HTML"""
        try:
            html_content = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Maintenance Reports</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }
        .header { background-color: #2c3e50; color: white; padding: 20px; border-radius: 5px; }
        .report { background-color: white; margin: 20px 0; padding: 20px; border-radius: 5px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        .critical { border-left: 5px solid #e74c3c; }
        .high { border-left: 5px solid #e67e22; }
        .medium { border-left: 5px solid #f39c12; }
        .low { border-left: 5px solid #3498db; }
        .normal { border-left: 5px solid #27ae60; }
        h2 { margin-top: 0; }
        .level { display: inline-block; padding: 5px 10px; border-radius: 3px; font-weight: bold; }
        .level-critical { background-color: #e74c3c; color: white; }
        .level-high { background-color: #e67e22; color: white; }
        .level-medium { background-color: #f39c12; color: white; }
        .level-low { background-color: #3498db; color: white; }
        .level-normal { background-color: #27ae60; color: white; }
        .findings, .actions { margin: 10px 0; }
        .findings li, .actions li { margin: 5px 0; }
    </style>
</head>
<body>
    <div class="header">
        <h1>Machine Maintenance Reports</h1>
        <p>Generated: {timestamp}</p>
        <p>Total Machines: {total}</p>
    </div>
""".format(
                timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                total=len(reports)
            )
            
            for machine_id, report in reports.items():
                level_class = report.maintenance_level.value.lower()
                html_content += f"""
    <div class="report {level_class}">
        <h2>{machine_id}</h2>
        <p><span class="level level-{level_class}">{report.maintenance_level.value}</span></p>
        <p><strong>Recommendation:</strong> {report.recommendation}</p>
        <p><strong>Confidence:</strong> {report.confidence_score:.0%} | <strong>Downtime:</strong> {report.estimated_downtime_hours}h</p>
        
        <h3>Key Findings</h3>
        <ul class="findings">
"""
                for finding in report.key_findings:
                    html_content += f"            <li>{finding}</li>\n"
                
                html_content += """        </ul>
        
        <h3>Recommended Actions</h3>
        <ul class="actions">
"""
                for action in report.recommended_actions[:5]:
                    html_content += f"            <li>{action}</li>\n"
                
                html_content += """        </ul>
    </div>
"""
            
            html_content += """
</body>
</html>
"""
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            logger.info(f"Exported {len(reports)} reports to HTML: {file_path}")
            return file_path
        except Exception as e:
            logger.error(f"Error exporting to HTML: {e}")
            raise


class ReportAnalyzer:
    """Analyze and compare reports"""
    
    @staticmethod
    def get_priority_machines(reports: Dict[str, MaintenanceReport], limit: Optional[int] = None) -> List[tuple]:
        """Get machines sorted by maintenance priority"""
        from machine_models import MaintenanceLevel
        
        priority_order = {
            MaintenanceLevel.CRITICAL: 0,
            MaintenanceLevel.HIGH: 1,
            MaintenanceLevel.MEDIUM: 2,
            MaintenanceLevel.LOW: 3,
            MaintenanceLevel.NO_ACTION: 4,
        }
        
        sorted_machines = sorted(
            reports.items(),
            key=lambda x: (priority_order.get(x[1].maintenance_level, 5), -x[1].confidence_score)
        )
        
        if limit:
            sorted_machines = sorted_machines[:limit]
        
        return sorted_machines
    
    @staticmethod
    def get_statistics(reports: Dict[str, MaintenanceReport]) -> Dict[str, Any]:
        """Get statistical summary of reports"""
        from machine_models import MaintenanceLevel
        
        stats = {
            "total_machines": len(reports),
            "levels": {
                "CRITICAL": 0,
                "HIGH": 0,
                "MEDIUM": 0,
                "LOW": 0,
                "NO_ACTION": 0,
            },
            "avg_confidence": 0,
            "avg_downtime": 0,
            "machines_needing_action": 0,
            "total_recommended_actions": 0,
        }
        
        confidence_sum = 0
        downtime_sum = 0
        action_count = 0
        
        for report in reports.values():
            stats["levels"][report.maintenance_level.value] += 1
            confidence_sum += report.confidence_score
            downtime_sum += report.estimated_downtime_hours
            action_count += len(report.recommended_actions)
            
            if report.maintenance_level != MaintenanceLevel.NO_ACTION:
                stats["machines_needing_action"] += 1
        
        stats["avg_confidence"] = confidence_sum / len(reports) if reports else 0
        stats["avg_downtime"] = downtime_sum / len(reports) if reports else 0
        stats["total_recommended_actions"] = action_count
        
        return stats
    
    @staticmethod
    def print_statistics(stats: Dict[str, Any]):
        """Print formatted statistics"""
        print("\n" + "="*60)
        print("MAINTENANCE ANALYSIS STATISTICS")
        print("="*60)
        print(f"Total Machines Analyzed: {stats['total_machines']}")
        print(f"\nMaintenance Levels:")
        for level, count in stats['levels'].items():
            percentage = (count / stats['total_machines'] * 100) if stats['total_machines'] > 0 else 0
            print(f"  {level:12}: {count:3} ({percentage:5.1f}%)")
        
        print(f"\nAverage Confidence: {stats['avg_confidence']:.1%}")
        print(f"Average Downtime:   {stats['avg_downtime']:.1f} hours")
        print(f"Machines Needing Action: {stats['machines_needing_action']}")
        print(f"Total Recommended Actions: {stats['total_recommended_actions']}")
        print("="*60 + "\n")


class ValidationHelper:
    """Helper functions for data validation"""
    
    @staticmethod
    def validate_machine_data(machine_data: MachineData) -> tuple[bool, List[str]]:
        """Validate machine data and return (is_valid, list_of_errors)"""
        errors = []
        
        # Check temperature
        if machine_data.temperature_celsius < machine_data.ambient_temperature - 10:
            errors.append("Operating temperature is below ambient - check data")
        
        # Check vibration
        if machine_data.vibration_level_mm_s < 0:
            errors.append("Vibration cannot be negative")
        
        # Check efficiency
        if machine_data.efficiency_percentage < 0 or machine_data.efficiency_percentage > 100:
            errors.append("Efficiency percentage must be 0-100")
        
        # Check maintenance interval
        if machine_data.last_maintenance_hours > machine_data.maintenance_interval_hours * 2:
            errors.append("Machine is significantly overdue for maintenance")
        
        # Check operating hours consistency
        if machine_data.operating_hours < machine_data.last_maintenance_hours:
            errors.append("Last maintenance hours exceed total operating hours")
        
        return (len(errors) == 0, errors)
    
    @staticmethod
    def suggest_corrections(machine_data: MachineData) -> Dict[str, Any]:
        """Suggest data corrections if issues found"""
        suggestions = {}
        
        # Check for unrealistic values
        if machine_data.temperature_celsius > 200:
            suggestions['temperature_celsius'] = "Value seems high, please verify"
        
        if machine_data.vibration_level_mm_s > 50:
            suggestions['vibration_level_mm_s'] = "Value seems extremely high, please verify"
        
        return suggestions
