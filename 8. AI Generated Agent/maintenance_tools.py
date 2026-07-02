"""
Maintenance Analysis Tools
Tools for analyzing machine data and generating maintenance recommendations.
"""

import logging
from typing import List, Tuple, Dict, Any
from .machine_models import MachineData, MaintenanceLevel, MaintenanceReport

logger = logging.getLogger(__name__)


class MaintenanceAnalyzer:
    """Analyzes machine data and identifies maintenance needs"""
    
    # Thresholds for different machine types
    VIBRATION_THRESHOLDS = {
        "PUMP": {"CRITICAL": 10, "HIGH": 7, "MEDIUM": 4},
        "MOTOR": {"CRITICAL": 8, "HIGH": 5, "MEDIUM": 3},
        "COMPRESSOR": {"CRITICAL": 12, "HIGH": 8, "MEDIUM": 5},
        "TURBINE": {"CRITICAL": 15, "HIGH": 10, "MEDIUM": 6},
        "BEARING": {"CRITICAL": 5, "HIGH": 3, "MEDIUM": 1.5},
        "HYDRAULIC": {"CRITICAL": 9, "HIGH": 6, "MEDIUM": 4},
        "PNEUMATIC": {"CRITICAL": 7, "HIGH": 4, "MEDIUM": 2},
        "GEAR_BOX": {"CRITICAL": 11, "HIGH": 7, "MEDIUM": 4},
        "CONVEYOR": {"CRITICAL": 8, "HIGH": 5, "MEDIUM": 3},
        "GENERIC": {"CRITICAL": 10, "HIGH": 6, "MEDIUM": 3},
    }
    
    TEMPERATURE_THRESHOLDS = {
        "PUMP": {"CRITICAL": 100, "HIGH": 80, "MEDIUM": 70},
        "MOTOR": {"CRITICAL": 120, "HIGH": 90, "MEDIUM": 75},
        "COMPRESSOR": {"CRITICAL": 110, "HIGH": 85, "MEDIUM": 70},
        "TURBINE": {"CRITICAL": 130, "HIGH": 100, "MEDIUM": 80},
        "BEARING": {"CRITICAL": 90, "HIGH": 70, "MEDIUM": 60},
        "HYDRAULIC": {"CRITICAL": 70, "HIGH": 60, "MEDIUM": 50},
        "PNEUMATIC": {"CRITICAL": 60, "HIGH": 45, "MEDIUM": 35},
        "GEAR_BOX": {"CRITICAL": 100, "HIGH": 80, "MEDIUM": 70},
        "CONVEYOR": {"CRITICAL": 90, "HIGH": 70, "MEDIUM": 60},
        "GENERIC": {"CRITICAL": 100, "HIGH": 80, "MEDIUM": 70},
    }
    
    EFFICIENCY_THRESHOLDS = {
        "LOW": 70,      # Below 70% is low
        "MEDIUM": 80,   # 70-80% is medium
    }

    @staticmethod
    def analyze_vibration(machine_data: MachineData) -> Tuple[str, float]:
        """
        Analyze vibration levels
        Returns: (status, severity_score)
        """
        vibration = machine_data.vibration_level_mm_s
        thresholds = MaintenanceAnalyzer.VIBRATION_THRESHOLDS.get(
            machine_data.machine_type.value,
            MaintenanceAnalyzer.VIBRATION_THRESHOLDS["GENERIC"]
        )
        
        if vibration >= thresholds["CRITICAL"]:
            return "CRITICAL", 1.0
        elif vibration >= thresholds["HIGH"]:
            return "HIGH", 0.75
        elif vibration >= thresholds["MEDIUM"]:
            return "MEDIUM", 0.5
        else:
            return "NORMAL", 0.0

    @staticmethod
    def analyze_temperature(machine_data: MachineData) -> Tuple[str, float]:
        """
        Analyze operating temperature
        Returns: (status, severity_score)
        """
        temp = machine_data.temperature_celsius
        ambient = machine_data.ambient_temperature
        temp_rise = temp - ambient
        
        thresholds = MaintenanceAnalyzer.TEMPERATURE_THRESHOLDS.get(
            machine_data.machine_type.value,
            MaintenanceAnalyzer.TEMPERATURE_THRESHOLDS["GENERIC"]
        )
        
        if temp >= thresholds["CRITICAL"]:
            return "CRITICAL", 1.0
        elif temp >= thresholds["HIGH"]:
            return "HIGH", 0.75
        elif temp >= thresholds["MEDIUM"]:
            return "MEDIUM", 0.5
        elif temp_rise > 40:  # Excessive temperature rise
            return "ELEVATED", 0.4
        else:
            return "NORMAL", 0.0

    @staticmethod
    def analyze_efficiency(machine_data: MachineData) -> Tuple[str, float]:
        """
        Analyze operating efficiency
        Returns: (status, severity_score)
        """
        efficiency = machine_data.efficiency_percentage
        
        if efficiency < MaintenanceAnalyzer.EFFICIENCY_THRESHOLDS["LOW"]:
            return "CRITICAL", 1.0
        elif efficiency < MaintenanceAnalyzer.EFFICIENCY_THRESHOLDS["MEDIUM"]:
            return "LOW", 0.6
        else:
            return "NORMAL", 0.0

    @staticmethod
    def analyze_errors(machine_data: MachineData) -> Tuple[str, float]:
        """
        Analyze error and warning counts
        Returns: (status, severity_score)
        """
        total_issues = machine_data.error_count + machine_data.warning_count
        
        if machine_data.error_count >= 5:
            return "CRITICAL", 1.0
        elif total_issues >= 10:
            return "HIGH", 0.75
        elif total_issues >= 5:
            return "MEDIUM", 0.5
        elif total_issues > 0:
            return "LOW", 0.25
        else:
            return "NORMAL", 0.0

    @staticmethod
    def analyze_maintenance_interval(machine_data: MachineData) -> Tuple[str, float]:
        """
        Analyze maintenance interval compliance
        Returns: (status, severity_score)
        """
        percentage_used = (machine_data.last_maintenance_hours / 
                          machine_data.maintenance_interval_hours * 100)
        
        if percentage_used >= 100:
            return "OVERDUE", 1.0
        elif percentage_used >= 90:
            return "CRITICAL", 0.95
        elif percentage_used >= 80:
            return "HIGH", 0.75
        elif percentage_used >= 60:
            return "MEDIUM", 0.5
        elif percentage_used >= 40:
            return "UPCOMING", 0.25
        else:
            return "OK", 0.0

    @staticmethod
    def analyze_vibration_trend(machine_data: MachineData) -> str:
        """
        Analyze vibration trend based on previous failures and current state
        """
        if machine_data.vibration_level_mm_s > 5 and machine_data.previous_failures > 0:
            return "Degrading - Previous failures detected"
        elif machine_data.vibration_level_mm_s > 3:
            return "Increasing - Monitor closely"
        else:
            return "Stable"

    @staticmethod
    def calculate_overall_health_score(machine_data: MachineData) -> float:
        """
        Calculate overall machine health score (0-1, where 1 is perfect)
        """
        scores = []
        
        # Vibration score
        _, vib_score = MaintenanceAnalyzer.analyze_vibration(machine_data)
        scores.append(1 - vib_score)
        
        # Temperature score
        _, temp_score = MaintenanceAnalyzer.analyze_temperature(machine_data)
        scores.append(1 - temp_score)
        
        # Efficiency score (normalize)
        eff_health = machine_data.efficiency_percentage / 100
        scores.append(eff_health)
        
        # Error score
        _, error_score = MaintenanceAnalyzer.analyze_errors(machine_data)
        scores.append(1 - error_score)
        
        # Maintenance interval score
        _, maint_score = MaintenanceAnalyzer.analyze_maintenance_interval(machine_data)
        scores.append(1 - maint_score)
        
        # Calculate weighted average
        weights = [0.25, 0.20, 0.20, 0.15, 0.20]
        health_score = sum(s * w for s, w in zip(scores, weights))
        
        return max(0, min(1, health_score))

    @staticmethod
    def identify_key_findings(machine_data: MachineData) -> List[str]:
        """
        Identify key findings from machine data
        """
        findings = []
        
        vib_status, _ = MaintenanceAnalyzer.analyze_vibration(machine_data)
        temp_status, _ = MaintenanceAnalyzer.analyze_temperature(machine_data)
        eff_status, _ = MaintenanceAnalyzer.analyze_efficiency(machine_data)
        err_status, _ = MaintenanceAnalyzer.analyze_errors(machine_data)
        maint_status, _ = MaintenanceAnalyzer.analyze_maintenance_interval(machine_data)
        
        if vib_status != "NORMAL":
            findings.append(f"Vibration levels {vib_status.lower()}: {machine_data.vibration_level_mm_s:.2f} mm/s")
        
        if temp_status != "NORMAL":
            findings.append(f"Temperature {temp_status.lower()}: {machine_data.temperature_celsius:.1f}°C")
        
        if eff_status != "NORMAL":
            findings.append(f"Operating efficiency {eff_status.lower()}: {machine_data.efficiency_percentage:.1f}%")
        
        if err_status != "NORMAL":
            findings.append(f"Error rate {err_status.lower()}: {machine_data.error_count} errors, {machine_data.warning_count} warnings")
        
        if maint_status in ["OVERDUE", "CRITICAL"]:
            pct = (machine_data.last_maintenance_hours / machine_data.maintenance_interval_hours * 100)
            findings.append(f"Maintenance {maint_status.lower()}: {pct:.1f}% of interval used")
        
        if machine_data.previous_failures > 0:
            findings.append(f"History of failures: {machine_data.previous_failures} previous failures detected")
        
        if not findings:
            findings.append("Machine operating within normal parameters")
        
        return findings

    @staticmethod
    def identify_risk_factors(machine_data: MachineData) -> List[str]:
        """
        Identify risk factors that could lead to failure
        """
        risk_factors = []
        
        # Bearing risks
        if machine_data.vibration_level_mm_s > 3 and machine_data.noise_level_db > 85:
            risk_factors.append("Potential bearing wear - High vibration and noise")
        
        # Seal/leakage risks
        if machine_data.temperature_celsius > machine_data.ambient_temperature + 35:
            risk_factors.append("Possible seal degradation - Excessive temperature rise")
        
        # Efficiency decline risks
        if machine_data.efficiency_percentage < 75:
            risk_factors.append("Performance degradation detected")
        
        # Cumulative stress
        if machine_data.last_maintenance_hours > machine_data.maintenance_interval_hours * 0.9:
            risk_factors.append("High cumulative operating hours without maintenance")
        
        # Historical pattern
        if machine_data.previous_failures > 0 and machine_data.vibration_level_mm_s > 2:
            risk_factors.append("Recurring failure pattern - Previous failures with elevated vibration")
        
        # Power issues
        if machine_data.current_amperage and machine_data.current_amperage > 50:
            risk_factors.append("High current draw - Possible motor strain")
        
        # Pressure issues
        if machine_data.pressure_bar and machine_data.pressure_bar > 10:
            risk_factors.append("High operating pressure - Increased stress on components")
        
        if not risk_factors:
            risk_factors.append("No critical risk factors identified")
        
        return risk_factors

    @staticmethod
    def recommend_maintenance_level(machine_data: MachineData) -> MaintenanceLevel:
        """
        Determine the maintenance level based on comprehensive analysis
        """
        health_score = MaintenanceAnalyzer.calculate_overall_health_score(machine_data)
        
        vib_status, _ = MaintenanceAnalyzer.analyze_vibration(machine_data)
        temp_status, _ = MaintenanceAnalyzer.analyze_temperature(machine_data)
        eff_status, _ = MaintenanceAnalyzer.analyze_efficiency(machine_data)
        err_status, _ = MaintenanceAnalyzer.analyze_errors(machine_data)
        maint_status, _ = MaintenanceAnalyzer.analyze_maintenance_interval(machine_data)
        
        # Check for critical conditions
        if (vib_status == "CRITICAL" or temp_status == "CRITICAL" or 
            eff_status == "CRITICAL" or err_status == "CRITICAL" or
            maint_status in ["OVERDUE", "CRITICAL"]):
            return MaintenanceLevel.CRITICAL
        
        # Check for high priority
        high_count = sum(1 for s in [vib_status, temp_status, eff_status, err_status] 
                        if s in ["HIGH", "CRITICAL"])
        if high_count >= 2 or maint_status == "HIGH" or health_score < 0.6:
            return MaintenanceLevel.HIGH
        
        # Check for medium priority
        medium_count = sum(1 for s in [vib_status, temp_status, eff_status, err_status] 
                          if s in ["MEDIUM", "HIGH", "CRITICAL"])
        if medium_count >= 2 or health_score < 0.75 or maint_status == "MEDIUM":
            return MaintenanceLevel.MEDIUM
        
        # Check for low priority
        if (vib_status in ["MEDIUM", "HIGH", "CRITICAL"] or 
            temp_status in ["MEDIUM", "HIGH", "CRITICAL"] or
            health_score < 0.85 or
            maint_status == "UPCOMING"):
            return MaintenanceLevel.LOW
        
        return MaintenanceLevel.NO_ACTION

    @staticmethod
    def get_recommended_actions(machine_data: MachineData) -> List[str]:
        """
        Generate specific maintenance actions based on analysis
        """
        actions = []
        
        vib_status, _ = MaintenanceAnalyzer.analyze_vibration(machine_data)
        temp_status, _ = MaintenanceAnalyzer.analyze_temperature(machine_data)
        eff_status, _ = MaintenanceAnalyzer.analyze_efficiency(machine_data)
        
        # Vibration-based actions
        if vib_status in ["CRITICAL", "HIGH"]:
            actions.append("Immediate inspection of bearings and rotating components")
            actions.append("Check shaft alignment and balance")
            actions.append("Inspect coupling condition")
        elif vib_status == "MEDIUM":
            actions.append("Schedule bearing inspection within 1 week")
            actions.append("Monitor vibration trend daily")
        
        # Temperature-based actions
        if temp_status in ["CRITICAL", "HIGH"]:
            actions.append("Check cooling system operation")
            actions.append("Inspect for blocked cooling passages")
            actions.append("Replace or clean filters")
        elif temp_status == "MEDIUM":
            actions.append("Monitor temperature trend")
            actions.append("Ensure adequate ventilation around machine")
        
        # Efficiency-based actions
        if eff_status in ["CRITICAL", "LOW"]:
            actions.append("Perform comprehensive system diagnostics")
            actions.append("Check for internal wear or degradation")
        
        # Standard maintenance
        actions.append("Replace oil and filters according to schedule")
        actions.append("Inspect seals and gaskets for leakage")
        actions.append("Check all fasteners for proper torque")
        
        return actions

    @staticmethod
    def get_spare_parts(machine_data: MachineData) -> List[str]:
        """
        Recommend spare parts based on analysis
        """
        parts = []
        
        # Standard maintenance parts
        if machine_data.machine_type.value in ["MOTOR", "PUMP", "COMPRESSOR"]:
            parts.append("Replacement oil (appropriate grade)")
            parts.append("Oil filter cartridge")
            parts.append("Air filter element")
        
        # Bearing issues
        vib_status, _ = MaintenanceAnalyzer.analyze_vibration(machine_data)
        if vib_status in ["CRITICAL", "HIGH"]:
            parts.append("Bearing set (primary and backup)")
            parts.append("Bearing grease/lubricant")
            parts.append("Seal kit")
        
        # Seal/gasket issues
        temp_status, _ = MaintenanceAnalyzer.analyze_temperature(machine_data)
        if temp_status in ["CRITICAL", "HIGH"]:
            parts.append("Gasket set")
            parts.append("O-ring assortment")
            parts.append("High-temperature sealant")
        
        # Electrical components
        if machine_data.current_amperage and machine_data.current_amperage > 45:
            parts.append("Capacitor bank (if applicable)")
            parts.append("Motor windings inspection kit")
        
        return list(set(parts))  # Remove duplicates

    @staticmethod
    def estimate_downtime(machine_data: MachineData, maintenance_level: MaintenanceLevel) -> float:
        """
        Estimate downtime needed for maintenance (in hours)
        """
        base_downtime = {
            MaintenanceLevel.CRITICAL: 8.0,
            MaintenanceLevel.HIGH: 4.0,
            MaintenanceLevel.MEDIUM: 2.0,
            MaintenanceLevel.LOW: 1.0,
            MaintenanceLevel.NO_ACTION: 0.0,
        }
        
        downtime = base_downtime.get(maintenance_level, 0.0)
        
        # Adjust for machine complexity
        if machine_data.machine_type.value in ["TURBINE", "COMPRESSOR", "GEAR_BOX"]:
            downtime *= 1.5
        
        return downtime
