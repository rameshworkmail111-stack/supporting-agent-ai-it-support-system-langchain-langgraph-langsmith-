
# Phase 2 - Task 11: Migrate synthetic employee email addresses

from app.database.json_store import get_records, update_record

EMAIL_MAPPING = {
    "EMP001": "alex@example.com",
    "EMP002": "sarah@example.com",
    "IT001": "david.it@example.com",
    "ADM001": "admin@example.com",
}


def update_emails():
    employees = get_records("employees")

    for employee in employees:
        new_email = EMAIL_MAPPING.get(employee["employee_id"])

        if new_email:
            update_record(
                collection="employees",
                record_id=employee["employee_id"],
                updated_fields={"email": new_email},
                id_field="employee_id",
            )

    print("Employee email migration completed!")

    for employee in get_records("employees"):
        print(employee["employee_id"], employee["email"])


if __name__ == "__main__":
    update_emails()
