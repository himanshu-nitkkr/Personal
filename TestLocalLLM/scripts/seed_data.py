import sys
import os
from decimal import Decimal
from datetime import date, datetime

# Add the project root to path so we can import 'app'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import SessionLocal
from app.models.users import User
from app.models.warehouse import Warehouse
from app.models.party import Party
from app.models.items import Item
from app.models.stock import StockBalance, StockMovement

def seed_data():
    db = SessionLocal()
    try:
        # 1. Idempotency Check
        admin_exists = db.query(User).filter(User.username == "admin").first()
        if admin_exists:
            print("Status: Already seeded. Exiting.")
            return

        print("Starting data seeding...")

        # 2. Create Admin User
        admin = User(username="admin", full_name="System Administrator", role="admin")
        admin.set_password("admin123")
        db.add(admin)

        # 3. Create Warehouses (Maharashtra - State Code 27)
        wh_main = Warehouse(code="WH-MAIN", name="Main Warehouse Pune", address="MIDC, Pune", state="Maharashtra", state_code="27")
        wh_dispatch = Warehouse(code="WH-DISPATCH", name="Dispatch Center Pune", address="Chakan, Pune", state="Maharashtra", state_code="27")
        db.add_all([wh_main, wh_dispatch])
        db.flush()

        # 4. Create Parties (Suppliers & Customers)
        # Suppliers: Mix of MH (27) and KA (29) for Inter-state testing
        suppliers = [
            Party(party_type="supplier", name="Tata Steel Ltd", gstin="27AAACT1234A1Z5", state="Maharashtra", state_code="27"),
            Party(party_type="supplier", name="Karnataka Alloys", gstin="29BBBCK5678B1Z2", state="Karnataka", state_code="29"),
            Party(party_type="supplier", name="Global Fasteners", gstin="27CCCD9012C1Z9", state="Maharashtra", state_code="27")
        ]
        # Customers: Mix of MH (27) and KA (29)
        customers = [
            Party(party_type="customer", name="Pune Auto Components", gstin="27DDDE3456D1Z1", state="Maharashtra", state_code="27"),
            Party(party_type="customer", name="Bangalore Tech Corp", gstin="29EEEF7890E1Z3", state="Karnataka", state_code="29"),
            Party(party_type="customer", name="Mumbai Manufacturing", gstin="27FFFF1122F1Z4", state="Maharashtra", state_code="27")
        ]
        db.add_all(suppliers + customers)
        db.flush()

        # 5. Create Items (10 items)
        items = [
            # Raw Materials (with reorder/min stock)
            Item(code="RM-STL-01", name="Steel Sheet 2mm", unit_of_measure="kg", gst_rate=Decimal("18.00"), category="raw_material", hsn_code="7208", reorder_point=Decimal("500.00"), min_stock=Decimal("200.00"), purchase_price=Decimal("75.00")),
            Item(code="RM-ALU-01", name="Aluminum Sheet", unit_of_measure="kg", gst_rate=Decimal("18.00"), category="raw_material", hsn_code="7606", reorder_point=Decimal("300.00"), min_stock=Decimal("100.00"), purchase_price=Decimal("210.00")),
            Item(code="RM-SCR-01", name="M8 Screws", unit_of_measure="pcs", gst_rate=Decimal("18.00"), category="raw_material", hsn_code="7318", reorder_point=Decimal("1000.00"), min_stock=Decimal("500.00"), purchase_price=Decimal("2.50")),
            Item(code="RM-PNT-01", name="Industrial Paint", unit_of_measure="ltr", gst_rate=Decimal("18.00"), category="raw_material", hsn_code="3208", reorder_point=Decimal("50.00"), min_stock=Decimal("20.00"), purchase_price=Decimal("450.00")),
            Item(code="RM-OIL-01", name="Lubricating Oil", unit_of_measure="ltr", gst_rate=Decimal("18.00"), category="raw_material", hsn_code="2710", reorder_point=Decimal("40.00"), min_stock=Decimal("10.00"), purchase_price=Decimal("120.00")),
            # WIP
            Item(code="WIP-BRK-01", name="Assembled Bracket", unit_of_measure="pcs", gst_rate=Decimal("18.00"), category="wip", hsn_code="7326"),
            Item(code="WIP-BDY-01", name="Painted Body Shell", unit_of_measure="pcs", gst_rate=Decimal("18.00"), category="wip", hsn_code="8708"),
            # Finished Goods
            Item(code="FG-MOD-A", name="Model A Unit", unit_of_measure="pcs", gst_rate=Decimal("18.00"), category="finished_good", hsn_code="8479", sale_price=Decimal("5500.00")),
            Item(code="FG-MOD-B", name="Model B Unit", unit_of_measure="pcs", gst_rate=Decimal("18.00"), category="finished_good", hsn_code="8479", sale_price=Decimal("8200.00")),
            Item(code="FG-MOD-C", name="Model C Unit", unit_of_measure="pcs", gst_rate=Decimal("18.00"), category="finished_good", hsn_code="8479", sale_price=Decimal("12500.00")),
        ]
        db.add_all(items)
        db.flush()

        # 6. Initialize Stock Balances (Starting stock for Raw Materials in WH-MAIN)
        # We'll give the first 5 items some initial quantity
        for i in range(5):
            balance = StockBalance(item_id=items[i].id, warehouse_id=wh_main.id, quantity=Decimal("1000.00"))
            db.add(balance)
        
        # 7. Create a sample Stock Movement (Purchase Receipt)
        movement = StockMovement(
            item_id=items[0].id,
            warehouse_id=wh_main.id,
            movement_type="purchase_receipt",
            quantity=Decimal("1000.00"),
            reference_type="purchase_order",
            reference_number="PO-2023-001",
            created_by="admin"
        )
        db.add(movement)

        db.commit()
        print("Status: Success")
        print(f"Summary: Inserted 1 Admin, {len(suppliers)} Suppliers, {len(customers)} Customers, {len(items)} Items, and initial stock.")

    except Exception as e:
        db.rollback()
        print(f"Status: Failed")
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
