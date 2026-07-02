"""
Agent Reality Harness Examples and Integration Guide
Demonstrates how to use the reality grounding harness with the maintenance agent.
"""

import logging
from typing import List

from machine_models import MachineData, MachineType
from agent import MaintenanceAgent
from agent_reality_harness import AgentRealityHarness

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


# ============================================================================
# EXAMPLE 1: Basic Grounded Analysis
# ============================================================================

def example_1_basic_grounded_analysis():
    """
    Example: Analyze a single machine with reality grounding
    """
    print("\n" + "="*80)
    print("EXAMPLE 1: Basic Grounded Analysis")
    print("="*80 + "\n")
    
    # Initialize agent and harness
    agent = MaintenanceAgent(verbose=False)
    harness = AgentRealityHarness(agent, verbose=True)
    
    # Create machine data
    machine = MachineData(
        machine_id="PUMP-GROUNDED-001",
        machine_name="Grounded Analysis Test Pump",
        machine_type=MachineType.PUMP,
        operating_hours=25000,
        temperature_celsius=85,
        vibration_level_mm_s=6.5,
        pressure_bar=9.5,
        rpm=1800,
        current_amperage=52,
        noise_level_db=88,
        efficiency_percentage=80,
        error_count=4,
        warning_count=6,
        last_maintenance_hours=900,
        maintenance_interval_hours=1000,
        previous_failures=2,
        ambient_temperature=25,
        humidity_percentage=70,
        notes="Elevated metrics warrant investigation"
    )
    
    # Get grounded prediction
    report, check_result = harness.predict_maintenance_grounded(machine)
    
    # Display results
    print(f"Machine: {machine.machine_name}")
    print(f"Machine ID: {report.machine_id}")
    print(f"\nMaintenance Level: {report.maintenance_level.value}")
    print(f"Grounded: {'✓ Yes' if check_result.is_grounded else '✗ No'}")
    print(f"Confidence: {report.confidence_score:.0%}")
    print(f"Confidence Adjustment: {check_result.confidence_adjustment:.2f}x")
    
    if check_result.warnings:
        print(f"\nReality Check Warnings:")
        for warning in check_result.warnings:
            print(f"  ⚠️  {warning}")
    
    print(f"\nRecommendation: {report.recommendation}")
    print(f"Estimated Downtime: {report.estimated_downtime_hours} hours")
    print("\n" + "-"*80 + "\n")


# ============================================================================
# EXAMPLE 2: Anomaly Detection
# ============================================================================

def example_2_anomaly_detection():
    """
    Example: Detect anomalies and physically impossible conditions
    """
    print("\n" + "="*80)
    print("EXAMPLE 2: Anomaly Detection")
    print("="*80 + "\n")
    
    agent = MaintenanceAgent(verbose=False)
    harness = AgentRealityHarness(agent, verbose=True)
    
    # Create anomalous machine data
    # Physical impossibility: High vibration but no noise
    anomalous_machine = MachineData(
        machine_id="ANOMALY-001",
        machine_name="Anomalous Reading Machine",
        machine_type=MachineType.PUMP,
        operating_hours=30000,
        temperature_celsius=62,
        vibration_level_mm_s=9.5,  # Very high
        pressure_bar=8.0,
        rpm=1800,
        current_amperage=45,
        noise_level_db=70,  # But noise is low - physically improbable
        efficiency_percentage=92,  # Suspiciously high
        error_count=0,  # No errors despite high vibration
        warning_count=0,
        last_maintenance_hours=300,
        maintenance_interval_hours=1000,
        previous_failures=0,  # No failure history
        ambient_temperature=25,
        humidity_percentage=50,
        notes="Sensor readings seem inconsistent"
    )
    
    print("Testing anomalous data:")
    print("  • High vibration (9.5 mm/s) but low noise (70 dB) - ANOMALY")
    print("  • No errors despite extreme vibration - ANOMALY")
    print("  • High efficiency with high vibration - ANOMALY\n")
    
    report, check_result = harness.predict_maintenance_grounded(anomalous_machine)
    
    print(f"Grounded: {'✓ Yes' if check_result.is_grounded else '✗ No'}")
    print(f"Confidence Adjustment: {check_result.confidence_adjustment:.2f}x")
    print(f"Final Confidence: {report.confidence_score:.0%}\n")
    
    if check_result.warnings:
        print("Detected Anomalies:")
        for warning in check_result.warnings:
            print(f"  • {warning}")
    
    print(f"\nHarness Action: Escalated level to {report.maintenance_level.value}")
    print(f"Recommendation: {report.recommendation}")
    print("\n" + "-"*80 + "\n")


