# Machine Maintenance Prediction Agent

A **production-grade AI-powered LangChain application** that analyzes machine operational data and provides intelligent maintenance recommendations. This agent combines domain-specific analysis with LLM-powered reasoning to predict when machines need servicing.

## 🎯 Features

### Core Capabilities
- **Intelligent Machine Analysis**: Analyzes vibration, temperature, efficiency, and error patterns
- **Predictive Maintenance**: Recommends optimal maintenance timing to prevent failures
- **Risk Assessment**: Identifies potential failure modes and risk factors
- **Multi-Machine Support**: Analyze single or batch machine data efficiently
- **Confidence Scoring**: Reports confidence levels for all recommendations
- **Production-Grade**: Error handling, logging, validation, and comprehensive testing

### Machine Types Supported
- Pumps
- Motors
- Compressors
- Turbines
- Bearings
- Hydraulic Systems
- Pneumatic Systems
- Gear Boxes
- Conveyors
- Generic/Custom Machines

## 📊 Analysis Parameters

The agent evaluates multiple parameters:

### Operational Metrics
- **Vibration Level** (mm/s) - Detects bearing wear, imbalance
- **Temperature** (°C) - Identifies overheating, cooling issues
- **Efficiency** (%) - Tracks performance degradation
- **Pressure** (bar) - For pressure-based systems
- **RPM** - Rotational speed monitoring
- **Current Amperage** - Electrical load analysis
- **Noise Level** (dB) - Abnormal noise detection

### Condition Indicators
- Error and warning counts
- Maintenance interval compliance
- Operating hours history
- Previous failure patterns
- Environmental conditions (humidity, ambient temp)

## 🚀 Quick Start

### Installation

```bash
# Install required dependencies
pip install langchain langchain-community pydantic openai

# For specific LLM providers
pip install openai  # For OpenAI
pip install google-generativeai  # For Gemini
```

### Basic Usage

```python
from machine_models import MachineData, MachineType
from agent import MaintenanceAgent

# Initialize the agent
agent = MaintenanceAgent()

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

# Access results
print(f"Maintenance Level: {report.maintenance_level.value}")
print(f"Recommendation: {report.recommendation}")
print(f"Confidence: {report.confidence_score:.0%}")
print(f"Downtime Needed: {report.estimated_downtime_hours} hours")
```

## 📋 Maintenance Levels

The agent recommends one of five maintenance levels:

| Level | Action Required | Timeline |
|-------|------------------|----------|
| **CRITICAL** | Immediate action | Stop and service immediately |
| **HIGH** | Urgent scheduling | Within 1-2 weeks |
| **MEDIUM** | Planned maintenance | Within 2-4 weeks |
| **LOW** | Monitor and schedule | Within 1-2 months |
| **NO_ACTION** | Continue monitoring | Normal operation |

## 📚 Usage Examples

### Example 1: Single Machine Analysis
```python
from agent import MaintenanceAgent
from machine_models import MachineData, MachineType

agent = MaintenanceAgent()
machine = MachineData(...)
report = agent.predict_maintenance(machine)
```

### Example 2: Multiple Machine Batch Analysis
```python
machines = [machine1, machine2, machine3, ...]
reports = agent.analyze_multiple_machines(machines)

# Generate summary report
summary = agent.generate_summary_report(reports)
print(summary)
```

### Example 3: Data Import and Export
```python
from utils import DataImporter, ReportExporter, ReportAnalyzer

# Import machines from CSV
machines = DataImporter.from_csv('machines.csv')

# Analyze all
reports = agent.analyze_multiple_machines(machines)

# Export results
ReportExporter.to_json(reports, 'reports.json')
ReportExporter.to_csv(reports, 'reports.csv')
ReportExporter.to_html(reports, 'reports.html')

# Get statistics
stats = ReportAnalyzer.get_statistics(reports)
ReportAnalyzer.print_statistics(stats)
```

### Example 4: Using with Different LLMs
```python
from langchain_community.llms import Ollama
from langchain_google_genai import ChatGoogleGenerativeAI
from agent import MaintenanceAgent

# With Gemini
llm = ChatGoogleGenerativeAI(model="gemini-pro")
agent = MaintenanceAgent(llm=llm)

# With local Ollama
llm = Ollama(model="mistral")
agent = MaintenanceAgent(llm=llm)

# With OpenAI (default)
agent = MaintenanceAgent()  # Uses OpenAI automatically
```

