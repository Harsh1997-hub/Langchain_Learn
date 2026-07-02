"""
Sample machine data for testing and demonstration
This file provides example data in multiple formats
"""

# JSON Format Example
SAMPLE_MACHINES_JSON = """
{
  "machines": [
    {
      "machine_id": "PUMP-001",
      "machine_name": "Primary Water Pump - Building A",
      "machine_type": "PUMP",
      "operating_hours": 15000,
      "temperature_celsius": 62,
      "vibration_level_mm_s": 2.1,
      "pressure_bar": 8.5,
      "rpm": 1800,
      "current_amperage": 42,
      "noise_level_db": 75,
      "efficiency_percentage": 94,
      "error_count": 0,
      "warning_count": 0,
      "last_maintenance_hours": 300,
      "maintenance_interval_hours": 1000,
      "previous_failures": 0,
      "ambient_temperature": 25,
      "humidity_percentage": 55,
      "notes": "Regular maintenance performed. Operating normally."
    },
    {
      "machine_id": "MOTOR-002",
      "machine_name": "Cooling System Fan Motor",
      "machine_type": "MOTOR",
      "operating_hours": 28000,
      "temperature_celsius": 105,
      "vibration_level_mm_s": 4.5,
      "pressure_bar": null,
      "rpm": 3600,
      "current_amperage": 58,
      "noise_level_db": 82,
      "efficiency_percentage": 88,
      "error_count": 2,
      "warning_count": 4,
      "last_maintenance_hours": 850,
      "maintenance_interval_hours": 1000,
      "previous_failures": 1,
      "ambient_temperature": 28,
      "humidity_percentage": 70,
      "notes": "Temperature rising over past week. Check cooling system."
    },
    {
      "machine_id": "COMPRESSOR-003",
      "machine_name": "Industrial Air Compressor",
      "machine_type": "COMPRESSOR",
      "operating_hours": 42000,
      "temperature_celsius": 115,
      "vibration_level_mm_s": 9.2,
      "pressure_bar": 12.5,
      "rpm": 2400,
      "current_amperage": 72,
      "noise_level_db": 92,
      "efficiency_percentage": 62,
      "error_count": 6,
      "warning_count": 8,
      "last_maintenance_hours": 980,
      "maintenance_interval_hours": 1000,
      "previous_failures": 3,
      "ambient_temperature": 26,
      "humidity_percentage": 45,
      "notes": "Severe noise and vibration. History of failures."
    }
  ]
}
"""

# CSV Format Example
SAMPLE_MACHINES_CSV = """machine_id,machine_name,machine_type,operating_hours,temperature_celsius,vibration_level_mm_s,pressure_bar,rpm,current_amperage,noise_level_db,efficiency_percentage,error_count,warning_count,last_maintenance_hours,maintenance_interval_hours,previous_failures,ambient_temperature,humidity_percentage,notes
PUMP-001,Primary Water Pump - Building A,PUMP,15000,62,2.1,8.5,1800,42,75,94,0,0,300,1000,0,25,55,Regular maintenance performed
MOTOR-002,Cooling System Fan Motor,MOTOR,28000,105,4.5,,3600,58,82,88,2,4,850,1000,1,28,70,Temperature rising over past week
COMPRESSOR-003,Industrial Air Compressor,COMPRESSOR,42000,115,9.2,12.5,2400,72,92,62,6,8,980,1000,3,26,45,Severe noise and vibration
BEARING-004,Main Spindle Bearing Assembly,BEARING,8500,68,2.8,,5000,,78,91,1,2,650,800,0,24,60,Scheduled maintenance in 2 weeks
PUMP-005,Backup Circulation Pump,PUMP,200,58,1.2,7.8,1750,38,71,97,0,0,10,1000,0,23,50,Recently installed
"""

