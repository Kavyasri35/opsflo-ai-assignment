
import sqlite3

from .models import (
    EquipmentRequest,
    MaintenanceTicket,
    SparePartRequest
)


EQUIPMENT_DATA = {
    "EQ101": {
        "name": "Motor",
        "status": "Running"
    },
    "EQ102": {
        "name": "Temperature Sensor",
        "status": "Needs Inspection"
    }
}


SPARE_PARTS = {
    "Motor Bearing": 10,
    "Temperature Sensor": 5,
    "Wire": 20
}


# Tool 1: Get equipment status
def get_equipment_status(data):

    request = EquipmentRequest.model_validate(data)

    equipment = EQUIPMENT_DATA.get(request.equipment_id)

    if equipment is None:
        return {"error": "Equipment not found"}

    if equipment["name"].lower() != request.equipment_name.lower():
        return {"error": "Equipment name does not match"}

    return {
        "equipment_id": request.equipment_id,
        "equipment_name": equipment["name"],
        "status": equipment["status"]
    }


# Tool 2: Create maintenance ticket
def create_maintenance_ticket(data):

    request = MaintenanceTicket.model_validate(data)

    conn = sqlite3.connect("maintenance_tickets.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            equipment_id TEXT,
            complaint TEXT,
            priority TEXT
        )
    """)

    cursor.execute("""
        INSERT INTO tickets (equipment_id, complaint, priority)
        VALUES (?, ?, ?)
    """, (
        request.equipment_id,
        request.complaint,
        request.priority
    ))

    ticket_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return {
        "ticket_id": ticket_id,
        "equipment_id": request.equipment_id,
        "complaint": request.complaint,
        "priority": request.priority,
        "status": "Created Successfully"
    }


# Tool 3: Check spare parts
def check_spare_parts(data):

    request = SparePartRequest.model_validate(data)

    available = SPARE_PARTS.get(request.part_name, 0)

    return {
        "part_name": request.part_name,
        "required_quantity": request.quantity,
        "available_quantity": available,
        "availability": (
            "Available"
            if available >= request.quantity
            else "Insufficient Stock"
        )
    }