# ============================================================================
# EXAMPLE 3: Data Quality Issues
# ============================================================================

def example_3_data_quality_assessment():
    """
    Example: Assess data quality and impact on confidence
    """
    print("\n" + "="*80)
    print("EXAMPLE 3: Data Quality Assessment")
    print("="*80 + "\n")
    
    agent = MaintenanceAgent(verbose=False)
    harness = AgentRealityHarness(agent, verbose=True)
    
    # Machine with poor data quality (missing fields, round numbers)
    poor_quality_machine = MachineData(
        machine_id="POOR-QUALITY-001",
        machine_name="Poor Quality Data Machine",
        machine_type=MachineType.MOTOR,
        operating_hours=25000,  # Round number
        temperature_celsius=75,
        vibration_level_mm_s=3.0,  # Suspiciously round
        pressure_bar=None,  # Missing
        rpm=None,  # Missing
        current_amperage=None,  # Missing
        noise_level_db=80,
        efficiency_percentage=85,
        error_count=1,
        warning_count=2,
        last_maintenance_hours=500,
        maintenance_interval_hours=1000,
        previous_failures=0,
        ambient_temperature=22,
        humidity_percentage=None,  # Missing
        notes=None
    )
    
    print("Data Quality Issues:")
    print("  • Multiple optional fields missing (pressure, rpm, amperage, humidity)")
    print("  • Operating hours is round number (25000)")
    print("  • Vibration is suspiciously round (3.0)")
    print("  • No additional notes\n")
    
    report, check_result = harness.predict_maintenance_grounded(poor_quality_machine)
    
    print(f"Original Confidence: 0.85 (typical)")
    print(f"Quality Adjustment Factor: {check_result.confidence_adjustment:.2f}x")
    print(f"Final Confidence: {report.confidence_score:.0%}\n")
    
    if check_result.warnings:
        print("Data Quality Warnings:")
        for warning in [w for w in check_result.warnings if "missing" in w.lower() or "round" in w.lower()]:
            print(f"  • {warning}")
    
    print("\nHarness Impact: Reduced confidence due to data quality concerns")
    print("\n" + "-"*80 + "\n")


# ============================================================================
# EXAMPLE 4: Batch Analysis with Reality Grounding
# ============================================================================

