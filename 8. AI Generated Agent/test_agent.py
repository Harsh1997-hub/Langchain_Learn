"""
Test suite for Machine Maintenance Prediction Agent
Run with: python -m pytest test_agent.py -v
"""

import pytest
import json
from datetime import datetime

from machine_models import MachineData, MachineType, MaintenanceLevel, MaintenanceReport
from agent import MaintenanceAgent
from maintenance_tools import MaintenanceAnalyzer
from utils import ValidationHelper, DataImporter, ReportExporter


class TestMachineModels:
    """Test data models and validation"""
    
    def test_valid_machine_creation(self):
        """Test creating a valid machine"""
        machine = MachineData(
            machine_id="TEST-001",
            machine_name="Test Machine",
            machine_type=MachineType.PUMP,
            operating_hours=1000,
            temperature_celsius=65,
            vibration_level_mm_s=2.5,
            noise_level_db=75,
            efficiency_percentage=90,
            error_count=0,
            warning_count=0,
            last_maintenance_hours=100,
            maintenance_interval_hours=1000,
            previous_failures=0,
            ambient_temperature=25,
        )
        assert machine.machine_id == "TEST-001"
        assert machine.machine_type == MachineType.PUMP
    
    def test_invalid_temperature(self):
        """Test temperature validation"""
        with pytest.raises(ValueError):
            MachineData(
                machine_id="TEST-002",
                machine_name="Test Machine",
                machine_type=MachineType.PUMP,
                operating_hours=1000,
                temperature_celsius=300,  # Too high
                vibration_level_mm_s=2.5,
                noise_level_db=75,
                efficiency_percentage=90,
                error_count=0,
                warning_count=0,
                last_maintenance_hours=100,
                maintenance_interval_hours=1000,
                previous_failures=0,
                ambient_temperature=25,
            )
    
    def test_invalid_efficiency(self):
        """Test efficiency percentage validation"""
        with pytest.raises(ValueError):
            MachineData(
                machine_id="TEST-003",
                machine_name="Test Machine",
                machine_type=MachineType.PUMP,
                operating_hours=1000,
                temperature_celsius=65,
                vibration_level_mm_s=2.5,
                noise_level_db=75,
                efficiency_percentage=150,  # Invalid (should be 0-100)
                error_count=0,
                warning_count=0,
                last_maintenance_hours=100,
                maintenance_interval_hours=1000,
                previous_failures=0,
                ambient_temperature=25,
            )


class TestMaintenanceAnalyzer:
    """Test analysis algorithms"""
    
    @pytest.fixture
    def healthy_machine(self):
        """Create a healthy machine for testing"""
        return MachineData(
            machine_id="HEALTHY-001",
            machine_name="Healthy Machine",
            machine_type=MachineType.PUMP,
            operating_hours=5000,
            temperature_celsius=60,
            vibration_level_mm_s=1.5,
            noise_level_db=70,
            efficiency_percentage=95,
            error_count=0,
            warning_count=0,
            last_maintenance_hours=100,
            maintenance_interval_hours=1000,
            previous_failures=0,
            ambient_temperature=25,
        )
    
    @pytest.fixture
    def critical_machine(self):
        """Create a critical condition machine for testing"""
        return MachineData(
            machine_id="CRITICAL-001",
            machine_name="Critical Machine",
            machine_type=MachineType.PUMP,
            operating_hours=20000,
            temperature_celsius=95,
            vibration_level_mm_s=8.0,
            noise_level_db=88,
            efficiency_percentage=60,
            error_count=5,
            warning_count=8,
            last_maintenance_hours=950,
            maintenance_interval_hours=1000,
            previous_failures=2,
            ambient_temperature=25,
        )
    
    def test_vibration_analysis_normal(self, healthy_machine):
        """Test vibration analysis for normal machine"""
        status, score = MaintenanceAnalyzer.analyze_vibration(healthy_machine)
        assert status == "NORMAL"
        assert score == 0.0
    
    def test_vibration_analysis_critical(self, critical_machine):
        """Test vibration analysis for critical machine"""
        status, score = MaintenanceAnalyzer.analyze_vibration(critical_machine)
        assert status in ["HIGH", "CRITICAL"]
        assert score > 0.5
    
    def test_temperature_analysis_normal(self, healthy_machine):
        """Test temperature analysis for normal machine"""
        status, score = MaintenanceAnalyzer.analyze_temperature(healthy_machine)
        assert status == "NORMAL"
        assert score == 0.0
    
    def test_efficiency_analysis_normal(self, healthy_machine):
        """Test efficiency analysis for normal machine"""
        status, score = MaintenanceAnalyzer.analyze_efficiency(healthy_machine)
        assert status == "NORMAL"
        assert score == 0.0
    
    def test_efficiency_analysis_low(self, critical_machine):
        """Test efficiency analysis for poor machine"""
        status, score = MaintenanceAnalyzer.analyze_efficiency(critical_machine)
        assert status in ["CRITICAL", "LOW"]
        assert score > 0.5
    
    def test_health_score_calculation(self, healthy_machine):
        """Test health score calculation"""
        score = MaintenanceAnalyzer.calculate_overall_health_score(healthy_machine)
        assert 0 <= score <= 1
        assert score > 0.85  # Healthy machine should have high score
    
    def test_health_score_critical_machine(self, critical_machine):
        """Test health score for critical machine"""
        score = MaintenanceAnalyzer.calculate_overall_health_score(critical_machine)
        assert score < 0.6  # Critical machine should have low score
    
    def test_maintenance_level_recommendation_healthy(self, healthy_machine):
        """Test maintenance level recommendation for healthy machine"""
        level = MaintenanceAnalyzer.recommend_maintenance_level(healthy_machine)
        assert level in [MaintenanceLevel.NO_ACTION, MaintenanceLevel.LOW]
    
    def test_maintenance_level_recommendation_critical(self, critical_machine):
        """Test maintenance level recommendation for critical machine"""
        level = MaintenanceAnalyzer.recommend_maintenance_level(critical_machine)
        assert level in [MaintenanceLevel.CRITICAL, MaintenanceLevel.HIGH]
    
    def test_identify_key_findings(self, healthy_machine):
        """Test key findings identification"""
        findings = MaintenanceAnalyzer.identify_key_findings(healthy_machine)
        assert isinstance(findings, list)
        assert len(findings) > 0
    
    def test_identify_risk_factors(self, critical_machine):
        """Test risk factors identification"""
        risk_factors = MaintenanceAnalyzer.identify_risk_factors(critical_machine)
        assert isinstance(risk_factors, list)
        assert len(risk_factors) > 0
    
    def test_get_recommended_actions(self, critical_machine):
        """Test recommended actions"""
        actions = MaintenanceAnalyzer.get_recommended_actions(critical_machine)
        assert isinstance(actions, list)
        assert len(actions) > 0
    
    def test_get_spare_parts(self, critical_machine):
        """Test spare parts recommendation"""
        parts = MaintenanceAnalyzer.get_spare_parts(critical_machine)
        assert isinstance(parts, list)


