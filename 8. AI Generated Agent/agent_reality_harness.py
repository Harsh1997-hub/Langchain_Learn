"""
Agent Reality Harness
Ensures all agent outputs are grounded in real-world constraints and practical limitations.
Validates recommendations against physics, equipment capabilities, and historical patterns.
"""

import logging
import json
from typing import Dict, List, Tuple, Optional, Any
from datetime import datetime, timedelta
from dataclasses import dataclass

from machine_models import (
    MachineData, MaintenanceReport, MaintenanceLevel, MachineType
)
from agent import MaintenanceAgent
from maintenance_tools import MaintenanceAnalyzer

logger = logging.getLogger(__name__)


@dataclass
class RealityCheckResult:
    """Result of reality checks on a report"""
    is_grounded: bool
    confidence_adjustment: float  # 0-1, adjustment factor
    warnings: List[str]
    corrections: Dict[str, Any]
    analysis_notes: str


class PhysicalLawValidator:
    """Validates outputs against physical laws and engineering principles"""
    
    @staticmethod
    def check_temperature_physics(machine_data: MachineData, report: MaintenanceReport) -> Tuple[bool, str]:
        """
        Validate temperature analysis follows thermodynamic principles
        
        Physical constraints:
        - Temperature rise should be proportional to load/friction
        - Excessive rise suggests bearing wear or cooling failure
        - Operating temp cannot exceed max material tolerance
        """
        temp_rise = machine_data.temperature_celsius - machine_data.ambient_temperature
        
        # Check for unrealistic temperature patterns
        if machine_data.efficiency_percentage > 95 and temp_rise > 40:
            # High efficiency should not have high temp rise
            return False, "Physical anomaly: High efficiency with excessive temperature rise"
        
        if machine_data.vibration_level_mm_s < 1.0 and temp_rise > 50:
            # Low vibration with high temp rise suggests measurement error
            return False, "Physical anomaly: Low vibration but high temperature rise"
        
        if machine_data.efficiency_percentage < 50 and temp_rise < 10:
            # Poor efficiency should correlate with heat generation
            return False, "Physical anomaly: Low efficiency but normal temperature"
        
        return True, "Temperature physics check passed"
    
    @staticmethod
    def check_vibration_mechanics(machine_data: MachineData, report: MaintenanceReport) -> Tuple[bool, str]:
        """
        Validate vibration analysis against mechanical principles
        
        Physical constraints:
        - Vibration increases with worn bearings (non-linear)
        - Vibration inversely related to maintenance
        - Excessive vibration should cause audible noise
        """
        # Check vibration-noise correlation
        if machine_data.vibration_level_mm_s > 6 and machine_data.noise_level_db < 80:
            return False, "Physical anomaly: High vibration without corresponding noise"
        
        # Check vibration-failure correlation
        if machine_data.vibration_level_mm_s > 10 and machine_data.previous_failures == 0:
            # High vibration should correlate with failure history
            return False, "Anomaly: Extreme vibration but no failure history - likely sensor malfunction"
        
        # Check maintenance impact
        if (machine_data.last_maintenance_hours < 50 and 
            machine_data.vibration_level_mm_s > 5):
            return False, "Physical anomaly: Recently serviced but high vibration"
        
        return True, "Vibration mechanics check passed"
    
    @staticmethod
    def check_efficiency_dynamics(machine_data: MachineData) -> Tuple[bool, str]:
        """
        Validate efficiency measurements against energy conservation
        
        Physical constraints:
        - Efficiency cannot exceed theoretical maximum
        - Efficiency decreases with wear (monotonic in time)
        - Perfect efficiency is physically impossible
        """
        if machine_data.efficiency_percentage > 100:
            return False, "Impossible: Efficiency cannot exceed 100%"
        
        if machine_data.efficiency_percentage > 98:
            return False, "Improbable: Efficiency above 98% is unrealistic for industrial equipment"
        
        # Very high efficiency with poor maintenance pattern
        if (machine_data.efficiency_percentage > 95 and 
            machine_data.last_maintenance_hours > machine_data.maintenance_interval_hours * 0.9):
            return False, "Improbable: Extremely high efficiency near maintenance deadline"
        
        return True, "Efficiency dynamics check passed"
    
    @staticmethod
    def check_error_count_realism(machine_data: MachineData) -> Tuple[bool, str]:
        """
        Validate error counts are realistic
        
        Constraints:
        - Error count should correlate with maintenance level
        - Massive error spikes suggest system malfunction
        - Errors should trend with other metrics
        """
        # Extreme error counts
        if machine_data.error_count > 50:
            return False, "Extreme error count suggests sensor/logging malfunction"
        
        # Error vs vibration mismatch
        if machine_data.error_count > 10 and machine_data.vibration_level_mm_s < 1:
            return False, "Anomaly: High errors but normal vibration"
        
        # Error spike probability
        if machine_data.error_count > 20 and machine_data.warning_count < 5:
            return False, "Anomaly: Severe errors with minimal warnings - unlikely pattern"
        
        return True, "Error count realism check passed"