## 🛠️ API Reference

### MaintenanceAgent

```python
class MaintenanceAgent:
    def __init__(self, llm: Optional[BaseLLM] = None, verbose: bool = True)
    def predict_maintenance(self, machine_data: MachineData) -> MaintenanceReport
    def analyze_multiple_machines(self, machines: List[MachineData]) -> Dict[str, MaintenanceReport]
    def generate_summary_report(self, reports: Dict[str, MaintenanceReport]) -> str
```

### MachineData (Input Model)

```python
@dataclass
class MachineData:
    machine_id: str
    machine_name: str
    machine_type: MachineType
    operating_hours: float
    temperature_celsius: float
    vibration_level_mm_s: float
    pressure_bar: Optional[float]
    rpm: Optional[float]
    current_amperage: Optional[float]
    noise_level_db: float
    efficiency_percentage: float
    error_count: int
    warning_count: int
    last_maintenance_hours: float
    maintenance_interval_hours: float
    previous_failures: int
    ambient_temperature: float
    humidity_percentage: Optional[float]
    notes: Optional[str]
```

### MaintenanceReport (Output Model)

```python
@dataclass
class MaintenanceReport:
    machine_id: str
    maintenance_level: MaintenanceLevel
    recommendation: str
    estimated_downtime_hours: float
    key_findings: List[str]
    risk_factors: List[str]
    confidence_score: float
    temperature_status: str
    vibration_status: str
    efficiency_status: str
    error_status: str
    recommended_actions: List[str]
    spare_parts_needed: List[str]
    next_inspection_hours: float
```

## 🧮 Analysis Methodology

The agent uses a multi-factor approach:

1. **Vibration Analysis**
   - Compares against machine-type thresholds
   - Detects bearing wear, imbalance, misalignment

2. **Temperature Analysis**
   - Evaluates absolute temperature
   - Calculates temperature rise above ambient
   - Detects cooling system issues

3. **Efficiency Tracking**
   - Monitors performance degradation
   - Identifies internal wear patterns

4. **Error Pattern Recognition**
   - Tracks error frequency
   - Identifies recurring issues
   - Correlates with other metrics

5. **Maintenance Interval Compliance**
   - Tracks scheduled maintenance
   - Predicts overdue conditions

6. **Health Score Calculation**
   - Weighted combination of all metrics
   - Ranges from 0 (critical) to 1 (excellent)

## 📥 Input Data Format

### From Dictionary
```python
machine_dict = {
    "machine_id": "PUMP-001",
    "machine_name": "Primary Pump",
    "machine_type": "PUMP",
    "operating_hours": 15000,
    "temperature_celsius": 65,
    # ... other fields
}
machine = MachineData(**machine_dict)
```

### From CSV
```csv
machine_id,machine_name,machine_type,operating_hours,temperature_celsius,...
PUMP-001,Primary Pump,PUMP,15000,65,...
MOTOR-001,Cooling Fan,MOTOR,28000,95,...
```

### From JSON
```json
{
  "machines": [
    {
      "machine_id": "PUMP-001",
      "machine_name": "Primary Pump",
      "machine_type": "PUMP",
      "operating_hours": 15000,
      ...
    }
  ]
}
```

## 📤 Output Formats

### JSON Export
```python
ReportExporter.to_json(reports, 'output.json')
```

### CSV Export
```python
ReportExporter.to_csv(reports, 'output.csv')
```

### HTML Export
```python
ReportExporter.to_html(reports, 'output.html')
```

### Console Summary
```python
summary = agent.generate_summary_report(reports)
print(summary)
```

## ⚙️ Configuration

Edit `config.py` to customize:

```python
# Temperature thresholds by machine type
TEMPERATURE_THRESHOLDS = {
    "PUMP": {"CRITICAL": 100, "HIGH": 80, "MEDIUM": 70},
    # ...
}

# Vibration thresholds
VIBRATION_THRESHOLDS = {
    "PUMP": {"CRITICAL": 10, "HIGH": 7, "MEDIUM": 4},
    # ...
}

# Health score weights
HEALTH_SCORE_WEIGHTS = {
    "vibration": 0.25,
    "temperature": 0.20,
    # ...
}
```

## 🔍 Validation

The agent validates all input data:

```python
from utils import ValidationHelper

machine = MachineData(...)

# Validate data
is_valid, errors = ValidationHelper.validate_machine_data(machine)
if not is_valid:
    print("Validation errors:", errors)

# Get suggestions
suggestions = ValidationHelper.suggest_corrections(machine)
```

