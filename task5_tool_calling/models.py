
from pydantic import BaseModel, Field
from typing import Literal


# Validate equipment information
class EquipmentRequest(BaseModel):

    equipment_id: str = Field(
        min_length=3,
        description="Unique equipment ID"
    )

    equipment_name: str = Field(
        min_length=2,
        description="Name of the equipment"
    )


# Validate maintenance ticket information
class MaintenanceTicket(BaseModel):

    equipment_id: str

    complaint: str = Field(
        min_length=5,
        description="Equipment complaint"
    )

    priority: Literal["High", "Medium", "Low"]


# Validate spare parts request
class SparePartRequest(BaseModel):

    part_name: str = Field(
        min_length=2,
        description="Name of the spare part"
    )

    quantity: int = Field(
        gt=0,
        description="Required quantity"
    )
