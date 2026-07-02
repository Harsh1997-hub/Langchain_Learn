"""
Example and demo script for the Machine Maintenance Prediction Agent
Shows how to use the agent with various machine data scenarios.
"""

import json
import logging
from datetime import datetime
from typing import List

from machine_models import MachineData, MachineType, MaintenanceLevel
from agent import MaintenanceAgent

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def create_sample_machines() -> List[MachineData]:
    """Create sample machine data for demonstration"""
    
    # Machine 1: Well-maintained pump
    machine1 = MachineData(
        machine_id="PUMP-001",
        machine_name="Primary Water Pump - Main Building",
        machine_type=MachineType.PUMP,
        operating_hours=15000,
        temperature_celsius=62,
        vibration_level_mm_s=2.1,
        pressure_bar=8.5,
        rpm=1800,
        current_amperage=42,
        noise_level_db=75,
        efficiency_percentage=94,
        error_count=0,
        warning_count=0,
        last_maintenance_hours=300,
        maintenance_interval_hours=1000,
        previous_failures=0,
        ambient_temperature=25,
        humidity_percentage=55,
        notes="Regular maintenance performed. Operating normally."
    )
    
    # Machine 2: Motor with elevated temperature
    machine2 = MachineData(
        machine_id="MOTOR-002",
        machine_name="Cooling System Fan Motor",
        machine_type=MachineType.MOTOR,
        operating_hours=28000,
        temperature_celsius=105,
        vibration_level_mm_s=4.5,
        pressure_bar=None,
        rpm=3600,
        current_amperage=58,
        noise_level_db=82,
        efficiency_percentage=88,
        error_count=2,
        warning_count=4,
        last_maintenance_hours=850,
        maintenance_interval_hours=1000,
        previous_failures=1,
        ambient_temperature=28,
        humidity_percentage=70,
        notes="Temperature rising over past week. Check cooling system."
    )
    
    # Machine 3: Compressor in critical condition
    machine3 = MachineData(
        machine_id="COMPRESSOR-003",
        machine_name="Industrial Air Compressor",
        machine_type=MachineType.COMPRESSOR,
        operating_hours=42000,
        temperature_celsius=115,
        vibration_level_mm_s=9.2,
        pressure_bar=12.5,
        rpm=2400,
        current_amperage=72,
        noise_level_db=92,
        efficiency_percentage=62,
        error_count=6,
        warning_count=8,
        last_maintenance_hours=980,
        maintenance_interval_hours=1000,
        previous_failures=3,
        ambient_temperature=26,
        humidity_percentage=45,
        notes="Severe noise and vibration. History of failures."
    )
    
    # Machine 4: Bearing with moderate issues
    machine4 = MachineData(
        machine_id="BEARING-004",
        machine_name="Main Spindle Bearing Assembly",
        machine_type=MachineType.BEARING,
        operating_hours=8500,
        temperature_celsius=68,
        vibration_level_mm_s=2.8,
        pressure_bar=None,
        rpm=5000,
        current_amperage=None,
        noise_level_db=78,
        efficiency_percentage=91,
        error_count=1,
        warning_count=2,
        last_maintenance_hours=650,
        maintenance_interval_hours=800,
        previous_failures=0,
        ambient_temperature=24,
        humidity_percentage=60,
        notes="Scheduled maintenance in 2 weeks."
    )
    
    # Machine 5: New pump running normally
    machine5 = MachineData(
        machine_id="PUMP-005",
        machine_name="Backup Circulation Pump",
        machine_type=MachineType.PUMP,
        operating_hours=200,
        temperature_celsius=58,
        vibration_level_mm_s=1.2,
        pressure_bar=7.8,
        rpm=1750,
        current_amperage=38,
        noise_level_db=71,
        efficiency_percentage=97,
        error_count=0,
        warning_count=0,
        last_maintenance_hours=10,
        maintenance_interval_hours=1000,
        previous_failures=0,
        ambient_temperature=23,
        humidity_percentage=50,
        notes="Recently installed. Running smoothly."
    )
    
    return [machine1, machine2, machine3, machine4, machine5]


