"""
Quick Start Guide - Machine Maintenance Agent
Get up and running in 5 minutes!
"""

# ============================================================================
# QUICK START GUIDE - 5 MINUTE SETUP
# ============================================================================

# Step 1: Install Dependencies
# ────────────────────────────────────────────────────────────────────────
# pip install langchain langchain-community pydantic openai

# Step 2: Set OpenAI API Key (if using OpenAI)
# ────────────────────────────────────────────────────────────────────────
# On Windows PowerShell:
# $env:OPENAI_API_KEY = "your-api-key-here"
# 
# On Linux/Mac:
# export OPENAI_API_KEY="your-api-key-here"

# Step 3: Run the Agent
# ────────────────────────────────────────────────────────────────────────

from machine_models import MachineData, MachineType
from agent import MaintenanceAgent

# Initialize the agent (automatically uses OpenAI if available)
agent = MaintenanceAgent(verbose=True)

# Create machine data
machine = MachineData(
    machine_id="PUMP-001",
    machine_name="Main Water Pump",
    machine_type=MachineType.PUMP,
    operating_hours=15000,
    temperature_celsius=65,
    vibration_level_mm_s=3.2,
    pressure_bar=8.5,
    rpm=1800,
    current_amperage=45,
    noise_level_db=78,
    efficiency_percentage=92,
    error_count=1,
    warning_count=2,
    last_maintenance_hours=500,
    maintenance_interval_hours=1000,
    previous_failures=1,
    ambient_temperature=25,
    humidity_percentage=65,
    notes="Recent bearing noise, monitor closely"
)

# Get maintenance recommendation
report = agent.predict_maintenance(machine)

# Display results
print(f"\n{'='*70}")
print(f"MAINTENANCE REPORT FOR: {machine.machine_name}")
print(f"{'='*70}")
print(f"Machine ID: {report.machine_id}")
print(f"Priority Level: {report.maintenance_level.value}")
print(f"Recommendation: {report.recommendation}")
print(f"Confidence: {report.confidence_score:.0%}")
print(f"Estimated Downtime: {report.estimated_downtime_hours} hours")
print(f"\nKey Findings:")
for finding in report.key_findings:
    print(f"  • {finding}")
print(f"\nRecommended Actions:")
for i, action in enumerate(report.recommended_actions[:3], 1):
    print(f"  {i}. {action}")
print(f"{'='*70}\n")


# ============================================================================
# EXAMPLE 2: ANALYZE MULTIPLE MACHINES
# ============================================================================

from machine_models import MachineType

# Create multiple machines
machines = [
    MachineData(
        machine_id="PUMP-001",
        machine_name="Main Pump",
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
        notes="Good condition"
    ),
    MachineData(
        machine_id="MOTOR-002",
        machine_name="Fan Motor",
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
        notes="Monitor temperature"
    ),
]

# Analyze all machines
reports = agent.analyze_multiple_machines(machines)

# Generate summary
summary = agent.generate_summary_report(reports)
print(summary)


# ============================================================================
# EXAMPLE 3: IMPORT FROM CSV AND EXPORT RESULTS
# ============================================================================

from utils import DataImporter, ReportExporter

# Option 1: Import from CSV
# First, create a CSV file with machine data
# machines = DataImporter.from_csv('machines.csv')

# Analyze machines
# reports = agent.analyze_multiple_machines(machines)

# Export results
# ReportExporter.to_json(reports, 'maintenance_reports.json')
# ReportExporter.to_csv(reports, 'maintenance_summary.csv')
# ReportExporter.to_html(reports, 'maintenance_report.html')


# ============================================================================
# EXAMPLE 4: CUSTOM LLM PROVIDER
# ============================================================================

# Using Gemini instead of OpenAI:
# from langchain_google_genai import ChatGoogleGenerativeAI
# 
# llm = ChatGoogleGenerativeAI(model="gemini-pro")
# agent = MaintenanceAgent(llm=llm)
# report = agent.predict_maintenance(machine)


# ============================================================================
# EXAMPLE 5: DATA VALIDATION
# ============================================================================

from utils import ValidationHelper

# Validate machine data
machine = MachineData(...)
is_valid, errors = ValidationHelper.validate_machine_data(machine)

if not is_valid:
    print("Validation errors:")
    for error in errors:
        print(f"  - {error}")
else:
    print("Data validation passed!")


# ============================================================================
# QUICK REFERENCE - MAINTENANCE LEVELS
# ============================================================================
"""
CRITICAL  → STOP operations immediately. Service required now.
HIGH      → Schedule maintenance within 1-2 weeks
MEDIUM    → Plan maintenance within 2-4 weeks  
LOW       → Monitor and schedule within 1-2 months
NO_ACTION → Continue normal operation
"""


# ============================================================================
# QUICK REFERENCE - MACHINE TYPES
# ============================================================================
"""
PUMP        - Centrifugal, reciprocating pumps
MOTOR       - Electric motors, AC/DC
COMPRESSOR  - Air, gas compressors
TURBINE     - Gas, steam, water turbines
BEARING     - Ball, roller, thrust bearings
HYDRAULIC   - Hydraulic systems
PNEUMATIC   - Pneumatic systems
GEAR_BOX    - Gearboxes, reducers
CONVEYOR    - Conveyor systems
GENERIC     - Other/custom machines
"""


# ============================================================================
# COMMON PARAMETERS
# ============================================================================
"""
Required Fields:
  - machine_id: str              # Unique identifier (e.g., "PUMP-001")
  - machine_name: str            # Human-readable name
  - machine_type: MachineType    # One of the types above
  - operating_hours: float       # Total hours operated
  - temperature_celsius: float   # Current operating temperature
  - vibration_level_mm_s: float  # Vibration in mm/s
  - noise_level_db: float        # Noise level in decibels
  - efficiency_percentage: float # Operating efficiency (0-100)
  - error_count: int             # Errors in last 24h
  - warning_count: int           # Warnings in last 24h
  - last_maintenance_hours: float# Hours since last maintenance
  - maintenance_interval_hours: float # Recommended interval
  - previous_failures: int       # Number of previous failures
  - ambient_temperature: float   # Ambient temperature

Optional Fields:
  - pressure_bar: float          # Operating pressure
  - rpm: float                   # Rotations per minute
  - current_amperage: float      # Current draw (amps)
  - humidity_percentage: float   # Humidity level
  - notes: str                   # Additional notes
"""


# ============================================================================
# TROUBLESHOOTING
# ============================================================================
"""
1. "ModuleNotFoundError: No module named 'langchain'"
   → Run: pip install langchain langchain-community

2. "OpenAI API key not found"
   → Set environment variable: OPENAI_API_KEY=your-key

3. "ValidationError: field required"
   → Check that all required fields are provided

4. "LLM recommendation failed"
   → Agent falls back to rule-based recommendations automatically

5. Results don't seem correct
   → Verify sensor data accuracy
   → Use ValidationHelper.validate_machine_data()
   → Review machine_type matches actual equipment
"""


# ============================================================================
# NEXT STEPS
# ============================================================================
"""
1. Run example_usage.py for comprehensive examples
2. Read README.md for detailed documentation
3. Check config.py to customize thresholds
4. Integrate with your data sources (CSV, database, API)
5. Set up automated reporting (scheduled reports)
6. Deploy as REST API or async worker
"""


if __name__ == "__main__":
    print("Quick Start Guide - Machine Maintenance Agent")
    print("See source code for examples and documentation")