def example_4_batch_grounded_analysis():
    """
    Example: Analyze multiple machines with reality grounding
    """
    print("\n" + "="*80)
    print("EXAMPLE 4: Batch Grounded Analysis")
    print("="*80 + "\n")
    
    agent = MaintenanceAgent(verbose=False)
    harness = AgentRealityHarness(agent, verbose=False)
    
    # Create fleet of machines
    machines = [
        # Healthy machine
        MachineData(
            machine_id="FLEET-HEALTHY-001",
            machine_name="Healthy Pump",
            machine_type=MachineType.PUMP,
            operating_hours=12000,
            temperature_celsius=60,
            vibration_level_mm_s=1.8,
            pressure_bar=8.0,
            rpm=1800,
            current_amperage=40,
            noise_level_db=72,
            efficiency_percentage=95,
            error_count=0,
            warning_count=0,
            last_maintenance_hours=200,
            maintenance_interval_hours=1000,
            previous_failures=0,
            ambient_temperature=25,
            humidity_percentage=55,
            notes="Well-maintained"
        ),
        
        # Machine with moderate issues
        MachineData(
            machine_id="FLEET-MODERATE-001",
            machine_name="Motor with Moderate Issues",
            machine_type=MachineType.MOTOR,
            operating_hours=28000,
            temperature_celsius=95,
            vibration_level_mm_s=4.2,
            pressure_bar=None,
            rpm=3600,
            current_amperage=55,
            noise_level_db=80,
            efficiency_percentage=87,
            error_count=2,
            warning_count=3,
            last_maintenance_hours=750,
            maintenance_interval_hours=1000,
            previous_failures=0,
            ambient_temperature=28,
            humidity_percentage=68,
            notes="Monitor temperature"
        ),
        
        # Machine with critical issues
        MachineData(
            machine_id="FLEET-CRITICAL-001",
            machine_name="Critical Compressor",
            machine_type=MachineType.COMPRESSOR,
            operating_hours=42000,
            temperature_celsius=118,
            vibration_level_mm_s=10.5,
            pressure_bar=13.2,
            rpm=2400,
            current_amperage=75,
            noise_level_db=95,
            efficiency_percentage=55,
            error_count=8,
            warning_count=12,
            last_maintenance_hours=950,
            maintenance_interval_hours=1000,
            previous_failures=2,
            ambient_temperature=26,
            humidity_percentage=50,
            notes="Requires immediate attention"
        ),
    ]
    
    # Analyze all machines
    print("Analyzing fleet of 3 machines...\n")
    results = harness.validate_batch_machines(machines)
    
    # Display summary
    grounded = sum(1 for _, (_, check) in results.items() if check.is_grounded)
    total = len(results)
    
    print(f"Results:")
    print(f"  Grounded Analyses: {grounded}/{total}")
    print(f"  Anomalies Detected: {total - grounded}/{total}\n")
    
    print("Individual Results:")
    for machine_id, (report, check) in results.items():
        status = "✓ GROUNDED" if check.is_grounded else "✗ ANOMALIES"
        print(f"  {machine_id:25} {report.maintenance_level.value:8} {report.confidence_score:6.0%} {status}")
    
    # Generate and display grounding report
    print("\n" + harness.generate_grounding_report(results))


# ============================================================================
# EXAMPLE 5: Sensor Reliability Assessment
# ============================================================================

def example_5_sensor_reliability():
    """
    Example: Assess sensor reliability issues
    """
    print("\n" + "="*80)
    print("EXAMPLE 5: Sensor Reliability Assessment")
    print("="*80 + "\n")
    
    agent = MaintenanceAgent(verbose=False)
    harness = AgentRealityHarness(agent, verbose=True)
    
    # Machine with suspicious sensor readings
    sensor_issues = MachineData(
        machine_id="SENSOR-ISSUE-001",
        machine_name="Machine with Sensor Issues",
        machine_type=MachineType.PUMP,
        operating_hours=15000,
        temperature_celsius=70,
        vibration_level_mm_s=0.0,  # Zero vibration is suspicious
        pressure_bar=8.5,
        rpm=1800,
        current_amperage=42,
        noise_level_db=130,  # Unrealistically high
        efficiency_percentage=105,  # Impossible: > 100%
        error_count=0,
        warning_count=0,
        last_maintenance_hours=500,
        maintenance_interval_hours=1000,
        previous_failures=0,
        ambient_temperature=25,
        humidity_percentage=60,
        notes="Some sensor readings seem unrealistic"
    )
    
    print("Sensor Issues Detected:")
    print("  • Zero vibration reading (sensor may be disconnected)")
    print("  • Noise level 130 dB (above typical industrial equipment)")
    print("  • Efficiency 105% (physically impossible)\n")
    
    report, check_result = harness.predict_maintenance_grounded(sensor_issues)
    
    print(f"Confidence Adjustment: {check_result.confidence_adjustment:.2f}x")
    print(f"Final Confidence: {report.confidence_score:.0%}\n")
    
    sensor_concerns = [w for w in check_result.warnings if "sensor" in w.lower() or "unrealistic" in w.lower()]
    if sensor_concerns:
        print("Sensor Reliability Concerns:")
        for concern in sensor_concerns:
            print(f"  • {concern}")
    
    print(f"\nHarness Recommendation: Manual inspection of sensors required")
    print("\n" + "-"*80 + "\n")