class EquipmentCapabilityValidator:
    """Validates outputs against equipment design capabilities"""
    
    # Equipment specifications
    EQUIPMENT_SPECS = {
        MachineType.PUMP: {
            "max_safe_temp": 100,
            "max_safe_vibration": 10,
            "min_service_hours": 200,
            "typical_lifespan_hours": 50000,
            "service_frequency_hours": 1000,
        },
        MachineType.MOTOR: {
            "max_safe_temp": 120,
            "max_safe_vibration": 8,
            "min_service_hours": 300,
            "typical_lifespan_hours": 60000,
            "service_frequency_hours": 1000,
        },
        MachineType.COMPRESSOR: {
            "max_safe_temp": 110,
            "max_safe_vibration": 12,
            "min_service_hours": 250,
            "typical_lifespan_hours": 40000,
            "service_frequency_hours": 800,
        },
        MachineType.TURBINE: {
            "max_safe_temp": 130,
            "max_safe_vibration": 15,
            "min_service_hours": 500,
            "typical_lifespan_hours": 100000,
            "service_frequency_hours": 1500,
        },
        MachineType.BEARING: {
            "max_safe_temp": 90,
            "max_safe_vibration": 5,
            "min_service_hours": 100,
            "typical_lifespan_hours": 20000,
            "service_frequency_hours": 800,
        },
    }
    
    @staticmethod
    def check_operating_within_design_limits(
        machine_data: MachineData,
        report: MaintenanceReport
    ) -> Tuple[bool, str]:
        """
        Verify equipment is operating within design specifications
        """
        specs = EquipmentCapabilityValidator.EQUIPMENT_SPECS.get(
            machine_data.machine_type,
            EquipmentCapabilityValidator.EQUIPMENT_SPECS[MachineType.GENERIC] if hasattr(MachineType, 'GENERIC') else {}
        )
        
        if not specs:
            return True, "No specification data available"
        
        # Check temperature
        if machine_data.temperature_celsius > specs["max_safe_temp"]:
            return False, f"Operating temperature exceeds design limit ({specs['max_safe_temp']}°C)"
        
        # Check vibration
        if machine_data.vibration_level_mm_s > specs["max_safe_vibration"]:
            return False, f"Vibration exceeds design limit ({specs['max_safe_vibration']} mm/s)"
        
        return True, "Operating within design specifications"
    
    @staticmethod
    def check_service_interval_realism(
        machine_data: MachineData,
        maintenance_level: MaintenanceLevel
    ) -> Tuple[bool, str]:
        """
        Verify recommended service interval is realistic
        """
        specs = EquipmentCapabilityValidator.EQUIPMENT_SPECS.get(
            machine_data.machine_type,
            {}
        )
        
        if not specs:
            return True, "No specification data available"
        
        typical_interval = specs.get("service_frequency_hours", 1000)
        
        # Interval should be reasonable percentage of typical
        if machine_data.maintenance_interval_hours > typical_interval * 3:
            return False, f"Service interval unrealistic ({machine_data.maintenance_interval_hours}h vs typical {typical_interval}h)"
        
        if machine_data.maintenance_interval_hours < typical_interval / 5:
            return False, f"Service interval too frequent ({machine_data.maintenance_interval_hours}h)"
        
        return True, "Service interval realistic"
    
    @staticmethod
    def check_downtime_estimate_realism(report: MaintenanceReport) -> Tuple[bool, str]:
        """
        Verify downtime estimate is practical
        """
        # Downtime limits
        if report.estimated_downtime_hours < 0.5:
            return False, "Downtime estimate too low (< 30 minutes)"
        
        if report.estimated_downtime_hours > 48:
            return False, "Downtime estimate too high (> 48 hours)"
        
        # Maintenance level correlation
        level_downtimes = {
            MaintenanceLevel.CRITICAL: (4, 24),
            MaintenanceLevel.HIGH: (2, 8),
            MaintenanceLevel.MEDIUM: (1, 4),
            MaintenanceLevel.LOW: (0.5, 2),
            MaintenanceLevel.NO_ACTION: (0, 0),
        }
        
        min_time, max_time = level_downtimes.get(report.maintenance_level, (0, 24))
        
        if not (min_time <= report.estimated_downtime_hours <= max_time):
            return False, f"Downtime inconsistent with maintenance level {report.maintenance_level.value}"
        
        return True, "Downtime estimate realistic"


