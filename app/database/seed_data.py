
# Phase 2 - Task 10: Seed synthetic employee and device records

from app.database.json_store import (
    initialize_store,
    get_records,
    add_record,
)


def seed_data():
    initialize_store()

    employees = [
        {
            "employee_id": "EMP001",
            "full_name": "Alex Johnson",
            "email": "alex@demo.local",
            "department": "Engineering",
            "role": "employee",
            "is_active": True,
        },
        {
            "employee_id": "EMP002",
            "full_name": "Sarah Williams",
            "email": "sarah@demo.local",
            "department": "Finance",
            "role": "employee",
            "is_active": True,
        },
        {
            "employee_id": "IT001",
            "full_name": "David Miller",
            "email": "david.it@demo.local",
            "department": "IT Support",
            "role": "it_engineer",
            "is_active": True,
        },
        {
            "employee_id": "ADM001",
            "full_name": "System Administrator",
            "email": "admin@demo.local",
            "department": "IT",
            "role": "admin",
            "is_active": True,
        },
    ]

    devices = [
        {
            "device_id": "DEV001",
            "employee_id": "EMP001",
            "device_type": "Laptop",
            "brand": "Dell",
            "model": "Latitude 5440",
            "operating_system": "Windows 11",
            "status": "Active",
        },
        {
            "device_id": "DEV002",
            "employee_id": "EMP002",
            "device_type": "Laptop",
            "brand": "HP",
            "model": "EliteBook 840",
            "operating_system": "Windows 11",
            "status": "Active",
        },
    ]

    for employee in employees:
        existing = get_records("employees")
        if not any(
            item["employee_id"] == employee["employee_id"]
            for item in existing
        ):
            add_record("employees", employee)

    for device in devices:
        existing = get_records("devices")
        if not any(
            item["device_id"] == device["device_id"]
            for item in existing
        ):
            add_record("devices", device)

    print("Synthetic data seeded successfully!")
    print(f"Employees: {len(get_records('employees'))}")
    print(f"Devices: {len(get_records('devices'))}")


if __name__ == "__main__":
    seed_data()