class TestMaintenanceAgent:
    """Test the main agent"""
    
    @pytest.fixture
    def agent(self):
        """Create agent instance"""
        return MaintenanceAgent(verbose=False)
    
    def test_agent_initialization(self, agent):
        """Test agent can be initialized"""
        assert agent is not None
        assert hasattr(agent, 'predict_maintenance')
    
    def test_agent_single_machine_analysis(self, agent):
        """Test analyzing a single machine"""
        machine = MachineData(
            machine_id="TEST-001",
            machine_name="Test Machine",
            machine_type=MachineType.PUMP,
            operating_hours=10000,
            temperature_celsius=65,
            vibration_level_mm_s=2.5,
            noise_level_db=75,
            efficiency_percentage=90,
            error_count=0,
            warning_count=0,
            last_maintenance_hours=500,
            maintenance_interval_hours=1000,
            previous_failures=0,
            ambient_temperature=25,
        )
        
        report = agent.predict_maintenance(machine)
        
        assert isinstance(report, MaintenanceReport)
        assert report.machine_id == "TEST-001"
        assert isinstance(report.maintenance_level, MaintenanceLevel)
        assert 0 <= report.confidence_score <= 1
    
    def test_agent_multiple_machines_analysis(self, agent):
        """Test analyzing multiple machines"""
        machines = [
            MachineData(
                machine_id=f"MACHINE-{i}",
                machine_name=f"Machine {i}",
                machine_type=MachineType.PUMP,
                operating_hours=10000 + i * 1000,
                temperature_celsius=65 + i * 5,
                vibration_level_mm_s=2.5 + i * 0.5,
                noise_level_db=75,
                efficiency_percentage=90 - i * 5,
                error_count=i,
                warning_count=i,
                last_maintenance_hours=500,
                maintenance_interval_hours=1000,
                previous_failures=0,
                ambient_temperature=25,
            )
            for i in range(3)
        ]
        
        reports = agent.analyze_multiple_machines(machines)
        
        assert isinstance(reports, dict)
        assert len(reports) == 3
        assert all(isinstance(r, MaintenanceReport) for r in reports.values())
    
    def test_agent_summary_report(self, agent):
        """Test generating summary report"""
        machines = [
            MachineData(
                machine_id="PUMP-001",
                machine_name="Pump 1",
                machine_type=MachineType.PUMP,
                operating_hours=10000,
                temperature_celsius=65,
                vibration_level_mm_s=2.5,
                noise_level_db=75,
                efficiency_percentage=90,
                error_count=0,
                warning_count=0,
                last_maintenance_hours=500,
                maintenance_interval_hours=1000,
                previous_failures=0,
                ambient_temperature=25,
            ),
        ]
        
        reports = agent.analyze_multiple_machines(machines)
        summary = agent.generate_summary_report(reports)
        
        assert isinstance(summary, str)
        assert "PUMP-001" in summary or "Pump 1" in summary


