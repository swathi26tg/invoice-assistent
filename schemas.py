from pydantic import BaseModel, ConfigDict, Field


class SupplierCreate(BaseModel):
    name: str
    phone: str | None = None
    gstin: str | None = None


class SupplierOut(SupplierCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int


class ItemCreate(BaseModel):
    name: str
    unit: str = "pcs"
    quantity_in_stock: float = Field(default=0, ge=0)
    reorder_level: float = Field(default=10, ge=0)
    selling_price: float = Field(default=0, ge=0)
    supplier_id: int | None = None


class ItemUpdate(BaseModel):
    name: str | None = None
    unit: str | None = None
    quantity_in_stock: float | None = Field(default=None, ge=0)
    reorder_level: float | None = Field(default=None, ge=0)
    selling_price: float | None = Field(default=None, ge=0)
    supplier_id: int | None = None


class ItemOut(ItemCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int