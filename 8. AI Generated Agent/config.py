"""
Configuration and constants for the maintenance agent
"""

from typing import Dict

# API Configuration
API_CONFIG = {
    "openai": {
        "model": "gpt-3.5-turbo",
        "temperature": 0.3,
        "max_tokens": 1000,
    },
    "gemini": {
        "model": "gemini-pro",
        "temperature": 0.3,
    }
}

# Machine type specific configurations
MACHINE_CONFIGS = {
    "PUMP": {
        "expected_lifespan_hours": 50000,
        "critical_temperature": 100,
        "critical_vibration": 10,
        "common_failures": ["Bearing wear", "Seal leakage", "Cavitation"],
    },
    "MOTOR": {
        "expected_lifespan_hours": 60000,
        "critical_temperature": 120,
        "critical_vibration": 8,
        "common_failures": ["Winding breakdown", "Bearing failure", "Overheating"],
    },
    "COMPRESSOR": {
        "expected_lifespan_hours": 40000,
        "critical_temperature": 110,
        "critical_vibration": 12,
        "common_failures": ["Valve sticking", "Oil carryover", "Head gasket failure"],
    },
    "TURBINE": {
        "expected_lifespan_hours": 100000,
        "critical_temperature": 130,
        "critical_vibration": 15,
        "common_failures": ["Blade erosion", "Bearing damage", "Rotor imbalance"],
    },
    "BEARING": {
        "expected_lifespan_hours": 20000,
        "critical_temperature": 90,
        "critical_vibration": 5,
        "common_failures": ["Rolling element spalling", "Race wear", "Lubrication failure"],
    },
}

# Alert thresholds
ALERT_THRESHOLDS = {
    "temperature_critical_delta": 50,  # degrees above ambient
    "vibration_increasing_trend": 0.5,  # mm/s per week
    "efficiency_declining_rate": 2.0,  # percent per week
    "error_spike_count": 5,  # errors in 24 hours
}

# Maintenance recommendation parameters
MAINTENANCE_PARAMS = {
    "inspection_before_critical": 0.8,  # 80% of maintenance interval
    "critical_threshold": 0.95,  # 95% of interval
    "routine_interval_days": 30,
}

# Logging configuration
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file": "maintenance_agent.log"
}

# Health score weight factors
HEALTH_SCORE_WEIGHTS = {
    "vibration": 0.25,
    "temperature": 0.20,
    "efficiency": 0.20,
    "errors": 0.15,
    "maintenance_interval": 0.20,
}

# Confidence score factors
CONFIDENCE_FACTORS = {
    "data_quality": 0.95,
    "model_accuracy": 0.90,
    "historical_data": 0.85,
}