# Python dictionary format
SAMPLE_MACHINES_DICT = [
    {
        "machine_id": "PUMP-001",
        "machine_name": "Primary Water Pump - Building A",
        "machine_type": "PUMP",
        "operating_hours": 15000,
        "temperature_celsius": 62,
        "vibration_level_mm_s": 2.1,
        "pressure_bar": 8.5,
        "rpm": 1800,
        "current_amperage": 42,
        "noise_level_db": 75,
        "efficiency_percentage": 94,
        "error_count": 0,
        "warning_count": 0,
        "last_maintenance_hours": 300,
        "maintenance_interval_hours": 1000,
        "previous_failures": 0,
        "ambient_temperature": 25,
        "humidity_percentage": 55,
        "notes": "Regular maintenance performed. Operating normally."
    },
    {
        "machine_id": "MOTOR-002",
        "machine_name": "Cooling System Fan Motor",
        "machine_type": "MOTOR",
        "operating_hours": 28000,
        "temperature_celsius": 105,
        "vibration_level_mm_s": 4.5,
        "pressure_bar": None,
        "rpm": 3600,
        "current_amperage": 58,
        "noise_level_db": 82,
        "efficiency_percentage": 88,
        "error_count": 2,
        "warning_count": 4,
        "last_maintenance_hours": 850,
        "maintenance_interval_hours": 1000,
        "previous_failures": 1,
        "ambient_temperature": 28,
        "humidity_percentage": 70,
        "notes": "Temperature rising over past week. Check cooling system."
    },
]

# Critical condition machine example
CRITICAL_MACHINE_EXAMPLE = {
    "machine_id": "TURBINE-CRITICAL-001",
    "machine_name": "Main Production Turbine",
    "machine_type": "TURBINE",
    "operating_hours": 50000,
    "temperature_celsius": 140,
    "vibration_level_mm_s": 14.5,
    "pressure_bar": 15.2,
    "rpm": 6000,
    "current_amperage": 120,
    "noise_level_db": 98,
    "efficiency_percentage": 45,
    "error_count": 12,
    "warning_count": 18,
    "last_maintenance_hours": 1480,
    "maintenance_interval_hours": 1500,
    "previous_failures": 5,
    "ambient_temperature": 30,
    "humidity_percentage": 75,
    "notes": "URGENT: Multiple critical indicators. Equipment failing."
}

# Healthy machine example
HEALTHY_MACHINE_EXAMPLE = {
    "machine_id": "PUMP-HEALTHY-001",
    "machine_name": "Newly Serviced Pump",
    "machine_type": "PUMP",
    "operating_hours": 100,
    "temperature_celsius": 55,
    "vibration_level_mm_s": 0.8,
    "pressure_bar": 7.5,
    "rpm": 1750,
    "current_amperage": 35,
    "noise_level_db": 68,
    "efficiency_percentage": 98,
    "error_count": 0,
    "warning_count": 0,
    "last_maintenance_hours": 5,
    "maintenance_interval_hours": 1000,
    "previous_failures": 0,
    "ambient_temperature": 22,
    "humidity_percentage": 45,
    "notes": "Recently serviced and commissioned. Excellent condition."
}


def get_sample_json() -> str:
    """Get sample data in JSON format"""
    return SAMPLE_MACHINES_JSON


def get_sample_csv() -> str:
    """Get sample data in CSV format"""
    return SAMPLE_MACHINES_CSV


def get_sample_dicts() -> list:
    """Get sample data as Python dictionaries"""
    return SAMPLE_MACHINES_DICT


def save_sample_json(filepath: str = "sample_machines.json"):
    """Save sample JSON data to file"""
    with open(filepath, 'w') as f:
        f.write(SAMPLE_MACHINES_JSON)
    print(f"Sample JSON data saved to {filepath}")


def save_sample_csv(filepath: str = "sample_machines.csv"):
    """Save sample CSV data to file"""
    with open(filepath, 'w') as f:
        f.write(SAMPLE_MACHINES_CSV)
    print(f"Sample CSV data saved to {filepath}")


if __name__ == "__main__":
    import json
    
    print("="*80)
    print("SAMPLE MACHINE DATA")
    print("="*80)
    
    print("\n1. JSON Format:")
    print("-" * 80)
    print(SAMPLE_MACHINES_JSON)
    
    print("\n2. CSV Format:")
    print("-" * 80)
    print(SAMPLE_MACHINES_CSV)
    
    print("\n3. Critical Machine Example:")
    print("-" * 80)
    print(json.dumps(CRITICAL_MACHINE_EXAMPLE, indent=2))
    
    print("\n4. Healthy Machine Example:")
    print("-" * 80)
    print(json.dumps(HEALTHY_MACHINE_EXAMPLE, indent=2))
    
    # Save sample files
    print("\n\nSaving sample data files...")
    save_sample_json()
    save_sample_csv()
    print("Done!")