class HistoricalPatternValidator:
    """Validates recommendations against historical patterns"""
    
    @staticmethod
    def check_failure_pattern_consistency(machine_data: MachineData) -> Tuple[bool, str]:
        """
        Check if failure history makes sense
        """
        # Machines with multiple failures should show warning signs
        if machine_data.previous_failures > 3:
            # Should show elevated metrics
            if (machine_data.vibration_level_mm_s < 2 and 
                machine_data.temperature_celsius < machine_data.ambient_temperature + 20):
                return False, "History of failures but no warning indicators present"
        
        return True, "Failure pattern consistent"
    
    @staticmethod
    def check_operating_hours_consistency(machine_data: MachineData) -> Tuple[bool, str]:
        """
        Verify operating hours make sense
        """
        # Operating hours should be >= maintenance hours
        if machine_data.operating_hours < machine_data.last_maintenance_hours:
            return False, "Operating hours less than maintenance hours - data inconsistent"
        
        # Extreme operating hours
        if machine_data.operating_hours > 500000:
            return False, "Operating hours unrealistic (> 500,000h)"
        
        return True, "Operating hours consistent"
    
    @staticmethod
    def check_degradation_pattern(machine_data: MachineData) -> Tuple[bool, str]:
        """
        Check if metrics show realistic degradation patterns
        """
        # As machines age, efficiency should decline or stay same, not improve drastically
        hours_ratio = machine_data.operating_hours / (machine_data.maintenance_interval_hours or 1)
        
        if hours_ratio > 10 and machine_data.efficiency_percentage > 95:
            # Very old machine with extremely high efficiency is unlikely
            return False, "Unrealistic efficiency for heavily used equipment"
        
        return True, "Degradation pattern realistic"