# ============================================================================
# EXAMPLE 6: Contradiction Detection
# ============================================================================

def example_6_contradiction_detection():
    """
    Example: Detect contradictory or inconsistent data
    """
    print("\n" + "="*80)
    print("EXAMPLE 6: Contradiction Detection")
    print("="*80 + "\n")
    
    agent = MaintenanceAgent(verbose=False)
    harness = AgentRealityHarness(agent, verbose=True)
    
    # Machine with contradictory metrics
    contradictory = MachineData(
        machine_id="CONTRADICT-001",
        machine_name="Contradictory Data Machine",
        machine_type=MachineType.PUMP,
        operating_hours=40000,
        temperature_celsius=52,  # Low temp
        vibration_level_mm_s=8.5,  # High vibration
        pressure_bar=8.0,
        rpm=1800,
        current_amperage=42,
        noise_level_db=72,  # Low noise despite high vibration
        efficiency_percentage=96,  # Very high efficiency
        error_count=0,  # No errors
        warning_count=0,
        last_maintenance_hours=100,  # Recently serviced
        maintenance_interval_hours=1000,
        previous_failures=5,  # But many failures in history
        ambient_temperature=25,
        humidity_percentage=55,
        notes="Contradictory readings"
    )
    
    print("Contradictions Detected:")
    print("  • High vibration (8.5 mm/s) but low noise and temperature")
    print("  • Very high efficiency (96%) with many previous failures")
    print("  • Recently serviced but extreme vibration")
    print("  • No error/warning indicators despite failure history\n")
    
    report, check_result = harness.predict_maintenance_grounded(contradictory)
    
    print(f"Grounded: {'✓ Yes' if check_result.is_grounded else '✗ No'}")
    print(f"Confidence Adjustment: {check_result.confidence_adjustment:.2f}x")
    print(f"Final Confidence: {report.confidence_score:.0%}\n")
    
    contradictions = [w for w in check_result.warnings if "anomaly" in w.lower() or "contradictory" in w.lower()]
    if contradictions:
        print("Detected Contradictions:")
        for contradiction in contradictions:
            print(f"  • {contradiction}")
    
    if not check_result.is_grounded:
        print(f"\nEscalation: Maintenance level increased to {report.maintenance_level.value}")
        print("Recommendation: Manual expert review required before proceeding")
    
    print("\n" + "-"*80 + "\n")


# ============================================================================
# EXAMPLE 7: Reality Grounding with Different LLMs
# ============================================================================

def example_7_grounding_with_custom_llm():
    """
    Example: Use reality harness with custom LLM provider
    """
    print("\n" + "="*80)
    print("EXAMPLE 7: Grounding with Custom LLM Provider")
    print("="*80 + "\n")
    
    print("You can use the harness with any LLM provider:\n")
    
    print("# With OpenAI (default)")
    print("agent = MaintenanceAgent()  # Auto-uses OpenAI")
    print("harness = AgentRealityHarness(agent)")
    print("")
    
    print("# With Gemini")
    print("from langchain_google_genai import ChatGoogleGenerativeAI")
    print("llm = ChatGoogleGenerativeAI(model='gemini-pro')")
    print("agent = MaintenanceAgent(llm=llm)")
    print("harness = AgentRealityHarness(agent)")
    print("")
    
    print("# With local Ollama")
    print("from langchain_community.llms import Ollama")
    print("llm = Ollama(model='mistral')")
    print("agent = MaintenanceAgent(llm=llm)")
    print("harness = AgentRealityHarness(agent)")
    print("")
    
    print("The harness will ground the output regardless of LLM provider!")
    print("Reality checks are independent of the underlying language model.")
    print("\n" + "-"*80 + "\n")


