
import json
from pydantic import ValidationError

from tools import (
    get_equipment_status,
    create_maintenance_ticket,
    check_spare_parts
)


def main():

    print("\n===== Structured Tool Calling System =====")

    print("\n1. Get Equipment Status")
    print("2. Create Maintenance Ticket")
    print("3. Check Spare Parts")

    choice = input("\nEnter your choice (1-3): ")

    try:

        if choice == "1":

            equipment_id = input("Enter Equipment ID: ")
            equipment_name = input("Enter Equipment Name: ")

            result = get_equipment_status({
                "equipment_id": equipment_id,
                "equipment_name": equipment_name
            })

        elif choice == "2":

            equipment_id = input("Enter Equipment ID: ")
            complaint = input("Enter Complaint: ")
            priority = input("Enter Priority (High/Medium/Low): ")

            result = create_maintenance_ticket({
                "equipment_id": equipment_id,
                "complaint": complaint,
                "priority": priority
            })

        elif choice == "3":

            part_name = input("Enter Spare Part Name: ")
            quantity = int(input("Enter Required Quantity: "))

            result = check_spare_parts({
                "part_name": part_name,
                "quantity": quantity
            })

        else:

            print("Invalid choice. Please select 1, 2 or 3.")
            return

        print("\n===== Tool Execution Result =====")
        print(json.dumps(result, indent=4))

    except ValidationError as error:

        print("\nInput Validation Error:")
        print(error)

    except ValueError:

        print("\nPlease enter a valid number for quantity.")


if __name__ == "__main__":
    main()
