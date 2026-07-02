"""
Machine Maintenance Prediction Agent
A production-grade LangChain agent for predicting machine maintenance needs.
"""

from .agent import MaintenanceAgent
from .machine_models import MachineData, MaintenanceReport

__version__ = "1.0.0"
__all__ = ["MaintenanceAgent", "MachineData", "MaintenanceReport"]