class TestValidation:
    """Test validation utilities"""
    
    def test_validate_healthy_machine(self):
        """Test validation of healthy machine"""
        machine = MachineData(
            machine_id="VALID-001",
            machine_name="Valid Machine",
            machine_type=MachineType.PUMP,
            operating_hours=10000,
            temperature_celsius=65,
            vibration_level_mm_s=2.5,
            noise_level_db=75,
            efficiency_percentage=90,
            error_count=0,
            warning_count=0,
            last_maintenance_hours=500,
            maintenance_interval_hours=1000,
            previous_failures=0,
            ambient_temperature=25,
        )
        
        is_valid, errors = ValidationHelper.validate_machine_data(machine)
        assert is_valid is True
        assert len(errors) == 0
    
    def test_validate_invalid_temperature(self):
        """Test validation catches temperature issues"""
        machine = MachineData(
            machine_id="INVALID-001",
            machine_name="Invalid Machine",
            machine_type=MachineType.PUMP,
            operating_hours=10000,
            temperature_celsius=5,  # Below ambient
            vibration_level_mm_s=2.5,
            noise_level_db=75,
            efficiency_percentage=90,
            error_count=0,
            warning_count=0,
            last_maintenance_hours=500,
            maintenance_interval_hours=1000,
            previous_failures=0,
            ambient_temperature=25,
        )
        
        is_valid, errors = ValidationHelper.validate_machine_data(machine)
        assert is_valid is False
        assert len(errors) > 0


# ============================================================================
# Integration Tests
# ============================================================================

class TestIntegration:
    """Integration tests for complete workflows"""
    
    def test_complete_workflow(self):
        """Test complete workflow from data to report"""
        # Create agent
        agent = MaintenanceAgent(verbose=False)
        
        # Create machine
        machine = MachineData(
            machine_id="WORKFLOW-001",
            machine_name="Workflow Test Machine",
            machine_type=MachineType.COMPRESSOR,
            operating_hours=25000,
            temperature_celsius=85,
            vibration_level_mm_s=4.0,
            noise_level_db=85,
            efficiency_percentage=85,
            error_count=2,
            warning_count=3,
            last_maintenance_hours=800,
            maintenance_interval_hours=1000,
            previous_failures=0,
            ambient_temperature=25,
        )
        
        # Validate
        is_valid, errors = ValidationHelper.validate_machine_data(machine)
        assert is_valid
        
        # Analyze
        report = agent.predict_maintenance(machine)
        
        # Verify report
        assert report.machine_id == "WORKFLOW-001"
        assert report.maintenance_level is not None
        assert len(report.key_findings) > 0
        assert len(report.recommended_actions) > 0
    
    def test_json_roundtrip(self):
        """Test JSON serialization and deserialization"""
        machine = MachineData(
            machine_id="JSON-001",
            machine_name="JSON Test",
            machine_type=MachineType.MOTOR,
            operating_hours=15000,
            temperature_celsius=80,
            vibration_level_mm_s=3.5,
            noise_level_db=80,
            efficiency_percentage=88,
            error_count=1,
            warning_count=2,
            last_maintenance_hours=600,
            maintenance_interval_hours=1000,
            previous_failures=0,
            ambient_temperature=25,
        )
        
        # Convert to JSON and back
        json_str = machine.json()
        machine_dict = json.loads(json_str)
        machine_restored = MachineData(**machine_dict)
        
        assert machine_restored.machine_id == machine.machine_id
        assert machine_restored.temperature_celsius == machine.temperature_celsius


# ============================================================================
# Performance Tests
# ============================================================================

class TestPerformance:
    """Performance and scalability tests"""
    
    def test_batch_analysis_performance(self):
        """Test performance of batch analysis"""
        agent = MaintenanceAgent(verbose=False)
        
        # Create 10 machines
        machines = [
            MachineData(
                machine_id=f"PERF-{i:03d}",
                machine_name=f"Performance Test Machine {i}",
                machine_type=MachineType.PUMP,
                operating_hours=10000 + i * 100,
                temperature_celsius=65 + (i % 5),
                vibration_level_mm_s=2.0 + (i % 3) * 0.5,
                noise_level_db=75,
                efficiency_percentage=90 - (i % 4) * 3,
                error_count=i % 3,
                warning_count=i % 4,
                last_maintenance_hours=500,
                maintenance_interval_hours=1000,
                previous_failures=0,
                ambient_temperature=25,
            )
            for i in range(10)
        ]
        
        # Analyze all
        reports = agent.analyze_multiple_machines(machines)
        
        assert len(reports) == 10
        assert all(isinstance(r, MaintenanceReport) for r in reports.values())


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