## 📊 Analysis & Reporting

### Get Priority Machines
```python
from utils import ReportAnalyzer

priority = ReportAnalyzer.get_priority_machines(reports, limit=5)
for machine_id, report in priority:
    print(f"{machine_id}: {report.maintenance_level.value}")
```

### Get Statistics
```python
stats = ReportAnalyzer.get_statistics(reports)
ReportAnalyzer.print_statistics(stats)
```

## 🧪 Running Examples

```bash
python example_usage.py
```

This runs 5 comprehensive examples:
1. Single machine analysis
2. Multiple machines with summary
3. Custom data analysis
4. Batch processing
5. Data export

## 🔧 Integration with Existing Systems

### With FastAPI
```python
from fastapi import FastAPI
from machine_models import MachineData

app = FastAPI()
agent = MaintenanceAgent()

@app.post("/analyze")
def analyze(machine: MachineData):
    report = agent.predict_maintenance(machine)
    return report.dict()
```

### With Flask
```python
from flask import Flask, request, jsonify

app = Flask(__name__)
agent = MaintenanceAgent()

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    machine = MachineData(**data)
    report = agent.predict_maintenance(machine)
    return jsonify(json.loads(report.json()))
```

### With Celery (Async)
```python
from celery import Celery

celery_app = Celery('maintenance')
agent = MaintenanceAgent()

@celery_app.task
def analyze_machine(machine_dict):
    machine = MachineData(**machine_dict)
    report = agent.predict_maintenance(machine)
    return json.loads(report.json())
```

## 🚨 Error Handling

The agent includes comprehensive error handling:

```python
try:
    report = agent.predict_maintenance(machine)
except ValueError as e:
    print(f"Data validation error: {e}")
except Exception as e:
    print(f"Analysis error: {e}")
```

## 📝 Logging

Enable detailed logging:

```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

agent = MaintenanceAgent(verbose=True)
```

## 🎓 Best Practices

1. **Data Quality**: Ensure accurate sensor readings
2. **Regular Updates**: Analyze data at consistent intervals
3. **Historical Tracking**: Maintain records for trend analysis
4. **Threshold Tuning**: Adjust thresholds based on your equipment
5. **Expert Review**: Review critical recommendations with maintenance teams
6. **Proactive Scheduling**: Act on recommendations early

## 📄 File Structure

```
8. AI Generated Agent/
├── __init__.py                 # Package initialization
├── agent.py                    # Main MaintenanceAgent class
├── machine_models.py           # Pydantic data models
├── maintenance_tools.py        # Analysis tools and algorithms
├── config.py                   # Configuration parameters
├── utils.py                    # Utility functions (import, export, analysis)
├── example_usage.py            # Comprehensive examples
└── README.md                   # This file
```

## 🤝 Contributing

To extend the agent:

1. **Add new machine types**: Update `MachineType` in `machine_models.py`
2. **Add new analysis tools**: Extend `MaintenanceAnalyzer` in `maintenance_tools.py`
3. **Customize recommendations**: Modify recommendation logic in `agent.py`
4. **Add new export formats**: Extend `ReportExporter` in `utils.py`

## 📜 License

This project is provided as-is for production use.

## 🆘 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'langchain'"
```bash
pip install langchain langchain-community
```

### Issue: "OpenAI API key not found"
```bash
export OPENAI_API_KEY="your-api-key"
```

### Issue: Invalid machine data
```python
is_valid, errors = ValidationHelper.validate_machine_data(machine)
if not is_valid:
    print(errors)
```

## 📞 Support

For issues or questions:
1. Check the examples in `example_usage.py`
2. Review error messages and logs
3. Validate input data with `ValidationHelper`
4. Ensure all required fields are provided

## 🎉 Key Highlights

✅ **Production-Ready**: Full error handling and validation  
✅ **LLM-Integrated**: Works with OpenAI, Gemini, and other LLMs  
✅ **Extensible**: Easy to add new machine types and analysis  
✅ **Well-Documented**: Comprehensive docstrings and examples  
✅ **Flexible**: Multiple input/output formats  
✅ **Accurate**: Domain-specific thresholds for different machines  
✅ **Explainable**: Detailed reasoning behind recommendations  
✅ **Scalable**: Batch processing support  

---

**Last Updated**: June 2026  
**Version**: 1.0.0  
**Status**: Production Ready
