"""
Machine Data Models
Pydantic models for machine parameters and maintenance reports.
"""

from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class MaintenanceLevel(str, Enum):
    """Maintenance urgency levels"""
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    NO_ACTION = "NO_ACTION"


class MachineType(str, Enum):
    """Types of machines supported"""
    PUMP = "PUMP"
    MOTOR = "MOTOR"
    COMPRESSOR = "COMPRESSOR"
    TURBINE = "TURBINE"
    BEARING = "BEARING"
    HYDRAULIC = "HYDRAULIC"
    PNEUMATIC = "PNEUMATIC"
    GEAR_BOX = "GEAR_BOX"
    CONVEYOR = "CONVEYOR"
    GENERIC = "GENERIC"


class MachineData(BaseModel):
    """Machine operational data"""
    
    # Identification
    machine_id: str = Field(..., description="Unique machine identifier")
    machine_name: str = Field(..., description="Human-readable machine name")
    machine_type: MachineType = Field(..., description="Type of machine")
    
    # Operational metrics
    operating_hours: float = Field(..., ge=0, description="Total operating hours")
    temperature_celsius: float = Field(..., description="Current operating temperature")
    vibration_level_mm_s: float = Field(..., ge=0, description="Vibration amplitude in mm/s")
    pressure_bar: Optional[float] = Field(None, ge=0, description="Operating pressure in bar")
    rpm: Optional[float] = Field(None, ge=0, description="Rotations per minute")
    current_amperage: Optional[float] = Field(None, ge=0, description="Current draw in amperes")
    
    # Condition indicators
    noise_level_db: float = Field(..., ge=0, description="Noise level in decibels")
    efficiency_percentage: float = Field(..., ge=0, le=100, description="Operating efficiency percentage")
    error_count: int = Field(default=0, ge=0, description="Number of errors in last 24 hours")
    warning_count: int = Field(default=0, ge=0, description="Number of warnings in last 24 hours")
    
    # Maintenance history
    last_maintenance_hours: float = Field(default=0, ge=0, description="Hours since last maintenance")
    maintenance_interval_hours: float = Field(..., ge=100, description="Recommended maintenance interval")
    previous_failures: int = Field(default=0, ge=0, description="Number of previous failures")
    
    # Environmental
    ambient_temperature: float = Field(..., description="Ambient temperature in Celsius")
    humidity_percentage: Optional[float] = Field(None, ge=0, le=100, description="Humidity percentage")
    
    # Metadata
    timestamp: datetime = Field(default_factory=datetime.now, description="Data collection timestamp")
    notes: Optional[str] = Field(None, description="Additional notes or observations")

    @validator('temperature_celsius')
    def validate_temperature(cls, v):
        """Validate temperature is within reasonable operating range"""
        if v < -50 or v > 200:
            raise ValueError('Temperature should be between -50°C and 200°C')
        return v

    @validator('vibration_level_mm_s')
    def validate_vibration(cls, v):
        """Validate vibration levels"""
        if v > 100:
            raise ValueError('Vibration level seems abnormally high')
        return v

    class Config:
        use_enum_values = False
        json_schema_extra = {
            "example": {
                "machine_id": "PUMP-001",
                "machine_name": "Main Water Pump",
                "machine_type": "PUMP",
                "operating_hours": 15000,
                "temperature_celsius": 65,
                "vibration_level_mm_s": 3.2,
                "pressure_bar": 8.5,
                "rpm": 1800,
                "current_amperage": 45,
                "noise_level_db": 78,
                "efficiency_percentage": 92,
                "error_count": 1,
                "warning_count": 2,
                "last_maintenance_hours": 500,
                "maintenance_interval_hours": 1000,
                "previous_failures": 1,
                "ambient_temperature": 25,
                "humidity_percentage": 65,
                "notes": "Recent bearing noise, monitor closely"
            }
        }


class MaintenanceReport(BaseModel):
    """Maintenance recommendation report"""
    
    machine_id: str = Field(..., description="Machine identifier")
    timestamp: datetime = Field(default_factory=datetime.now)
    
    # Recommendations
    maintenance_level: MaintenanceLevel = Field(..., description="Urgency of maintenance")
    recommendation: str = Field(..., description="Specific maintenance recommendation")
    estimated_downtime_hours: float = Field(..., ge=0, description="Estimated downtime needed")
    
    # Analysis
    key_findings: List[str] = Field(default_factory=list, description="Key findings from analysis")
    risk_factors: List[str] = Field(default_factory=list, description="Identified risk factors")
    confidence_score: float = Field(default=0.85, ge=0, le=1, description="Confidence in recommendation (0-1)")
    
    # Detailed metrics
    temperature_status: str = Field(default="NORMAL", description="Temperature condition status")
    vibration_status: str = Field(default="NORMAL", description="Vibration condition status")
    efficiency_status: str = Field(default="NORMAL", description="Efficiency condition status")
    error_status: str = Field(default="NORMAL", description="Error rate status")
    
    # Actions
    recommended_actions: List[str] = Field(default_factory=list, description="Recommended maintenance actions")
    spare_parts_needed: List[str] = Field(default_factory=list, description="Spare parts to order")
    next_inspection_hours: Optional[float] = Field(None, description="Hours until next inspection")
    
    # Metadata
    analysis_notes: Optional[str] = Field(None, description="Additional analysis notes")
    model_version: str = Field(default="1.0.0", description="Agent model version")

    class Config:
        json_schema_extra = {
            "example": {
                "machine_id": "PUMP-001",
                "maintenance_level": "MEDIUM",
                "recommendation": "Schedule preventive maintenance within 2 weeks",
                "estimated_downtime_hours": 4,
                "key_findings": [
                    "Vibration levels increasing",
                    "Temperature slightly elevated"
                ],
                "risk_factors": [
                    "Bearing wear detected",
                    "Seal degradation possible"
                ],
                "confidence_score": 0.88,
                "recommended_actions": [
                    "Replace oil and filters",
                    "Inspect bearings",
                    "Check seal integrity"
                ],
                "spare_parts_needed": [
                    "Motor oil (20L)",
                    "Oil filter",
                    "Seal kit"
                ],
                "next_inspection_hours": 500
            }
        }
