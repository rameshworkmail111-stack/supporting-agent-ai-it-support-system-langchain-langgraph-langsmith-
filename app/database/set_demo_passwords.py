
# Phase 2 - Task 11: Set synthetic employee demo passwords

from app.database.json_store import get_records, update_record
from app.core.security import hash_password

DEMO_PASSWORDS = {
    "alex@example.com": "Alex@12345",
    "sarah@example.com": "Sarah@12345",
    "david.it@example.com": "David@12345",
    "admin@example.com": "Admin@12345",
}


def set_demo_passwords():
    employees = get_records("employees")

    for employee in employees:
        password = DEMO_PASSWORDS.get(employee["email"])

        if password:
            update_record(
                collection="employees",
                record_id=employee["employee_id"],
                updated_fields={
                    "password_hash": hash_password(password)
                },
                id_field="employee_id",
            )

    print("Demo passwords configured successfully!")


if __name__ == "__main__":
    set_demo_passwords()