def example_single_machine_analysis():
    """Example: Analyze a single machine"""
    print("\n" + "="*80)
    print("EXAMPLE 1: Single Machine Analysis")
    print("="*80 + "\n")
    
    # Initialize agent
    agent = MaintenanceAgent(verbose=True)
    
    # Create a machine with issues
    machine = MachineData(
        machine_id="PUMP-TEST-001",
        machine_name="Test Pump with Issues",
        machine_type=MachineType.PUMP,
        operating_hours=12000,
        temperature_celsius=78,
        vibration_level_mm_s=5.5,
        pressure_bar=9.2,
        rpm=1800,
        current_amperage=48,
        noise_level_db=84,
        efficiency_percentage=82,
        error_count=3,
        warning_count=5,
        last_maintenance_hours=900,
        maintenance_interval_hours=1000,
        previous_failures=1,
        ambient_temperature=25,
        humidity_percentage=65,
        notes="Increased vibration and temperature over past week"
    )
    
    # Generate report
    print(f"Analyzing machine: {machine.machine_name}")
    print(f"Machine ID: {machine.machine_id}")
    print(f"Current Status: {machine.operating_hours} hours operated\n")
    
    report = agent.predict_maintenance(machine)
    
    # Display report
    print("\n" + "-"*80)
    print("MAINTENANCE REPORT")
    print("-"*80)
    print(f"Machine ID: {report.machine_id}")
    print(f"Maintenance Level: {report.maintenance_level.value}")
    print(f"Confidence Score: {report.confidence_score:.1%}")
    print(f"\nRecommendation:\n{report.recommendation}")
    
    print(f"\nKey Findings:")
    for finding in report.key_findings:
        print(f"  • {finding}")
    
    print(f"\nRisk Factors:")
    for risk in report.risk_factors:
        print(f"  • {risk}")
    
    print(f"\nRecommended Actions:")
    for i, action in enumerate(report.recommended_actions[:5], 1):
        print(f"  {i}. {action}")
    
    print(f"\nEstimated Downtime: {report.estimated_downtime_hours} hours")
    print(f"Next Inspection: {report.next_inspection_hours} hours")
    
    if report.spare_parts_needed:
        print(f"\nSpare Parts Needed:")
        for part in report.spare_parts_needed[:5]:
            print(f"  • {part}")
    
    print(f"\nCondition Status:")
    print(f"  Temperature: {report.temperature_status}")
    print(f"  Vibration: {report.vibration_status}")
    print(f"  Efficiency: {report.efficiency_status}")
    print(f"  Errors: {report.error_status}")
    
    print(f"\nAnalysis Notes: {report.analysis_notes}")
    print("-"*80 + "\n")


def example_multiple_machines_analysis():
    """Example: Analyze multiple machines and generate summary"""
    print("\n" + "="*80)
    print("EXAMPLE 2: Multiple Machines Analysis with Summary Report")
    print("="*80 + "\n")
    
    # Initialize agent
    agent = MaintenanceAgent(verbose=False)
    
    # Create sample machines
    machines = create_sample_machines()
    
    print(f"Analyzing {len(machines)} machines...\n")
    
    # Analyze all machines
    reports = agent.analyze_multiple_machines(machines)
    
    # Generate summary
    summary = agent.generate_summary_report(reports)
    print(summary)
    
    # Detailed breakdown
    print("\n" + "="*80)
    print("DETAILED MACHINE STATUS")
    print("="*80)
    
    for machine_id, report in sorted(reports.items()):
        print(f"\n{machine_id}: {report.maintenance_level.value}")
        print(f"  → {report.recommendation}")
        if report.key_findings:
            print(f"  Key issues: {', '.join(report.key_findings[:2])}")
    
    print("\n" + "="*80 + "\n")


def example_export_reports():
    """Example: Export reports to JSON format"""
    print("\n" + "="*80)
    print("EXAMPLE 3: Export Reports to JSON")
    print("="*80 + "\n")
    
    # Initialize agent
    agent = MaintenanceAgent(verbose=False)
    
    # Create and analyze machines
    machines = create_sample_machines()[:2]  # Use first 2 machines
    reports = agent.analyze_multiple_machines(machines)
    
    # Export to JSON
    output_file = "maintenance_reports.json"
    
    export_data = {
        "timestamp": datetime.now().isoformat(),
        "total_machines": len(reports),
        "reports": {}
    }
    
    for machine_id, report in reports.items():
        export_data["reports"][machine_id] = json.loads(report.json())
    
    with open(output_file, "w") as f:
        json.dump(export_data, f, indent=2, default=str)
    
    print(f"Reports exported to: {output_file}")
    print(f"Total machines analyzed: {len(reports)}")
    print(f"\nFile contains:")
    print(f"  • {len(reports)} maintenance reports")
    print(f"  • Complete analysis data")
    print(f"  • Recommendations and actions")
    print(f"  • Risk assessments")
    print("\n" + "="*80 + "\n")


