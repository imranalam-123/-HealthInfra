from pydantic import BaseModel, ConfigDict, Field

class FacilityIn(BaseModel):
    name: str = Field(min_length=2, max_length=160)
    facility_type: str
    district: str
    state: str = "Odisha"
    beds: int = Field(default=0, ge=0)
    occupancy: int = Field(default=0, ge=0)
    status: str = "Operational"

class FacilityOut(FacilityIn):
    id: int
    model_config = ConfigDict(from_attributes=True)

class StaffIn(BaseModel):
    name: str
    role: str
    facility_id: int
    phone: str = ""
    active: bool = True

class StaffOut(StaffIn):
    id: int
    model_config = ConfigDict(from_attributes=True)

class InventoryIn(BaseModel):
    item_name: str
    category: str = "Medicine"
    facility_id: int
    quantity: int = Field(ge=0)
    minimum_quantity: int = Field(default=20, ge=0)
    expiry_date: str = ""
    unit: str = "units"

class InventoryOut(InventoryIn):
    id: int
    model_config = ConfigDict(from_attributes=True)
