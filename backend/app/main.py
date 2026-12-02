from datetime import date, timedelta
from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func
from .database import Base, engine, get_db
from . import models, schemas

Base.metadata.create_all(bind=engine)
app = FastAPI(title="HealthInfra API", version="1.0.0", description="Public healthcare infrastructure and resource management prototype")
app.add_middleware(CORSMiddleware, allow_origins=[origin.strip() for origin in __import__("os").getenv("CORS_ORIGINS", "*").split(",") if origin.strip()], allow_credentials=False, allow_methods=["*"], allow_headers=["*"])

@app.get("/")
def root():
    return {"message": "HealthInfra API is running", "docs": "/docs"}

@app.get("/api/health")
def health():
    return {"status": "healthy"}

@app.get("/api/dashboard")
def dashboard(db: Session = Depends(get_db)):
    facilities = db.query(models.Facility).all()
    staff_count = db.query(models.Staff).filter(models.Staff.active == True).count()
    items = db.query(models.Inventory).all()
    low_stock = [i for i in items if i.quantity <= i.minimum_quantity]
    today = date.today()
    expiring = [i for i in items if i.expiry_date and i.expiry_date <= (today + timedelta(days=60)).isoformat()]
    return {
        "total_facilities": len(facilities),
        "operational_facilities": sum(1 for f in facilities if f.status == "Operational"),
        "total_beds": sum(f.beds for f in facilities),
        "occupied_beds": sum(f.occupancy for f in facilities),
        "active_staff": staff_count,
        "inventory_items": len(items),
        "low_stock_count": len(low_stock),
        "expiring_count": len(expiring),
        "facility_types": [{"name": t, "value": sum(1 for f in facilities if f.facility_type == t)} for t in ["Hospital", "CHC", "PHC"]],
        "districts": sorted({f.district for f in facilities})
    }

@app.get("/api/facilities", response_model=list[schemas.FacilityOut])
def list_facilities(search: str = Query(default=""), district: str = Query(default=""), db: Session = Depends(get_db)):
    q = db.query(models.Facility)
    if search: q = q.filter(models.Facility.name.ilike(f"%{search}%"))
    if district: q = q.filter(models.Facility.district == district)
    return q.order_by(models.Facility.name).all()

@app.post("/api/facilities", response_model=schemas.FacilityOut, status_code=201)
def create_facility(payload: schemas.FacilityIn, db: Session = Depends(get_db)):
    if payload.occupancy > payload.beds: raise HTTPException(400, "Occupied beds cannot exceed total beds")
    row = models.Facility(**payload.model_dump()); db.add(row); db.commit(); db.refresh(row); return row

@app.put("/api/facilities/{facility_id}", response_model=schemas.FacilityOut)
def update_facility(facility_id: int, payload: schemas.FacilityIn, db: Session = Depends(get_db)):
    row = db.get(models.Facility, facility_id)
    if not row: raise HTTPException(404, "Facility not found")
    if payload.occupancy > payload.beds: raise HTTPException(400, "Occupied beds cannot exceed total beds")
    for k,v in payload.model_dump().items(): setattr(row,k,v)
    db.commit(); db.refresh(row); return row

@app.delete("/api/facilities/{facility_id}", status_code=204)
def delete_facility(facility_id: int, db: Session = Depends(get_db)):
    row = db.get(models.Facility, facility_id)
    if not row: raise HTTPException(404, "Facility not found")
    db.query(models.Staff).filter(models.Staff.facility_id == facility_id).delete(synchronize_session=False)
    db.query(models.Inventory).filter(models.Inventory.facility_id == facility_id).delete(synchronize_session=False)
    db.delete(row); db.commit()

@app.get("/api/staff", response_model=list[schemas.StaffOut])
def list_staff(db: Session = Depends(get_db)):
    return db.query(models.Staff).order_by(models.Staff.name).all()

@app.post("/api/staff", response_model=schemas.StaffOut, status_code=201)
def create_staff(payload: schemas.StaffIn, db: Session = Depends(get_db)):
    if not db.get(models.Facility, payload.facility_id): raise HTTPException(404, "Facility not found")
    row = models.Staff(**payload.model_dump()); db.add(row); db.commit(); db.refresh(row); return row

@app.delete("/api/staff/{staff_id}", status_code=204)
def delete_staff(staff_id: int, db: Session = Depends(get_db)):
    row = db.get(models.Staff, staff_id)
    if not row: raise HTTPException(404, "Staff member not found")
    db.delete(row); db.commit()

@app.get("/api/inventory", response_model=list[schemas.InventoryOut])
def list_inventory(db: Session = Depends(get_db)):
    return db.query(models.Inventory).order_by(models.Inventory.item_name).all()