class ConfidenceAdjuster:
    """Adjusts confidence scores based on data quality and anomalies"""
    
    @staticmethod
    def assess_data_quality(machine_data: MachineData) -> Tuple[float, List[str]]:
        """
        Assess overall data quality and return adjustment factor
        Returns: (adjustment_factor, quality_issues)
        """
        adjustment = 1.0
        issues = []
        
        # Check for missing optional fields
        missing_fields = 0
        if machine_data.pressure_bar is None:
            missing_fields += 1
        if machine_data.rpm is None:
            missing_fields += 1
        if machine_data.current_amperage is None:
            missing_fields += 1
        if machine_data.humidity_percentage is None:
            missing_fields += 1
        
        if missing_fields > 2:
            adjustment *= 0.85
            issues.append(f"Multiple optional fields missing ({missing_fields})")
        
        # Check for suspiciously round numbers (may be estimates)
        round_count = 0
        if machine_data.operating_hours % 5000 == 0:
            round_count += 1
        if machine_data.vibration_level_mm_s in [1.0, 2.0, 3.0, 4.0, 5.0]:
            round_count += 1
        if machine_data.temperature_celsius % 5 == 0:
            round_count += 1
        
        if round_count >= 2:
            adjustment *= 0.9
            issues.append("Data contains suspiciously round numbers (may be estimates)")
        
        # Check for very recent maintenance
        if machine_data.last_maintenance_hours < 10:
            # But check if metrics are too good
            if machine_data.efficiency_percentage > 98 and machine_data.error_count == 0:
                issues.append("Recently maintained with perfect metrics - may be post-service test data")
        
        # Check for extreme notes
        if machine_data.notes and len(machine_data.notes) > 100:
            issues.append("Very detailed notes suggest potential data quality concerns")
        
        return adjustment, issues
    
    @staticmethod
    def assess_sensor_reliability(machine_data: MachineData) -> Tuple[float, List[str]]:
        """
        Assess if sensors are likely reporting accurately
        Returns: (reliability_factor, reliability_concerns)
        """
        reliability = 1.0
        concerns = []
        
        # Check for physically impossible values
        if machine_data.efficiency_percentage > 100:
            reliability *= 0.5
            concerns.append("Efficiency > 100% indicates sensor malfunction")
        
        # Check for stuck sensors (no variation)
        # (This would need historical data, so we'll flag unusual patterns)
        if machine_data.vibration_level_mm_s == 0:
            reliability *= 0.8
            concerns.append("Zero vibration reading - sensor may be disconnected")
        
        # Check for unrealistic noise
        if machine_data.noise_level_db > 120:
            reliability *= 0.7
            concerns.append("Noise level exceeds typical industrial equipment (>120dB)")
        
        if machine_data.noise_level_db < 50:
            reliability *= 0.85
            concerns.append("Noise level suspiciously low (<50dB) for operating equipment")
        
        return reliability, concerns


class RecommendationValidator:
    """Validates recommendations for practical feasibility"""
    
    @staticmethod
    def check_action_feasibility(
        machine_data: MachineData,
        recommended_actions: List[str]
    ) -> Tuple[bool, List[str]]:
        """
        Check if recommended actions are practically feasible
        """
        issues = []
        
        # Check for contradictory actions
        action_text = " ".join(recommended_actions).lower()
        
        if "replace" in action_text and "clean" in action_text:
            if "bearings" in action_text:
                # Replacing and cleaning bearings is contradictory
                issues.append("Contradictory actions: both replace and clean bearings recommended")
        
        # Check for excessive number of actions
        if len(recommended_actions) > 10:
            issues.append(f"Excessive number of actions recommended ({len(recommended_actions)})")
        
        # Check for unrealistic actions for maintenance level
        if "immediate replacement" in action_text and len(issues) == 0:
            issues.append("Verify 'immediate replacement' actions align with maintenance level")
        
        return len(issues) == 0, issues
    
    @staticmethod
    def check_spare_parts_quantity(
        spare_parts: List[str],
        maintenance_level: MaintenanceLevel
    ) -> Tuple[bool, List[str]]:
        """
        Validate spare parts list is reasonable
        """
        issues = []
        
        if len(spare_parts) == 0 and maintenance_level != MaintenanceLevel.NO_ACTION:
            issues.append("No spare parts recommended but maintenance required")
        
        if len(spare_parts) > 20:
            issues.append(f"Excessive spare parts list ({len(spare_parts)} items)")
        
        # Check for suspicious parts patterns
        if "bearing" in " ".join(spare_parts).lower():
            bearing_count = sum(1 for p in spare_parts if "bearing" in p.lower())
            if bearing_count > 5:
                issues.append("Excessive bearing parts recommended")
        
        return len(issues) == 0, issues