def example_custom_analysis():
    """Example: Custom machine data analysis"""
    print("\n" + "="*80)
    print("EXAMPLE 4: Custom Machine Data Analysis")
    print("="*80 + "\n")
    
    # Initialize agent
    agent = MaintenanceAgent(verbose=True)
    
    # Create machine from dictionary
    machine_dict = {
        "machine_id": "TURBINE-CUSTOM-001",
        "machine_name": "Industrial Turbine - Custom Setup",
        "machine_type": "TURBINE",
        "operating_hours": 35000,
        "temperature_celsius": 95,
        "vibration_level_mm_s": 6.8,
        "pressure_bar": 11.2,
        "rpm": 5000,
        "current_amperage": 85,
        "noise_level_db": 88,
        "efficiency_percentage": 87,
        "error_count": 2,
        "warning_count": 3,
        "last_maintenance_hours": 500,
        "maintenance_interval_hours": 1500,
        "previous_failures": 0,
        "ambient_temperature": 26,
        "humidity_percentage": 58,
        "notes": "Recently upgraded. Monitor performance."
    }
    
    print("Creating machine from dictionary...")
    machine = MachineData(**machine_dict)
    
    print(f"Analyzing: {machine.machine_name}\n")
    report = agent.predict_maintenance(machine)
    
    # Display concise report
    print(f"\nQuick Assessment:")
    print(f"  Priority: {report.maintenance_level.value}")
    print(f"  Status: {report.recommendation}")
    print(f"  Confidence: {report.confidence_score:.0%}")
    print(f"\nTop Actions:")
    for action in report.recommended_actions[:3]:
        print(f"  → {action}")
    
    print("\n" + "="*80 + "\n")


def example_batch_analysis_from_csv_simulation():
    """Example: Simulating batch analysis from CSV data"""
    print("\n" + "="*80)
    print("EXAMPLE 5: Batch Analysis from Data")
    print("="*80 + "\n")
    
    # In a real scenario, this would read from CSV
    # For demo, we use sample data
    
    agent = MaintenanceAgent(verbose=False)
    machines = create_sample_machines()
    
    print(f"Processing {len(machines)} machines in batch mode...\n")
    
    # Analyze with progress
    critical_machines = []
    high_machines = []
    normal_machines = []
    
    for i, machine in enumerate(machines, 1):
        report = agent.predict_maintenance(machine)
        
        if report.maintenance_level == MaintenanceLevel.CRITICAL:
            critical_machines.append((machine, report))
        elif report.maintenance_level == MaintenanceLevel.HIGH:
            high_machines.append((machine, report))
        else:
            normal_machines.append((machine, report))
        
        print(f"[{i}/{len(machines)}] {machine.machine_id:15} → {report.maintenance_level.value:8} {report.confidence_score:.0%}")
    
    print(f"\n{'─'*80}")
    print(f"Results Summary:")
    print(f"  Critical: {len(critical_machines)}")
    print(f"  High:     {len(high_machines)}")
    print(f"  Normal:   {len(normal_machines)}")
    print(f"{'─'*80}\n")
    
    if critical_machines:
        print("CRITICAL MACHINES - IMMEDIATE ACTION REQUIRED:")
        for machine, report in critical_machines:
            print(f"\n  {machine.machine_id}: {machine.machine_name}")
            print(f"    ⚠ {report.recommendation}")
            print(f"    🔧 Downtime: {report.estimated_downtime_hours}h")
    
    print("\n" + "="*80 + "\n")


def main():
    """Run all examples"""
    print("\n")
    print("╔" + "="*78 + "╗")
    print("║" + " "*20 + "MACHINE MAINTENANCE PREDICTION AGENT" + " "*22 + "║")
    print("║" + " "*22 + "Production-Grade LangChain Application" + " "*21 + "║")
    print("╚" + "="*78 + "╝")
    
    try:
        # Run examples
        example_single_machine_analysis()
        example_multiple_machines_analysis()
        example_custom_analysis()
        example_batch_analysis_from_csv_simulation()
        example_export_reports()
        
        print("\n" + "="*80)
        print("All examples completed successfully!")
        print("="*80 + "\n")
        
    except Exception as e:
        logger.error(f"Error running examples: {e}", exc_info=True)
        print(f"\nError: {e}")


if __name__ == "__main__":
    main()
