"""
Machine Maintenance Prediction Agent
Main agent implementation using LangChain.
"""

import logging
import json
from typing import List, Optional, Dict, Any
from datetime import datetime
from abc import ABC, abstractmethod

from langchain.prompts import PromptTemplate
from langchain.schema import AIMessage, HumanMessage, BaseMessage
from langchain.tools import Tool
from langchain.agents import AgentExecutor, create_react_agent
from langchain.llms.base import BaseLLM
from langchain_community.llms import OpenAI  # Fallback import

from .machine_models import MachineData, MaintenanceReport, MaintenanceLevel
from .maintenance_tools import MaintenanceAnalyzer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MaintenanceAgent:
    """
    Production-grade LangChain agent for machine maintenance prediction.
    
    This agent analyzes machine operational data and provides comprehensive
    maintenance recommendations using LLM-powered reasoning combined with
    domain-specific analysis tools.
    """
    
    def __init__(self, llm: Optional[BaseLLM] = None, verbose: bool = True):
        """
        Initialize the maintenance agent.
        
        Args:
            llm: Language model instance (OpenAI, Gemini, etc.)
                 If None, uses OpenAI with environment API key
            verbose: Whether to log detailed execution information
        """
        self.verbose = verbose
        
        # Initialize LLM
        if llm is None:
            try:
                self.llm = OpenAI(temperature=0.3, max_tokens=1000)
            except Exception as e:
                logger.warning(f"Could not initialize OpenAI LLM: {e}")
                logger.info("Using basic analysis mode without LLM")
                self.llm = None
        else:
            self.llm = llm
        
        self.agent_executor = None
        self._setup_tools()
    
    def _setup_tools(self):
        """Set up analysis tools for the agent""" 
        self.tools = [
            Tool(
                name="analyze_vibration",
                func=lambda data_json: self._analyze_vibration_tool(data_json),
                description="Analyze machine vibration levels and assess severity"
            ),
            Tool(
                name="analyze_temperature",
                func=lambda data_json: self._analyze_temperature_tool(data_json),
                description="Analyze machine operating temperature"
            ),
            Tool(
                name="analyze_efficiency",
                func=lambda data_json: self._analyze_efficiency_tool(data_json),
                description="Analyze machine operating efficiency"
            ),
            Tool(
                name="check_maintenance_interval",
                func=lambda data_json: self._check_maintenance_interval_tool(data_json),
                description="Check maintenance interval status"
            ),
            Tool(
                name="calculate_health_score",
                func=lambda data_json: self._calculate_health_score_tool(data_json),
                description="Calculate overall machine health score"
            ),
            Tool(
                name="identify_risk_factors",
                func=lambda data_json: self._identify_risk_factors_tool(data_json),
                description="Identify potential risk factors and failure modes"
            ),
        ]
    
    def _parse_machine_data(self, data: Any) -> MachineData:
        """Parse and validate machine data"""
        if isinstance(data, MachineData):
            return data
        elif isinstance(data, dict):
            return MachineData(**data)
        elif isinstance(data, str):
            data_dict = json.loads(data)
            return MachineData(**data_dict)
        else:
            raise ValueError(f"Unsupported data type: {type(data)}")
    
    def _analyze_vibration_tool(self, data_json: str) -> str:
        """Tool wrapper for vibration analysis"""
        try:
            machine_data = self._parse_machine_data(data_json)
            status, severity = MaintenanceAnalyzer.analyze_vibration(machine_data)
            trend = MaintenanceAnalyzer.analyze_vibration_trend(machine_data)
            return json.dumps({
                "status": status,
                "severity_score": severity,
                "vibration_level": machine_data.vibration_level_mm_s,
                "trend": trend
            })
        except Exception as e:
            logger.error(f"Error in vibration analysis: {e}")
            return json.dumps({"error": str(e)})
    
    def _analyze_temperature_tool(self, data_json: str) -> str:
        """Tool wrapper for temperature analysis"""
        try:
            machine_data = self._parse_machine_data(data_json)
            status, severity = MaintenanceAnalyzer.analyze_temperature(machine_data)
            temp_rise = machine_data.temperature_celsius - machine_data.ambient_temperature
            return json.dumps({
                "status": status,
                "severity_score": severity,
                "current_temp": machine_data.temperature_celsius,
                "ambient_temp": machine_data.ambient_temperature,
                "temperature_rise": temp_rise
            })
        except Exception as e:
            logger.error(f"Error in temperature analysis: {e}")
            return json.dumps({"error": str(e)})
    
    def _analyze_efficiency_tool(self, data_json: str) -> str:
        """Tool wrapper for efficiency analysis"""
        try:
            machine_data = self._parse_machine_data(data_json)
            status, severity = MaintenanceAnalyzer.analyze_efficiency(machine_data)
            return json.dumps({
                "status": status,
                "severity_score": severity,
                "current_efficiency": machine_data.efficiency_percentage
            })
        except Exception as e:
            logger.error(f"Error in efficiency analysis: {e}")
            return json.dumps({"error": str(e)})
    
    def _check_maintenance_interval_tool(self, data_json: str) -> str:
        """Tool wrapper for maintenance interval checking"""
        try:
            machine_data = self._parse_machine_data(data_json)
            status, severity = MaintenanceAnalyzer.analyze_maintenance_interval(machine_data)
            percentage = (machine_data.last_maintenance_hours / 
                         machine_data.maintenance_interval_hours * 100)
            return json.dumps({
                "status": status,
                "severity_score": severity,
                "hours_since_maintenance": machine_data.last_maintenance_hours,
                "maintenance_interval": machine_data.maintenance_interval_hours,
                "percentage_used": percentage
            })
        except Exception as e:
            logger.error(f"Error in maintenance interval check: {e}")
            return json.dumps({"error": str(e)})
    
    def _calculate_health_score_tool(self, data_json: str) -> str:
        """Tool wrapper for health score calculation"""
        try:
            machine_data = self._parse_machine_data(data_json)
            health_score = MaintenanceAnalyzer.calculate_overall_health_score(machine_data)
            return json.dumps({
                "health_score": health_score,
                "percentage": health_score * 100,
                "status": self._health_score_to_status(health_score)
            })
        except Exception as e:
            logger.error(f"Error in health score calculation: {e}")
            return json.dumps({"error": str(e)})
    
    def _identify_risk_factors_tool(self, data_json: str) -> str:
        """Tool wrapper for risk factor identification"""
        try:
            machine_data = self._parse_machine_data(data_json)
            risk_factors = MaintenanceAnalyzer.identify_risk_factors(machine_data)
            return json.dumps({
                "risk_factors": risk_factors,
                "risk_count": len([r for r in risk_factors if "No critical" not in r])
            })
        except Exception as e:
            logger.error(f"Error in risk factor identification: {e}")
            return json.dumps({"error": str(e)})
    
    @staticmethod
    def _health_score_to_status(score: float) -> str:
        """Convert health score to status"""
        if score >= 0.9:
            return "EXCELLENT"
        elif score >= 0.75:
            return "GOOD"
        elif score >= 0.6:
            return "FAIR"
        elif score >= 0.45:
            return "POOR"
        else:
            return "CRITICAL"
    
    def predict_maintenance(self, machine_data: MachineData) -> MaintenanceReport:
        """
        Generate a comprehensive maintenance report for the machine.
        
        Args:
            machine_data: Machine operational data
            
        Returns:
            MaintenanceReport: Detailed maintenance recommendation report
        """
        logger.info(f"Analyzing machine {machine_data.machine_id}...")
        
        try:
            # Validate input
            if not isinstance(machine_data, MachineData):
                machine_data = self._parse_machine_data(machine_data)
            
            # Run comprehensive analysis
            maintenance_level = MaintenanceAnalyzer.recommend_maintenance_level(machine_data)
            key_findings = MaintenanceAnalyzer.identify_key_findings(machine_data)
            risk_factors = MaintenanceAnalyzer.identify_risk_factors(machine_data)
            recommended_actions = MaintenanceAnalyzer.get_recommended_actions(machine_data)
            spare_parts = MaintenanceAnalyzer.get_spare_parts(machine_data)
            estimated_downtime = MaintenanceAnalyzer.estimate_downtime(machine_data, maintenance_level)
            health_score = MaintenanceAnalyzer.calculate_overall_health_score(machine_data)
            
            # Get condition statuses
            vib_status, _ = MaintenanceAnalyzer.analyze_vibration(machine_data)
            temp_status, _ = MaintenanceAnalyzer.analyze_temperature(machine_data)
            eff_status, _ = MaintenanceAnalyzer.analyze_efficiency(machine_data)
            err_status, _ = MaintenanceAnalyzer.analyze_errors(machine_data)
            
            # Generate LLM-enhanced recommendation if available
            if self.llm:
                recommendation = self._generate_llm_recommendation(machine_data, key_findings)
            else:
                recommendation = self._generate_fallback_recommendation(maintenance_level, key_findings)
            
            # Calculate next inspection interval
            remaining_hours = machine_data.maintenance_interval_hours - machine_data.last_maintenance_hours
            next_inspection = max(remaining_hours, 50) if remaining_hours > 0 else 100
            
            # Create and return report
            report = MaintenanceReport(
                machine_id=machine_data.machine_id,
                maintenance_level=maintenance_level,
                recommendation=recommendation,
                estimated_downtime_hours=estimated_downtime,
                key_findings=key_findings,
                risk_factors=risk_factors,
                confidence_score=self._calculate_confidence(health_score, machine_data),
                temperature_status=temp_status,
                vibration_status=vib_status,
                efficiency_status=eff_status,
                error_status=err_status,
                recommended_actions=recommended_actions,
                spare_parts_needed=spare_parts,
                next_inspection_hours=next_inspection,
                analysis_notes=f"Health Score: {health_score*100:.1f}% | Operating Hours: {machine_data.operating_hours:.0f}"
            )
            
            logger.info(f"Analysis complete for {machine_data.machine_id}. Level: {maintenance_level.value}")
            return report
        
        except Exception as e:
            logger.error(f"Error during maintenance prediction: {e}", exc_info=True)
            raise
    
    def _generate_llm_recommendation(self, machine_data: MachineData, findings: List[str]) -> str:
        """Generate recommendation using LLM"""
        try:
            findings_text = "\n".join([f"- {f}" for f in findings])
            prompt = f"""Based on the following machine analysis findings, provide a concise maintenance recommendation:

Machine: {machine_data.machine_name}
Type: {machine_data.machine_type.value}
Operating Hours: {machine_data.operating_hours}

Findings:
{findings_text}

Provide a brief, actionable recommendation."""
            
            response = self.llm.predict(prompt)
            return response.strip() if response else "Schedule preventive maintenance"
        except Exception as e:
            logger.warning(f"LLM recommendation failed: {e}. Using fallback.")
            return "Unable to generate LLM recommendation"
    
    def _generate_fallback_recommendation(self, maintenance_level: MaintenanceLevel, findings: List[str]) -> str:
        """Generate recommendation without LLM"""
        level_recommendations = {
            MaintenanceLevel.CRITICAL: "URGENT: Schedule immediate maintenance. Machine requires emergency service.",
            MaintenanceLevel.HIGH: "Schedule maintenance within 1-2 weeks. Multiple issues detected.",
            MaintenanceLevel.MEDIUM: "Schedule preventive maintenance within 2-4 weeks.",
            MaintenanceLevel.LOW: "Schedule routine maintenance within 1-2 months.",
            MaintenanceLevel.NO_ACTION: "Machine is operating normally. Continue monitoring.",
        }
        return level_recommendations.get(maintenance_level, "Review machine condition")
    
    def _calculate_confidence(self, health_score: float, machine_data: MachineData) -> float:
        """Calculate confidence score for the recommendation"""
        base_confidence = 0.85
        
        # Reduce confidence if data is sparse
        data_quality = 0.9 if machine_data.notes else 0.95
        
        # Reduce confidence if machine has history of failures
        failure_impact = 0.95 if machine_data.previous_failures == 0 else 0.85
        
        # Health uncertainty impacts confidence
        if 0.4 < health_score < 0.6:
            uncertainty_factor = 0.9
        else:
            uncertainty_factor = 0.95
        
        confidence = base_confidence * data_quality * failure_impact * uncertainty_factor
        return min(0.99, max(0.70, confidence))
    
    def analyze_multiple_machines(self, machines: List[MachineData]) -> Dict[str, MaintenanceReport]:
        """
        Analyze multiple machines and return reports.
        
        Args:
            machines: List of machine data objects
            
        Returns:
            Dictionary mapping machine IDs to maintenance reports
        """
        reports = {}
        for machine_data in machines:
            try:
                report = self.predict_maintenance(machine_data)
                reports[machine_data.machine_id] = report
            except Exception as e:
                logger.error(f"Failed to analyze machine {machine_data.machine_id}: {e}")
        
        return reports
    
    def generate_summary_report(self, reports: Dict[str, MaintenanceReport]) -> str:
        """
        Generate a summary report from multiple machine analyses.
        
        Args:
            reports: Dictionary of maintenance reports
            
        Returns:
            Summary report as formatted string
        """
        summary = []
        summary.append("=" * 80)
        summary.append("MACHINE MAINTENANCE SUMMARY REPORT")
        summary.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        summary.append("=" * 80)
        summary.append(f"\nTotal Machines Analyzed: {len(reports)}\n")
        
        # Count by maintenance level
        level_counts = {}
        for report in reports.values():
            level = report.maintenance_level.value
            level_counts[level] = level_counts.get(level, 0) + 1
        
        summary.append("Maintenance Status Distribution:")
        for level in ["CRITICAL", "HIGH", "MEDIUM", "LOW", "NO_ACTION"]:
            count = level_counts.get(level, 0)
            summary.append(f"  {level:12}: {count:3} machines")
        
        summary.append("\n" + "-" * 80)
        summary.append("\nDetailed Findings:\n")
        
        # Group by level
        critical_machines = [r for r in reports.values() if r.maintenance_level == MaintenanceLevel.CRITICAL]
        high_machines = [r for r in reports.values() if r.maintenance_level == MaintenanceLevel.HIGH]
        
        if critical_machines:
            summary.append("CRITICAL PRIORITY MACHINES:")
            for report in critical_machines:
                summary.append(f"\n  {report.machine_id}:")
                summary.append(f"    Recommendation: {report.recommendation}")
                for action in report.recommended_actions[:2]:
                    summary.append(f"    - {action}")
        
        if high_machines:
            summary.append("\n\nHIGH PRIORITY MACHINES:")
            for report in high_machines[:3]:  # Show top 3
                summary.append(f"\n  {report.machine_id}: {report.recommendation}")
        
        summary.append("\n" + "=" * 80)
        return "\n".join(summary)