class AgentRealityHarness:
    """
    Main harness for grounding agent outputs in reality.
    Wraps MaintenanceAgent and validates all outputs.
    """
    
    def __init__(self, agent: Optional[MaintenanceAgent] = None, verbose: bool = True):
        """Initialize the harness"""
        self.agent = agent or MaintenanceAgent(verbose=False)
        self.verbose = verbose
        self.physical_validator = PhysicalLawValidator()
        self.equipment_validator = EquipmentCapabilityValidator()
        self.pattern_validator = HistoricalPatternValidator()
        self.confidence_adjuster = ConfidenceAdjuster()
        self.recommendation_validator = RecommendationValidator()
    
    def predict_maintenance_grounded(
        self,
        machine_data: MachineData
    ) -> Tuple[MaintenanceReport, RealityCheckResult]:
        """
        Generate maintenance prediction with reality grounding.
        
        Returns:
            Tuple of (MaintenanceReport, RealityCheckResult)
        """
        # Get initial report from agent
        initial_report = self.agent.predict_maintenance(machine_data)
        
        # Run all reality checks
        check_result = self._run_reality_checks(machine_data, initial_report)
        
        # Adjust report based on reality checks
        adjusted_report = self._adjust_report(initial_report, check_result, machine_data)
        
        if self.verbose:
            self._log_reality_check(check_result)
        
        return adjusted_report, check_result
    
    def _run_reality_checks(
        self,
        machine_data: MachineData,
        report: MaintenanceReport
    ) -> RealityCheckResult:
        """Run all reality checks"""
        warnings = []
        corrections = {}
        confidence_adjustment = 1.0
        
        # Physical law checks
        temp_valid, temp_msg = self.physical_validator.check_temperature_physics(machine_data, report)
        if not temp_valid:
            warnings.append(temp_msg)
            confidence_adjustment *= 0.85
        
        vib_valid, vib_msg = self.physical_validator.check_vibration_mechanics(machine_data, report)
        if not vib_valid:
            warnings.append(vib_msg)
            confidence_adjustment *= 0.85
        
        eff_valid, eff_msg = self.physical_validator.check_efficiency_dynamics(machine_data)
        if not eff_valid:
            warnings.append(eff_msg)
            confidence_adjustment *= 0.8
            if "Efficiency" not in corrections:
                corrections["efficiency_status"] = "Unreliable"
        
        err_valid, err_msg = self.physical_validator.check_error_count_realism(machine_data)
        if not err_valid:
            warnings.append(err_msg)
            confidence_adjustment *= 0.75
        
        # Equipment capability checks
        cap_valid, cap_msg = self.equipment_validator.check_operating_within_design_limits(
            machine_data, report
        )
        if not cap_valid:
            warnings.append(cap_msg)
            confidence_adjustment *= 0.9
        
        service_valid, service_msg = self.equipment_validator.check_service_interval_realism(
            machine_data, report.maintenance_level
        )
        if not service_valid:
            warnings.append(service_msg)
        
        downtime_valid, downtime_msg = self.equipment_validator.check_downtime_estimate_realism(report)
        if not downtime_valid:
            warnings.append(downtime_msg)
            corrections["estimated_downtime_hours"] = self._estimate_realistic_downtime(report.maintenance_level)
        
        # Historical pattern checks
        fail_valid, fail_msg = self.pattern_validator.check_failure_pattern_consistency(machine_data)
        if not fail_valid:
            warnings.append(fail_msg)
        
        hours_valid, hours_msg = self.pattern_validator.check_operating_hours_consistency(machine_data)
        if not hours_valid:
            warnings.append(hours_msg)
            confidence_adjustment *= 0.7
        
        degrad_valid, degrad_msg = self.pattern_validator.check_degradation_pattern(machine_data)
        if not degrad_valid:
            warnings.append(degrad_msg)
        
        # Data quality checks
        quality_adj, quality_issues = self.confidence_adjuster.assess_data_quality(machine_data)
        confidence_adjustment *= quality_adj
        warnings.extend(quality_issues)
        
        # Sensor reliability checks
        sensor_adj, sensor_concerns = self.confidence_adjuster.assess_sensor_reliability(machine_data)
        confidence_adjustment *= sensor_adj
        warnings.extend(sensor_concerns)
        
        # Recommendation checks
        actions_valid, actions_issues = self.recommendation_validator.check_action_feasibility(
            machine_data, report.recommended_actions
        )
        if not actions_valid:
            warnings.extend(actions_issues)
            confidence_adjustment *= 0.9
        
        parts_valid, parts_issues = self.recommendation_validator.check_spare_parts_quantity(
            report.spare_parts_needed, report.maintenance_level
        )
        if not parts_valid:
            warnings.extend(parts_issues)
        
        # Determine if grounded
        is_grounded = confidence_adjustment > 0.65  # Threshold for accepting report
        
        analysis_notes = f"Reality checks: {len(warnings)} issues found. " \
                        f"Confidence factor: {confidence_adjustment:.2f}"
        
        if is_grounded:
            analysis_notes += " [GROUNDED]"
        else:
            analysis_notes += " [ANOMALIES DETECTED]"
        
        return RealityCheckResult(
            is_grounded=is_grounded,
            confidence_adjustment=max(0.3, confidence_adjustment),
            warnings=warnings,
            corrections=corrections,
            analysis_notes=analysis_notes
        )
    
    def _adjust_report(
        self,
        report: MaintenanceReport,
        check_result: RealityCheckResult,
        machine_data: MachineData
    ) -> MaintenanceReport:
        """Adjust report based on reality check findings"""
        # Adjust confidence score
        adjusted_confidence = report.confidence_score * check_result.confidence_adjustment
        report.confidence_score = max(0.3, min(1.0, adjusted_confidence))
        
        # Apply corrections
        for key, value in check_result.corrections.items():
            if hasattr(report, key):
                setattr(report, key, value)
        
        # Escalate maintenance level if anomalies suggest worse condition
        if not check_result.is_grounded and check_result.confidence_adjustment < 0.5:
            # Multiple serious anomalies suggest unreliable data - be conservative
            if report.maintenance_level == MaintenanceLevel.LOW:
                report.maintenance_level = MaintenanceLevel.MEDIUM
                report.recommendation = "Escalated due to data quality issues. Recommend manual inspection."
            elif report.maintenance_level == MaintenanceLevel.MEDIUM:
                report.maintenance_level = MaintenanceLevel.HIGH
                report.recommendation = "Escalated due to data quality issues. Recommend expert review."
        
        # Add reality check notes
        report.analysis_notes += f"\nReality Harness: {check_result.analysis_notes}"
        
        # Add warnings to findings if critical
        if check_result.warnings:
            critical_warnings = [w for w in check_result.warnings if "Physical anomaly" in w or "Impossible" in w]
            if critical_warnings:
                report.key_findings.extend([f"⚠️ {w}" for w in critical_warnings[:2]])
        
        return report
    
    @staticmethod
    def _estimate_realistic_downtime(maintenance_level: MaintenanceLevel) -> float:
        """Estimate realistic downtime for maintenance level"""
        estimates = {
            MaintenanceLevel.CRITICAL: 12.0,
            MaintenanceLevel.HIGH: 4.0,
            MaintenanceLevel.MEDIUM: 2.0,
            MaintenanceLevel.LOW: 1.0,
            MaintenanceLevel.NO_ACTION: 0.0,
        }
        return estimates.get(maintenance_level, 2.0)
    
    def _log_reality_check(self, check_result: RealityCheckResult):
        """Log reality check results"""
        logger.info(f"Reality Check: {check_result.analysis_notes}")
        if check_result.warnings:
            for warning in check_result.warnings:
                logger.warning(f"  ⚠️ {warning}")
        if check_result.corrections:
            for key, value in check_result.corrections.items():
                logger.info(f"  🔧 Correction: {key} = {value}")
    
    def validate_batch_machines(
        self,
        machines: List[MachineData]
    ) -> Dict[str, Tuple[MaintenanceReport, RealityCheckResult]]:
        """Validate multiple machines with grounding"""
        results = {}
        for machine in machines:
            report, check_result = self.predict_maintenance_grounded(machine)
            results[machine.machine_id] = (report, check_result)
        return results
    
    def generate_grounding_report(
        self,
        results: Dict[str, Tuple[MaintenanceReport, RealityCheckResult]]
    ) -> str:
        """Generate comprehensive grounding report"""
        report_lines = []
        report_lines.append("=" * 80)
        report_lines.append("AGENT REALITY GROUNDING REPORT")
        report_lines.append("=" * 80)
        report_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        # Summary statistics
        total = len(results)
        grounded = sum(1 for _, (_, check) in results.items() if check.is_grounded)
        anomalies = total - grounded
        
        report_lines.append(f"Total Machines: {total}")
        report_lines.append(f"Grounded Results: {grounded} ({grounded/total*100:.1f}%)")
        report_lines.append(f"Anomalies Detected: {anomalies} ({anomalies/total*100:.1f}%)\n")
        
        # Detailed findings
        if anomalies > 0:
            report_lines.append("MACHINES WITH ANOMALIES:")
            report_lines.append("-" * 80)
            for machine_id, (report, check) in results.items():
                if not check.is_grounded:
                    report_lines.append(f"\n{machine_id} (Confidence: {report.confidence_score:.0%})")
                    report_lines.append(f"  Confidence Adjustment: {check.confidence_adjustment:.2f}")
                    for warning in check.warnings[:3]:
                        report_lines.append(f"    ⚠️  {warning}")
        
        # Confidence summary
        report_lines.append("\n" + "-" * 80)
        report_lines.append("CONFIDENCE SCORES:")
        for machine_id, (report, _) in sorted(results.items(), key=lambda x: x[1][0].confidence_score):
            report_lines.append(f"  {machine_id:20} {report.confidence_score:6.0%}")
        
        report_lines.append("=" * 80)
        return "\n".join(report_lines)