# ============================================================================
# EXAMPLE 8: Production Deployment
# ============================================================================

def example_8_production_deployment():
    """
    Example: Production deployment patterns for the harness
    """
    print("\n" + "="*80)
    print("EXAMPLE 8: Production Deployment Patterns")
    print("="*80 + "\n")
    
    print("Pattern 1: REST API with Reality Grounding")
    print("-" * 40)
    print("""
from fastapi import FastAPI
from agent import MaintenanceAgent
from agent_reality_harness import AgentRealityHarness

app = FastAPI()
agent = MaintenanceAgent()
harness = AgentRealityHarness(agent, verbose=False)

@app.post("/maintenance-analysis")
async def analyze(machine: MachineData):
    report, check_result = harness.predict_maintenance_grounded(machine)
    
    return {
        "report": report.dict(),
        "grounding": {
            "is_grounded": check_result.is_grounded,
            "confidence_adjustment": check_result.confidence_adjustment,
            "warnings": check_result.warnings,
            "corrections": check_result.corrections
        }
    }
""")
    
    print("\nPattern 2: Scheduled Background Jobs")
    print("-" * 40)
    print("""
from celery import Celery
import json

celery = Celery('maintenance')
agent = MaintenanceAgent()
harness = AgentRealityHarness(agent, verbose=False)

@celery.task
def analyze_machine_fleet(machines_json):
    machines = [MachineData(**m) for m in json.loads(machines_json)]
    results = harness.validate_batch_machines(machines)
    
    # Store results in database
    for machine_id, (report, check) in results.items():
        save_to_db(
            machine_id=machine_id,
            report=report.dict(),
            grounded=check.is_grounded,
            warnings=check.warnings
        )
    
    # Send alerts for non-grounded results
    alert_non_grounded(results)
""")
    
    print("\nPattern 3: Database Integration")
    print("-" * 40)
    print("""
def analyze_and_store_fleet():
    machines = fetch_machines_from_db()
    harness = AgentRealityHarness(MaintenanceAgent(), verbose=False)
    results = harness.validate_batch_machines(machines)
    
    for machine_id, (report, check) in results.items():
        # Store with grounding metadata
        store_report(
            machine_id=machine_id,
            report_json=report.json(),
            is_grounded=check.is_grounded,
            confidence_factor=check.confidence_adjustment,
            warnings_json=json.dumps(check.warnings),
            timestamp=datetime.now()
        )
        
        # Alert if anomalies detected
        if not check.is_grounded:
            send_alert(
                machine_id=machine_id,
                severity="HIGH",
                message=f"Reality anomalies detected. Confidence: {report.confidence_score:.0%}"
            )
""")
    
    print("\n" + "-"*80 + "\n")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """Run all examples"""
    print("\n")
    print("╔" + "="*78 + "╗")
    print("║" + " "*18 + "AGENT REALITY HARNESS EXAMPLES" + " "*30 + "║")
    print("║" + " "*15 + "Grounding AI Outputs in Physical Reality" + " "*22 + "║")
    print("╚" + "="*78 + "╝")
    
    try:
        example_1_basic_grounded_analysis()
        example_2_anomaly_detection()
        example_3_data_quality_assessment()
        example_4_batch_grounded_analysis()
        example_5_sensor_reliability()
        example_6_contradiction_detection()
        example_7_grounding_with_custom_llm()
        example_8_production_deployment()
        
        print("\n" + "="*80)
        print("All examples completed successfully!")
        print("="*80 + "\n")
        
    except Exception as e:
        logger.error(f"Error running examples: {e}", exc_info=True)
        print(f"\nError: {e}")


if __name__ == "__main__":
    main()