@app.post("/api/inventory", response_model=schemas.InventoryOut, status_code=201)
def create_inventory(payload: schemas.InventoryIn, db: Session = Depends(get_db)):
    if not db.get(models.Facility, payload.facility_id): raise HTTPException(404, "Facility not found")
    row = models.Inventory(**payload.model_dump()); db.add(row); db.commit(); db.refresh(row); return row

@app.patch("/api/inventory/{item_id}/stock", response_model=schemas.InventoryOut)
def update_stock(item_id: int, quantity: int = Query(ge=0), db: Session = Depends(get_db)):
    row = db.get(models.Inventory, item_id)
    if not row: raise HTTPException(404, "Inventory item not found")
    row.quantity = quantity; db.commit(); db.refresh(row); return row

@app.get("/api/alerts")
def alerts(db: Session = Depends(get_db)):
    items = db.query(models.Inventory).all(); facilities = {f.id:f.name for f in db.query(models.Facility).all()}
    result = []
    today = date.today()
    for i in items:
        if i.quantity <= i.minimum_quantity:
            result.append({"id":f"stock-{i.id}","type":"Low stock","severity":"High" if i.quantity == 0 else "Medium","message":f"{i.item_name}: {i.quantity} {i.unit} remaining","facility":facilities.get(i.facility_id,"Unknown")})
        if i.expiry_date:
            try:
                days = (date.fromisoformat(i.expiry_date)-today).days
                if 0 <= days <= 60: result.append({"id":f"expiry-{i.id}","type":"Expiring soon","severity":"Medium","message":f"{i.item_name} expires in {days} days","facility":facilities.get(i.facility_id,"Unknown")})
                elif days < 0: result.append({"id":f"expired-{i.id}","type":"Expired item","severity":"High","message":f"{i.item_name} expired {-days} days ago","facility":facilities.get(i.facility_id,"Unknown")})
            except ValueError: pass
    return result

@app.get("/api/analytics/districts")
def district_analytics(db: Session = Depends(get_db)):
    rows = db.query(models.Facility.district, func.count(models.Facility.id), func.sum(models.Facility.beds), func.sum(models.Facility.occupancy)).group_by(models.Facility.district).all()
    return [{"district":r[0],"facilities":r[1],"beds":r[2] or 0,"occupied":r[3] or 0} for r in rows]

@app.post("/api/demo/seed")
def seed_demo(db: Session = Depends(get_db)):
    if db.query(models.Facility).count(): return {"message":"Demo data already exists"}
    facilities = [
      models.Facility(name="District Headquarters Hospital",facility_type="Hospital",district="Khordha",state="Odisha",beds=250,occupancy=186,status="Operational"),
      models.Facility(name="Community Health Centre, Jatni",facility_type="CHC",district="Khordha",state="Odisha",beds=50,occupancy=31,status="Operational"),
      models.Facility(name="Primary Health Centre, Balianta",facility_type="PHC",district="Khordha",state="Odisha",beds=20,occupancy=12,status="Operational"),
      models.Facility(name="Sub-Divisional Hospital",facility_type="Hospital",district="Sambalpur",state="Odisha",beds=120,occupancy=94,status="Operational"),
      models.Facility(name="Community Health Centre, Rengali",facility_type="CHC",district="Sambalpur",state="Odisha",beds=40,occupancy=0,status="Needs Review")]
    db.add_all(facilities); db.commit()
    for f in facilities: db.refresh(f)
    db.add_all([models.Staff(name="Dr. Ananya Das",role="Medical Officer",facility_id=facilities[0].id,phone="9000000001"),models.Staff(name="Dr. Rahul Patnaik",role="Physician",facility_id=facilities[1].id,phone="9000000002"),models.Staff(name="Sita Pradhan",role="Nurse",facility_id=facilities[2].id,phone="9000000003"),models.Staff(name="Amit Sahu",role="Pharmacist",facility_id=facilities[3].id,phone="9000000004")])
    db.add_all([models.Inventory(item_name="Paracetamol 500mg",category="Medicine",facility_id=facilities[0].id,quantity=1200,minimum_quantity=300,expiry_date="2027-08-30"),models.Inventory(item_name="Amoxicillin 250mg",category="Medicine",facility_id=facilities[1].id,quantity=45,minimum_quantity=100,expiry_date="2027-01-15"),models.Inventory(item_name="Surgical Gloves",category="Consumable",facility_id=facilities[2].id,quantity=0,minimum_quantity=50,expiry_date="2028-03-01"),models.Inventory(item_name="Blood Pressure Monitor",category="Equipment",facility_id=facilities[3].id,quantity=8,minimum_quantity=5,expiry_date="")])
    db.commit(); return {"message":"Demo data created","facilities":len(facilities)}