# Example usage and testing
def example_grounded_analysis():
    """Example: Run agent with reality grounding"""
    from machine_models import MachineType
    
    # Create harness
    agent = MaintenanceAgent(verbose=False)
    harness = AgentRealityHarness(agent, verbose=True)
    
    # Create test machine
    machine = MachineData(
        machine_id="REALITY-TEST-001",
        machine_name="Reality Check Test Machine",
        machine_type=MachineType.PUMP,
        operating_hours=15000,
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
        notes="Test machine for reality grounding"
    )
    
    print("\n" + "=" * 80)
    print("GROUNDED MAINTENANCE ANALYSIS")
    print("=" * 80 + "\n")
    
    # Get grounded prediction
    report, check_result = harness.predict_maintenance_grounded(machine)
    
    print(f"Machine: {machine.machine_name}")
    print(f"Maintenance Level: {report.maintenance_level.value}")
    print(f"Original Confidence: {report.confidence_score:.0%}")
    print(f"Grounded: {'✓ Yes' if check_result.is_grounded else '✗ No'}")
    print(f"Confidence Adjustment: {check_result.confidence_adjustment:.2f}x")
    
    if check_result.warnings:
        print(f"\nReality Check Warnings ({len(check_result.warnings)}):")
        for warning in check_result.warnings[:5]:
            print(f"  ⚠️  {warning}")
    
    if check_result.corrections:
        print(f"\nCorrections Applied:")
        for key, value in check_result.corrections.items():
            print(f"  🔧 {key}: {value}")
    
    print(f"\nRecommendation: {report.recommendation}")
    print("\n" + "=" * 80 + "\n")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    example_grounded_analysis()
